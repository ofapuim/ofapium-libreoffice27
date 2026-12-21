#!/usr/bin/env bash
# Configure le build Ofapium Office. Le chemin du branding doit être absolu,
# d'où ce script plutôt que distro-configs seul. Utilisation :
#   ./ofapium-autogen.sh [options configure supplémentaires]
set -euo pipefail
cd "$(dirname "$0")"
exec ./autogen.sh --with-distro=OfapiumOffice --with-branding="$PWD/ofapium-brand" "$@"
