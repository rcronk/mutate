#!/bin/bash
# Rebuilds the authors' CuBFF (github.com/paradigms-of-intelligence/cubff, Apache 2.0) on CPU
# without g++/OpenMP/brotli, and the analysis tool in this directory.
# Usage: build.sh <empty-work-dir>
# Changes to the authors' code, both disclosed in kaxis/README.md:
#   1. the OpenMP `omp parallel for` in the CPU RUN macro is replaced by std::thread
#      (common_language.h.patch). The per-program work is unchanged.
#   (slice 17 only) readonly_partner.patch is applied to a COPY of the source and built as
#      build/main_ro with -DREADONLY_PARTNER; `main` is the unmodified-rule build.
#   2. brotli is stubbed (brotli_encode_stub.h): the soup's compressed-size metric is
#      therefore meaningless in this build; replicators are counted by the authors' own
#      CheckSelfRep test, not by it.
# Needs: uv (for the `ziglang` wheel, used as the C++ compiler) and curl.
set -euo pipefail
W="$1"; HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$W/src" "$W/stub/brotli" "$W/build"
for f in common.cc common.h common_language.h main.cc bff.cu bff.inc.h; do
  curl -s -H 'Accept: application/vnd.github.raw' \
    "https://api.github.com/repos/paradigms-of-intelligence/cubff/contents/$f" -o "$W/src/$f"
done
patch -d "$W/src" common_language.h < "$HERE/common_language.h.patch"
cp "$HERE/brotli_encode_stub.h" "$W/stub/brotli/encode.h"
cp "$HERE/an.cc" "$W/src/an.cc"
ZIG="uv run -q --no-project --with ziglang python -m ziglang c++"
FL="-std=c++17 -O3 -fPIC -I $W/stub -I $W/src"
cd "$W/build"
$ZIG -c $FL ../src/common.cc -o common.o
$ZIG -c $FL ../src/main.cc -o main.o
$ZIG -c $FL -xc++ ../src/bff.cu -o bff.o
$ZIG main.o common.o bff.o -o main
$ZIG -c $FL -xc++ ../src/an.cc -o an.o
$ZIG an.o common.o -o an
# slice 17 control: partner tape restored after each execution
mkdir -p "$W/src_ro" "$W/build/ro"
cp "$W"/src/*.cc "$W"/src/*.h "$W"/src/bff.cu "$W/src_ro/"
patch -d "$W/src_ro" common_language.h < "$HERE/readonly_partner.patch"
FLRO="-std=c++17 -O3 -fPIC -DREADONLY_PARTNER -I $W/stub -I $W/src_ro"
cd "$W/build/ro"
$ZIG -c $FLRO ../../src_ro/common.cc -o common.o
$ZIG -c $FLRO ../../src_ro/main.cc -o main.o
$ZIG -c $FLRO -xc++ ../../src_ro/bff.cu -o bff.o
$ZIG main.o common.o bff.o -o ../main_ro
# slice 18: writes into the partner kept only for its first N bytes
mkdir -p "$W/src_pw"
cp "$W"/src/*.cc "$W"/src/*.h "$W"/src/bff.cu "$W/src_pw/"
patch -d "$W/src_pw" common_language.h < "$HERE/partial_write.patch"
for N in 16 32 48; do
  mkdir -p "$W/build/pw$N"
  cd "$W/build/pw$N"
  FLPW="-std=c++17 -O3 -fPIC -DPARTNER_WRITE_BYTES=$N -I $W/stub -I $W/src_pw"
  $ZIG -c $FLPW ../../src_pw/common.cc -o common.o
  $ZIG -c $FLPW ../../src_pw/main.cc -o main.o
  $ZIG -c $FLPW -xc++ ../../src_pw/bff.cu -o bff.o
  $ZIG main.o common.o bff.o -o "../main_pw$N"
done
echo "built $W/build/main, main_ro, main_pw{16,32,48} and an"
