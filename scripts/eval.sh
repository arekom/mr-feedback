#!/bin/sh
# Runs the evals against the plugin. They live outside the plugin folder because
# Anthropic's directory checks every file in it. Options go to `claude plugin eval`.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$root/plugins/mr-feedback" "$tmp/mr-feedback"
cp -R "$root/evals" "$tmp/mr-feedback/evals"
claude plugin eval "$tmp/mr-feedback" "$@"
