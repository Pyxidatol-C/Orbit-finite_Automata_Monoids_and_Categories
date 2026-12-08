#!/bin/bash
# Usage: pdfsame.sh a.pdf b.pdf  -- render both at 100 dpi and compare page by page
A=$1; B=$2; D=$(mktemp -d)
pa=$(pdfinfo "$A" | awk '/Pages/{print $2}'); pb=$(pdfinfo "$B" | awk '/Pages/{print $2}')
echo "pages: $pa vs $pb"
pdftoppm -r 100 -gray "$A" $D/a; pdftoppm -r 100 -gray "$B" $D/b
diffs=0
for f in $D/a-*.pgm; do g=${f/\/a-/\/b-}; if ! cmp -s "$f" "$g"; then echo "DIFF: $(basename $f)"; diffs=$((diffs+1)); fi; done
echo "differing pages: $diffs"
rm -rf $D
