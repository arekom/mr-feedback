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
python3 -I - "$root/plugins/mr-feedback/.claude-plugin/plugin.json" "$root/.codex-plugin/plugin.json" "$pkg/.codex-plugin/plugin.json" <<'PY'
import json, sys
claude = json.load(open(sys.argv[1]))["version"]
manifest = json.load(open(sys.argv[2]))
if manifest["version"] != claude:
    sys.exit(f"Version mismatch: .codex-plugin/plugin.json has {manifest['version']}, the Claude plugin has {claude}. Bump both.")
# The repo-root manifest points into the repo; the ZIP has skills and assets at its root.
manifest["skills"] = "./skills/"
for key in ("composerIcon", "logo"):
    path = manifest["interface"][key]
    if not path.startswith("./scripts/codex/assets/"):
        sys.exit(f"{key} must point into ./scripts/codex/assets/, the only folder the ZIP copies. It is {path}.")
    manifest["interface"][key] = path.replace("./scripts/codex/assets/", "./assets/", 1)
json.dump(manifest, open(sys.argv[3], "w"), indent=2, ensure_ascii=False)
PY
find "$pkg" -name .DS_Store -delete
rm -f "$out"
(cd "$work" && zip -qrX "$out" mr-feedback)
echo "$out"
