#!/bin/bash
# publish_many.sh file1 file2 ... : puts several files on the "upload" branch together (it replaces what was there) and prints their links.
set -e
cd "$(dirname "$(realpath "$0")")/.."; R=$(git remote get-url origin); T=$(mktemp -d); git -C "$T" init -q -b upload
for f in "$@"; do cp "$f" "$T/$(date +%Y%m%d-%H%M)-$(basename "$f")"; done
git -C "$T" add .; git -C "$T" -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Files"; git -C "$T" push -q --force "$R" upload
for f in "$T"/*; do L="https://raw.githubusercontent.com/$(echo "$R" | sed -E 's#.*github.com[:/]##; s#\.git$##; s#^.*/git/##')/upload/$(basename "$f")"; for i in $(seq 12); do [ "$(curl -sIL -o /dev/null -w '%{http_code}' "$L")" = 200 ] && break; sleep 5; done; echo "$L"; done
