#!/usr/bin/env bash
# Builds the ZIP for OpenAI's plugin directory from the same skills as the Claude plugin.
# Usage: scripts/codex-zip.sh [output.zip]
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
out=$(cd "$(dirname "${1:-$root/mr-feedback-codex.zip}")" && pwd)/$(basename "${1:-mr-feedback-codex.zip}")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
pkg="$work/mr-feedback"
mkdir -p "$pkg/.codex-plugin"
cp -R "$root/plugins/mr-feedback/skills" "$pkg/skills"
cp -R "$root/scripts/codex/assets" "$pkg/assets"
cp "$root/plugins/mr-feedback/LICENSE" "$pkg/LICENSE"
python3 -I - "$root/plugins/mr-feedback/.claude-plugin/plugin.json" "$root/scripts/codex/plugin.json" "$pkg/.codex-plugin/plugin.json" <<'PY'
import json, sys
version = json.load(open(sys.argv[1]))["version"]
manifest = json.load(open(sys.argv[2]))
manifest["version"] = version
json.dump(manifest, open(sys.argv[3], "w"), indent=2, ensure_ascii=False)
PY
find "$pkg" -name .DS_Store -delete
rm -f "$out"
(cd "$work" && zip -qrX "$out" mr-feedback)
echo "$out"
