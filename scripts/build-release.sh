#!/usr/bin/env bash
# Builds release archives for SpecialSkills.
# Usage: scripts/build-release.sh <version>   (e.g. 0.1.1)
# Output in dist/:
#   SpecialSkills-<version>-en.zip   bundle: one <skill>.zip per English skill + README, LICENSE, NOTICE, CHANGELOG
#   SpecialSkills-<version>-pl.zip   bundle: one <skill>.zip per Polish skill + README, LICENSE, NOTICE, CHANGELOG
#   skills-en/<skill>.zip            the same single-skill archives as in the English bundle
#   SHA256SUMS.txt                   checksums of all archives
# Each single-skill archive holds <skill>/SKILL.md (plus references/) with LICENSE and NOTICE.md,
# ready to upload on its own.
set -euo pipefail

version="${1:?usage: build-release.sh <version>}"
root="$(cd "$(dirname "$0")/.." && pwd)"
dist="$root/dist"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

rm -rf "$dist"
mkdir -p "$dist/skills-en"

build_edition() {
  # $1 = source directory with skill folders, $2 = edition (en|pl)
  local src="$1" ed="$2"
  local skills="$work/skills-$ed"
  local bundle="$work/SpecialSkills-$version-$ed"
  mkdir -p "$skills" "$bundle"

  # 1. Single-skill archives.
  for dir in "$src"/*/; do
    [ -f "$dir/SKILL.md" ] || continue
    local name
    name="$(basename "$dir")"
    cp -R "$dir" "$skills/$name"
    cp "$root/LICENSE" "$root/NOTICE.md" "$skills/$name/"
    (cd "$skills" && zip -qrX "$bundle/$name.zip" "$name")
  done

  # 2. Documentation next to the skill archives.
  cp "$root/LICENSE" "$root/NOTICE.md" "$bundle/"
  if [ "$ed" = "en" ]; then cp "$root/README.md" "$bundle/"; else cp "$root/README.pl.md" "$bundle/README.md"; fi
  [ -f "$root/CHANGELOG.md" ] && cp "$root/CHANGELOG.md" "$bundle/"

  # 3. Bundle archive (zip of zips).
  (cd "$work" && zip -qrX "$dist/SpecialSkills-$version-$ed.zip" "SpecialSkills-$version-$ed")
}

build_edition "$root" en
build_edition "$root/pl" pl

cp "$work/SpecialSkills-$version-en/"*.zip "$dist/skills-en/"

(cd "$dist" && find . -name '*.zip' -type f | sort | xargs sha256sum > SHA256SUMS.txt)
echo "Built $(find "$dist" -name '*.zip' | wc -l) archives in $dist"
