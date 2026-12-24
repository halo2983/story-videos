#!/bin/bash
# publish.sh video.mp4 slug : puts one video on the "upload" branch and prints its public link.
# The branch holds only the latest video, so the repository stays small.
set -e
V=$(realpath "$1"); S="$(date +%Y%m%d-%H%M)-$2.mp4"; R=$(git remote get-url origin); T=$(mktemp -d)
git -C "$T" init -q -b upload; cp "$V" "$T/$S"; git -C "$T" add .; 
git -C "$T" -c user.name="$(git config user.name || echo Claude)" -c user.email="$(git config user.email || echo noreply@anthropic.com)" commit -qm "Video $S"
git -C "$T" push -q --force "$R" upload
L="https://raw.githubusercontent.com/$(echo "$R" | sed -E 's#.*github.com[:/]##; s#\.git$##; s#^.*/git/##')/upload/$S"
for i in $(seq 12); do [ "$(curl -sIL -o /dev/null -w '%{http_code}' "$L")" = 200 ] && { echo "$L"; exit 0; }; sleep 5; done
echo "link not reachable: $L" >&2; exit 1
