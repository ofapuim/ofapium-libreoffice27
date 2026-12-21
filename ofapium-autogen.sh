#!/usr/bin/env bash
# Configure le build Ofapium Office (branding + nom du produit). Utilisation :
#   ./ofapium-autogen.sh [options configure supplémentaires]
set -euo pipefail
cd "$(dirname "$0")"
exec ./autogen.sh \
  --with-product-name="Ofapium Office" \
  --with-vendor="Ofapium" \
  --with-branding="$PWD/ofapium-brand" \
  --enable-release-build \
  "$@"
