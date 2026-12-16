#!/bin/sh
# Free checks that run on every push: the mechanical problems that would get a
# version refused by Anthropic's plugin directory, or ship mismatched versions.
# Usage: scripts/check-plugin.sh   (from anywhere in the repo)
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
exec python3 -I - "$root" <<'EOF'
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
plugin = root / "plugins" / "mr-feedback"
problems = []

def text_files(folder):
    return [p for p in sorted(folder.rglob("*")) if p.is_file() and p.suffix in (".md", ".json")]

# 1. Web addresses. The directory refuses a version that names an address the
# live one didn't, and words like "Orders.ts" or "rules.md" count, since .ts
# and .md are real web domain endings. Known ones are listed below.
KNOWN = {"Orders.ts"}
address = re.compile(r"(?i)\b(?:https?://)?(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,}\b(?:/[^\s`)\"]*)?")
for f in text_files(plugin):
    if f.name == "plugin.json":
        continue  # the manifest's own links are checked by the directory separately
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for m in address.findall(line):
            if m not in KNOWN:
                problems.append(f"{f.relative_to(root)}:{i}: looks like a web address: {m}")

# 2. The skills carry plain instructions only: no code blocks, shell commands,
# command-line options or settings file names.
COMMANDS = {"git", "gh", "glab", "npm", "npx", "curl", "wget", "bash", "sh", "zsh", "cd", "ls", "cat",
            "rm", "claude", "codex", "python", "python3", "node", "sed", "awk", "grep", "find", "echo",
            "mkdir", "cp", "mv", "chmod", "sudo", "pip", "brew"}
for f in sorted((plugin / "skills").rglob("*.md")):
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        where = f"{f.relative_to(root)}:{i}"
        if line.lstrip().startswith(("```", "~~~")):
            problems.append(f"{where}: fenced code block")
        for code in re.findall(r"`([^`\n]+)`", line):
            first = code.split()[0] if code.split() else ""
            if first in COMMANDS or first.startswith(("$", "./", "~/.")):
                problems.append(f"{where}: shell command: {code}")
        for opt in re.findall(r"(?<![\w-])--[a-z][\w-]+", line):
            problems.append(f"{where}: command-line option: {opt}")
        for name in re.findall(r"(?i)settings(?:\.local)?\.json|\.claude/|\.codex/|config\.toml", line):
            problems.append(f"{where}: settings file name: {name}")

# 2b. Only text in the plugin: the directory refuses images and fonts it can't
# check, even an icon the validator suggests adding.
for f in sorted(plugin.rglob("*")):
    if f.is_file() and f.suffix not in (".md", ".json") and f.name != "LICENSE":
        problems.append(f"{f.relative_to(root)}: only Markdown, JSON and LICENSE belong in the plugin")

# 2c. The three skills repeat the paragraphs on finding rules and on layout.
# They must stay word for word the same, or the commands start to disagree.
SAME = ["Repo key", "Shared rules", "Which copy", "Names in commands", "What a shared file holds",
        "How they count", "Muted and linked", "Others wrote them", "Nothing else is a rule",
        "Status", "Dividers", "Items", "Ids and code", "Files", "People"]
copies = {}
skills = sorted((plugin / "skills").glob("*/SKILL.md"))
for f in skills:
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"- \*\*([^*]+?):\*\* ", line)
        if m and m.group(1) in SAME:
            copies.setdefault(m.group(1), {})[f.parent.name] = line
for label in SAME:
    found = copies.get(label, {})
    missing = [f.parent.name for f in skills if f.parent.name not in found]
    if missing:
        problems.append(f"shared paragraph \"{label}\" is missing from: {', '.join(missing)}")
    elif len(set(found.values())) > 1:
        problems.append(f"shared paragraph \"{label}\" differs between the skills: make it the same in all of them")

# 3. Versions: both manifests and the newest changelog entry agree.
versions = {}
for rel in ("plugins/mr-feedback/.claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
    try:
        versions[rel] = json.loads((root / rel).read_text(encoding="utf-8"))["version"]
    except (OSError, ValueError, KeyError) as e:
        problems.append(f"{rel}: can't read its version ({e})")
log = (root / "CHANGELOG.md").read_text(encoding="utf-8")
top = re.search(r"^## (\d+\.\d+\.\d+)", log, re.M)
versions["CHANGELOG.md"] = top.group(1) if top else "missing"
if len(set(versions.values())) > 1:
    problems.append("versions don't match: " + ", ".join(f"{k} {v}" for k, v in versions.items()))

# 4. Every JSON file in the plugin and the manifests parses.
for f in text_files(plugin) + [root / ".codex-plugin" / "plugin.json", root / ".claude-plugin" / "marketplace.json"]:
    if f.suffix == ".json" and f.exists():
        try:
            json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            problems.append(f"{f.relative_to(root)}: invalid JSON ({e})")

if problems:
    print("Plugin checks failed:")
    for p in problems:
        print("  " + p)
    sys.exit(1)
print(f"Plugin checks passed (version {versions['CHANGELOG.md']}).")
EOF
