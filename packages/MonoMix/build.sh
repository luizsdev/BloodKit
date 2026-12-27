#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
case "$(uname -s)" in
  Darwin) ext=dylib ;;
  Linux) ext=so ;;
  *) echo "This script targets macOS and Linux." >&2; exit 1 ;;
esac
blood build monomix --release --emit cdylib --emit-header build/monomix.h -o "build/libmonomix.$ext"
