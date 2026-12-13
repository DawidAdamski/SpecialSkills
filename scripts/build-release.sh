#!/usr/bin/env bash
# Builds release archives for SpecialSkills.
# Usage: scripts/build-release.sh <version>   (e.g. 0.1.0)
# Output in dist/:
#   SpecialSkills-<version>-en.zip     all English skills (repository root)
#   SpecialSkills-<version>-pl.zip     all Polish skills (pl/)
#   skills-en/<skill>.zip              one English skill per archive, ready to upload as a single skill
# Every skill folder inside the archives gets a copy of LICENSE and NOTICE.md.
set -euo pipefail

version="${1:?usage: build-release.sh <version>}"
root="$(cd "$(dirname "$0")/.." && pwd)"
dist="$root/dist"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

rm -rf "$dist"
mkdir -p "$dist/skills-en"

stage_edition() {
  # $1 = source directory with skill folders, $2 = edition name (en|pl)
  local src="$1" ed="$2"
  local out="$work/SpecialSkills-$version-$ed"
  mkdir -p "$out"
  for dir in "$src"/*/; do
    [ -f "$dir/SKILL.md" ] || continue
    local name
    name="$(basename "$dir")"
    cp -R "$dir" "$out/$name"
    cp "$root/LICENSE" "$root/NOTICE.md" "$out/$name/"
  done
  cp "$root/LICENSE" "$root/NOTICE.md" "$out/"
  if [ "$ed" = "en" ]; then cp "$root/README.md" "$out/"; else cp "$root/README.pl.md" "$out/README.md"; fi
  [ -f "$root/CHANGELOG.md" ] && cp "$root/CHANGELOG.md" "$out/"
  (cd "$work" && zip -qrX "$dist/SpecialSkills-$version-$ed.zip" "SpecialSkills-$version-$ed")
}

stage_edition "$root" en
stage_edition "$root/pl" pl

# One archive per English skill: <skill>/SKILL.md (+ references, LICENSE, NOTICE) at the top level.
for dir in "$work/SpecialSkills-$version-en"/*/; do
  name="$(basename "$dir")"
  (cd "$work/SpecialSkills-$version-en" && zip -qrX "$dist/skills-en/$name.zip" "$name")
done

(cd "$dist" && find . -name '*.zip' -type f | sort | xargs sha256sum > SHA256SUMS.txt)
echo "Built $(find "$dist" -name '*.zip' | wc -l) archives in $dist"
