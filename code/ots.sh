#!/usr/bin/env bash
# Wrapper around the OpenTimestamps client (`pip install opentimestamps-client`).
# Usage: code/ots.sh <ots args...>   e.g. code/ots.sh stamp file.md
#
# On Windows, python-bitcoinlib looks for an OpenSSL DLL by its legacy name
# (libeay32.dll), which Windows does not ship. The workaround: copy Python's own
# libcrypto-3.dll under that name into ~/.ots-ssl and put that folder on PATH.
# OTS never uses the key functions that need it; the library only has to load.
set -euo pipefail

case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*)
    SSL_DIR="$HOME/.ots-ssl"
    if [[ ! -f "$SSL_DIR/libeay32.dll" ]]; then
      PYDLLS="$(python -c "import sys,os;print(os.path.join(sys.base_prefix,'DLLs'))")"
      mkdir -p "$SSL_DIR"
      cp "$PYDLLS/libcrypto-3.dll" "$SSL_DIR/libeay32.dll"
    fi
    export PATH="$SSL_DIR:$PATH"
    OTS="$(python -c "import sysconfig;print(sysconfig.get_path('scripts','nt_user'))")/ots.exe"
    [[ -x "$OTS" ]] || OTS="ots"
    ;;
  *)
    OTS="ots"
    ;;
esac

exec "$OTS" "$@"
