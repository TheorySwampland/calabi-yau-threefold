#!/bin/sh
# Typeset one document at a time. Delivered PDFs are never overwritten.
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1 TZ=UTC
typeset_document() {
    latexmk "$@"
}
engine=-xelatex
if [ "${1-}" = --magic ]; then
    engine=
    shift
fi
if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
for doc in "$@"; do
    case "$doc" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf 'Unknown document %s\n' "$doc" >&2; exit 2 ;;
    esac
    printf '\nTypesetting %s\n' "$doc"
    typeset_document $engine -cd -outdir=.aux -halt-on-error -file-line-error \
        -interaction=nonstopmode "tex/$doc.tex"
done
