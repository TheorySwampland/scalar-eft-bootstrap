"""Read-only review of archived sources, typeset files and optional local TeX logs."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean"
PROJECT = LEAN / "output"
PDF = ROOT / "output/pdf"
AUX = ROOT / "tex/.aux"
THEOREM = "ResearchAtlas.Atlas0102ScalarEftMomentConvexHull.Refutation.not_scalar_moment_hull_exhaustion"
STEMS = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    require(path.is_file() and not path.is_symlink(), f"Expected a regular file {path.name}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(base, listing):
    seen = set()
    for line in listing.read_text().splitlines():
        sha, name = line.split("  ", 1)
        require(not Path(name).is_absolute() and ".." not in Path(name).parts, name)
        require(name not in seen and digest(base / name) == sha, f"Digest mismatch {name}")
        seen.add(name)
    return seen


def tabular(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def proof_sources():
    entries = tabular(LEAN / "source.tsv")
    source_names = set()
    for row in entries:
        name = row["path"]
        require(name not in source_names and not Path(name).is_absolute()
                and ".." not in Path(name).parts, name)
        source_names.add(name)
        require(digest(LEAN / name) == row["review_sha256"], f"Review file changed {name}")
        if row["reference_sha256"] != row["review_sha256"]:
            require(name.endswith("/Definition.lean")
                    and row["reference_sha256"] == "f5a51a60035b200a59b70624403d868db3377b95215371cbbd618de34f94ce37"
                    and row["review_sha256"] == "d72d8cae032cdfc7a9fe635b61d3af4d2c9442bcd60c0e7190fc93f598efc68f",
                    f"Unrecorded difference {name}")
    files = {p.relative_to(LEAN).as_posix() for p in LEAN.rglob("*.lean")
             if ".lake" not in p.parts and ".cache" not in p.parts}
    require(files == {name for name in source_names if name.endswith(".lean")}, "Lean source list")
    fixture, = [LEAN / n for n in files if n.endswith("/Refutation/Challenge.lean")]
    require(digest(fixture) == "48e0c824dadee2534f29b630a5059498f562b000e599e79bcf5990ff80ae49ef",
            "Reference fixture")
    for path in (fixture, PROJECT / "Solution.lean"):
        require("theorem " + THEOREM.split(".")[-1] + " : ¬ MomentHullConjecture := by"
                in path.read_text(), f"Target in {path.name}")
    config = json.loads((PROJECT / "comparator.json").read_text())
    require(config["theorem_names"] == [THEOREM] and config["solution_module"] == "Solution"
            and config["challenge_module"] == "Challenge"
            and set(config["permitted_axioms"]) == {"propext", "Classical.choice", "Quot.sound"},
            "Target configuration")
    upstream = manifest(PROJECT, PROJECT / "notice/TauCeti.sha256")
    require(upstream == {n[7:] for n in files if n.startswith("output/TauCeti/")} and len(upstream) == 27,
            "Tau Ceti manifest")
    packages = json.loads((PROJECT / "lake-manifest.json").read_text())["packages"]
    pins = {pkg["name"]: pkg["rev"] for pkg in packages}
    notices = tabular(PROJECT / "notice/Lake.tsv")
    require(pins == {r["name"]: r["revision"] for r in notices}
            and pins["mathlib"] == "31ce06eaadf4a200c0e1407c5f10953cf606b8f8"
            and len(pins) == 9, "Dependency pins")
    for row in notices:
        require(digest(PROJECT / "notice" / row["license"]) == row["sha256"], row["license"])
    modules = {n[7:-5].replace("/", "."): (LEAN/n).read_text()
               for n in files if n.startswith("output/")}
    for name, code in modules.items():
        require(not re.search(r"\b(?:sorry|admit)\b|^\s*axiom\s", code, re.M), f"Placeholder in {name}")
        for imported in re.findall(r"^(?:public )?import\s+(\S+)", code, re.M):
            require(imported.startswith("Mathlib") or imported in modules, f"{name} imports {imported}")
    def dependencies(target):
        seen, todo = set(), [target]
        while todo:
            current = todo.pop()
            if current in seen:
                continue
            seen.add(current)
            todo.extend(i for i in re.findall(r"^(?:public )?import\s+(\S+)", modules[current], re.M)
                        if i in modules)
        return seen

    main = dependencies("Solution")
    supplement = dependencies("Supplement")
    require(len(main) == 53 and len(supplement-main) == 23 and main < supplement, "Import graph")
    require(set(modules) - supplement == {"Audit", "SupplementAudit"}, "Unexpected modules")
    log = (LEAN / "audit/combined.txt").read_text()
    require(THEOREM + " : ¬ResearchAtlas.Atlas0102ScalarEftMomentConvexHull.MomentHullConjecture" in log,
            "Recorded type")
    claims = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log)
    require({name for name, _ in claims} >= {THEOREM, "ScalarHull.three_mass_family", "ScalarHull.hull_sign"},
            "Recorded declarations")
    for name, axioms in claims:
        require({a.strip() for a in axioms.split(",")} <= set(config["permitted_axioms"]), name)
    audit = (LEAN / "audit/Audit.txt").read_text()
    printed = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", audit)
    require(len(printed) == len(dict(printed)) == 45 and THEOREM in dict(printed), "Main audit")
    for name, axioms in printed:
        require({a.strip() for a in axioms.split(",")} <= set(config["permitted_axioms"]), name)
    # The historical manifest is for the original bytes, before the one comment change.
    original = {row["path"]: row["reference_sha256"] for row in entries}
    manifest_input = {}
    for line in (LEAN / "audit/solution.sha256").read_text().splitlines():
        sha, key = line.split("  ", 1)
        require(original["output/"+key] == sha, f"Original source {key}")
        manifest_input[key] = sha
    modules_used = {name.replace(".", "/")+".lean" for name in main}
    support = {"lakefile.toml", "lean-toolchain", "lake-manifest.json", "comparator.json"}
    require(set(manifest_input) == modules_used | support | {"Audit.lean"}, "Main input files")
    branch = (LEAN / "audit/SupplementAudit.txt").read_text()
    branch_printed = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", branch)
    require(len(branch_printed) == len(dict(branch_printed)) == 55, "Supplement audit")
    require(len(set(dict(printed)) | set(dict(branch_printed))) == 100, "Distinct audit declarations")
    for name, axioms in branch_printed:
        require({a.strip() for a in axioms.split(",")} <= set(config["permitted_axioms"]), name)
    for name in ("optimalWeight_lower", "optimalWeight_gt_half", "VS.raw_threshold_two_refined",
                 "counterexample", "exhaustion_fails", "completedHull_strict"):
        require("ScalarHull."+name in dict(branch_printed), f"Missing supplement check {name}")
    supplement_files = set()
    for line in (LEAN / "audit/supplement.sha256").read_text().splitlines():
        sha, key = line.split("  ", 1)
        require(original["output/"+key] == sha, f"Supplement source {key}")
        supplement_files.add(key)
    expected = {name.replace(".", "/")+".lean" for name in supplement}
    require(supplement_files == expected | support | {"Audit.lean", "SupplementAudit.lean"},
            "Supplement input files")
    receipt = json.loads((LEAN / "audit/export.json").read_text())
    require(receipt["sources"] == {k: v for k, v in manifest_input.items() if k != "Audit.lean"}
            and THEOREM in receipt["command"] and receipt["bytes"] == 272352303
            and receipt["sha256"] == "c03f2d1e2ee7d56c7622b87addcce701405951902850a5883b2a1b8bd3a19fa5",
            "Separate export receipt")
    header = json.loads((LEAN / "audit/export-header.json").read_text())
    require(header["meta"]["lean"]["version"] == "4.37.0-rc1"
            and header["meta"]["lean"]["githash"] == "0b77e12952ad39077d80d8bd6b66d601f225c321",
            "Export toolchain")
    comparison = json.loads((LEAN / "audit/comparator.json").read_text())
    report = comparison["report"]
    require(comparison["judgement"] == "accepted" and comparison["sandboxed"] is False,
            "Recorded comparison status")
    require(all(config[k] == report["config"][k] for k in config), "Comparison target")
    for key in ("resolve_dependencies", "build_challenge", "export_challenge", "compare_statements",
                "check_axioms"):
        require(report[key]["judgement"] == "success", key)
    for key in ("build_solution", "export_solution"):
        require(report[key]["judgement"] == "skipped", key)
    require(list(report["kernel_reports"]) == ["Lean default"]
            and report["kernel_reports"]["Lean default"]["judgement"] == "success", "Kernel report")
    print("Archived comparison OK, one accepted target, separate export, default kernel, no sandbox")
    print(f"{len(main)} main modules, {len(supplement-main)} additional modules, "
          f"{len(printed)} main and {len(branch_printed)} supplementary audit entries OK")
    print(f"{len(entries)} archived files, {len(upstream)} Tau Ceti sources, {len(pins)} package pins OK")
    print("Read source digests and recorded output only. No Lean or Comparator invocation.")


def run(*args):
    return subprocess.check_output(args).decode("utf-8")


def pdf_checks(rebuilt):
    if not rebuilt:
        names = manifest(PDF, PDF / "SHA256SUMS")
        require(names == {s+".pdf" for s in STEMS}, "PDF list")
    links = {}
    for stem in STEMS:
        path = PDF / (stem + ".pdf")
        metadata = run("pdfinfo", path)
        require(re.search(r"^Title:\s*\S", metadata, re.M), f"Missing title {stem}")
        require(not re.search(r"^(Author|Keywords|Subject):[ \t]*\S", metadata, re.M), f"Metadata {stem}")
        pages = int(re.search(r"^Pages:\s+(\d+)", metadata, re.M)[1])
        text = unicodedata.normalize("NFKC", run("pdftotext", "-layout", path, "-"))
        require("??" not in text and "\ufffd" not in text and "[?]" not in text, f"Text {stem}")
        require(all(x in text for x in ("360", "719", "2187", "4480")), f"Constants {stem}")
        require(bool(re.search(r"[\u4e00-\u9fff]", text)) == stem.endswith("-zh"), f"Language {stem}")
        fonts = [line for line in run("pdffonts", path).splitlines()[2:] if line.strip()]
        require(fonts and all(line.split()[-5] == "yes" for line in fonts), f"Embedded fonts {stem}")
        urls = {line.split()[-1] for line in run("pdfinfo", "-url", path).splitlines()[1:] if line.strip()}
        require(urls and all(urlparse(u).scheme == "https" and urlparse(u).hostname in
                             {"doi.org", "arxiv.org", "github.com"} for u in urls), f"URLs {stem}")
        require(all(urlparse(u).hostname != "github.com"
                    or urlparse(u).path.startswith("/TauCetiProject/TauCeti/tree/") for u in urls),
                f"Unexpected repository link in {stem}")
        require(not re.search(r"/(?:Users|home|private/var|var/folders)/|file://|mailto:|\S+@\S+\.",
                              text + metadata + "\n".join(urls)), f"Identity or file URI {stem}")
        links[stem] = urls
        print(f"{stem}  {pages} pages, {len(fonts)} embedded fonts, {len(urls)} distinct external URLs")
    for prefix in ("paper", "significance"):
        require(links[prefix+"-en"] == links[prefix+"-zh"], f"Link mismatch {prefix}")


def typesetting():
    records = {}
    for stem in STEMS:
        log = (AUX / (stem+".log")).read_text()
        warnings = re.findall(r"^(?:!|.*(?:Warning:|Missing character|(?:Over|Under)full \\[hv]box|"
                              r"Error:|undefined references|undefined citations)).*", log, re.M)
        require(not warnings and "Output written on" in log, f"{stem} {warnings[:5]}")
        require(digest(AUX / (stem+".pdf")) == digest(PDF / (stem+".pdf")), f"Copy {stem}")
        aux = (AUX / (stem+".aux")).read_text()
        labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M)
        bibliography = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M)
        cites = {k for block in re.findall(r"^\\citation\{([^}]+)\}", aux, re.M) for k in block.split(",")}
        require(cites == {key for key, _ in bibliography}, f"Bibliography {stem}")
        require(len(dict(labels)) == len(labels), f"Labels {stem}")
        records[stem] = (labels, bibliography)
    for prefix in ("paper", "significance"):
        labels, bib = records[prefix+"-zh"]
        if prefix == "paper":
            require(dict(labels).get("eq:twelve-value") == "29" and dict(labels).get("eq:near") == "40",
                    "Equation numbers used by the proof map")
        require((labels, bib) == records[prefix+"-en"], f"Numbering {prefix}")
        print(f"{prefix}  {len(labels)} matching labels, {len(bib)} matching references, clean logs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--typeset", action="store_true", help="also examine the local TeX build")
    parser.add_argument("--rebuilt", action="store_true", help="examine a new local TeX build without comparing the original PDF hashes")
    args = parser.parse_args()
    if not args.rebuilt:
        files = manifest(ROOT, ROOT / "SHA256SUMS")
        print(f"{len(files)} archived review files match the root inventory")
    proof_sources()
    pdf_checks(args.rebuilt)
    if args.typeset or args.rebuilt:
        typesetting()
