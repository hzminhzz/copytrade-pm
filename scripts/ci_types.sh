#!/usr/bin/env bash
# Native static gate shared by full and focused CI; never creates an acceptance receipt.
set -euo pipefail
name="${1:?Usage: bash scripts/ci_types.sh core|market|focused}"
case "$name" in core|market|focused) ;; *) exit 2 ;; esac
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
# Type optional adapters without installing their dependencies into the core test leg.
types_env="$ROOT/.venv-ci-types-$name"
UV_PROJECT_ENVIRONMENT="$types_env" uv sync --frozen --group dev \
    --extra market --extra market-stream --reinstall-package copytrade-pm
unset TY_CONFIG_FILE
version="$("$types_env/bin/ty" --version)"
[[ "$version" == "ty 1.0.0" ]] || { echo "CI_TYPES_VERSION_MISMATCH: $version" >&2; exit 1; }
scope="$("$types_env/bin/python" -m copytrade_pm.pm_ci_receipt type-scope --root "$ROOT")"
read -r expected digest <<<"$scope"
sha="$(git rev-parse HEAD)"
printf 'CI_TYPES_START checker=ty version=1.0.0 sha=%s scope_sha256=%s expected=%s\n' "$sha" "$digest" "$expected"
printf '%s\n' "$version"
log="$(mktemp)"
trap 'rm -f "$log"' EXIT
"$types_env/bin/ty" check --project "$ROOT" --python "$types_env/bin/python" \
    --output-format concise -v 2>&1 | tee "$log"
actual="$(awk '/^INFO Indexed [0-9]+ file\(s\) in / {print $3}' "$log")"
[[ "$actual" =~ ^[1-9][0-9]*$ && "$actual" == "$expected" ]] || {
    printf 'CI_TYPES_SCOPE_MISMATCH expected=%s indexed=%s\n' "$expected" "$actual" >&2
    exit 1
}
printf 'CI_TYPES_DONE checker=ty version=1.0.0 sha=%s scope_sha256=%s files=%s\n' "$sha" "$digest" "$actual"
