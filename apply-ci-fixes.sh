#!/usr/bin/env bash
# Small helper to apply common CI fixes quickly.
# Usage: ./apply-ci-fixes.sh <fix>
# Fixes available:
#   pin-pandas    -> pins pandas to a known stable version in requirements.txt
#   pin-openpyxl  -> pins openpyxl
#   pin-pytest    -> pins pytest

set -euo pipefail
fix=${1-}
if [ -z "$fix" ]; then
  echo "Usage: $0 <fix>"
  exit 2
fi
case "$fix" in
  pin-pandas)
    sed -i.bak -E 's/^pandas.*/pandas==2.3.2/' requirements.txt
    echo "Pinned pandas to 2.3.2"
    ;;
  pin-openpyxl)
    sed -i.bak -E 's/^openpyxl.*/openpyxl==3.1.2/' requirements.txt
    echo "Pinned openpyxl to 3.1.2"
    ;;
  pin-pytest)
    sed -i.bak -E 's/^pytest.*/pytest==7.3.2/' requirements.txt
    echo "Pinned pytest to 7.3.2"
    ;;
  *)
    echo "Unknown fix: $fix"
    exit 2
    ;;
esac

echo "Don't forget to git add requirements.txt and push the branch."
