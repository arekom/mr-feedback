#!/bin/sh
# Runs the evals against the plugin. They live outside the plugin folder because
# Anthropic's directory checks every file in it. Options go to `claude plugin eval`.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$root/plugins/mr-feedback" "$tmp/mr-feedback"
cp -R "$root/evals" "$tmp/mr-feedback/evals"
# The default judge gave different verdicts on near-identical answers, so use a stronger one.
# Pinned: Sonnet 5.5 failed correct answers that 5.6 passed, and both caught the wrong ones.
claude plugin eval "$tmp/mr-feedback" --judge-model claude-sonnet-5-6 "$@"
