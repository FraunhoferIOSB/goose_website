#!/usr/bin/env bash
# Assemble the complete static site into _site/:
#   src/  -> /       (landing page)
#   docs/ -> /docs/  (MkDocs documentation)
set -euo pipefail
cd "$(dirname "$0")"

rm -rf _site doc
mkdocs build
mkdir _site
cp -r src/. _site/
cp -r doc _site/docs
touch _site/.nojekyll
echo "Site written to _site/"
