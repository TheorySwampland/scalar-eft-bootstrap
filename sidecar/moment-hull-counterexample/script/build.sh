#!/bin/sh
# Each invocation typesets one document. The optional lock belongs to the host.
set -eu
cd "$(dirname "$0")/.."
export TZ=UTC
export SOURCE_DATE_EPOCH=1797033600
if [ "$#" = 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
mkdir -p tex/.aux output/pdf
for stem in "$@"; do
    case "$stem" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf 'Unknown document %s\n' "$stem" >&2; exit 2 ;;
    esac
    (
        cd tex
        set -- -cd -outdir=.aux -interaction=nonstopmode -file-line-error -halt-on-error "$stem.tex"
        if [ "${TEX_NATIVE:-0}" != 1 ]; then
            set -- -xelatex "$@"
        fi
        if [ -n "${TEX_LOCK:-}" ]; then
            /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 latexmk "$@"
        else
            latexmk "$@"
        fi
    )
    test -s "tex/.aux/$stem.pdf"
    cp "tex/.aux/$stem.pdf" "output/pdf/$stem.pdf"
done
