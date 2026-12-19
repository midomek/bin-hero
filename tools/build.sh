#!/usr/bin/env bash
# Builds the HTML5 version of Bin Hero with the official Defold command line builder (bob.jar).
# Needs Java 21 or newer. bob.jar is not committed; download it first:
#   curl -L -o tools/bob.jar https://d.defold.com/archive/stable/6e41e89fcfe6b560631b4387edbe3740c398f73c/bob/bob.jar
# (Defold 1.14.2 stable; the sha1 comes from https://d.defold.com/stable/info.json)
#
# Usage: tools/build.sh [release|debug]
set -euo pipefail
cd "$(dirname "$0")/.."
VARIANT="${1:-release}"
JAVA="${JAVA:-java}"
OUT="dist"
[ "$VARIANT" = "debug" ] && OUT="dist-debug"
"$JAVA" -jar tools/bob.jar --platform wasm-web --architectures wasm-web --variant "$VARIANT" \
  --bundle-output "$OUT" resolve distclean build bundle
echo "Built $OUT/BinHero/index.html  (serve it with: cd $OUT/BinHero && python -m http.server 8765)"
