#!/usr/bin/env bash
# Run only after the two isolated builds agree.
set -euo pipefail
test "$(git rev-parse HEAD)" = "$(git ls-remote origin refs/heads/main | cut -f1)"
revision=$(jq -r .commit references/sloposkop/source.json)
git add -- references/sloposkop
if git diff --cached --quiet; then
    # A previous run may have pushed its commit before release creation failed.
    title=$(git log -1 --format=%s)
    [[ "$title" =~ ^Sync\ Sloposkop\ for\ (v[0-9]+\.[0-9]+\.[0-9]+)$ ]] || exit 0
    tag=$(echo "$title" | awk '{print $NF}')
    if gh release view "$tag" >/dev/null 2>&1; then
        echo "Already published $tag"
        exit 0
    fi
else
    prev=$(git tag --merged HEAD | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -1)
    tag=$(echo "$prev" | awk -F. '{print $1 "." $2 "." ($3+1)}')
    git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
        commit -m "Sync Sloposkop for $tag"
    git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin HEAD:main
fi
if git rev-parse --verify "refs/tags/$tag" >/dev/null 2>&1; then
    test "$(git rev-list -n1 "$tag")" = "$(git rev-parse HEAD)"
fi
test "$(git rev-parse HEAD)" = "$(git ls-remote origin refs/heads/main | cut -f1)"
gh release create "$tag" dist/pointnote.zip dist/SHA256SUMS --target "$(git rev-parse HEAD)" \
    --prerelease --title "PointNote $tag" \
    --notes "Обновлён встроенный [Слопоскоп](https://github.com/beaverbeard/sloposkop/commit/$revision). Скачайте pointnote.zip и замените папку PointNote целиком. / Updated built-in visual review. Replace the PointNote folder with the new ZIP."
