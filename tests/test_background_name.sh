#!/bin/sh
set -eu

repo_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
function_source=$(sed -n '/^valid_background_name() {/,/^}/p' \
	"$repo_root/root/usr/libexec/rpcd/luci.argondash")
[ -n "$function_source" ] || { echo "validator function not found" >&2; exit 1; }
eval "$function_source"

expect_valid() {
	if ! valid_background_name "$1"; then
		echo "expected valid filename: $1" >&2
		exit 1
	fi
}

expect_invalid() {
	if valid_background_name "$1"; then
		echo "expected invalid filename: $1" >&2
		exit 1
	fi
}

expect_valid 'wallpaper.jpg'
expect_valid 'clip.webm'
expect_valid 'PHOTO.PNG'
expect_valid '.hidden.png'
expect_invalid ''
expect_invalid 'README.md'
expect_invalid '../wallpaper.png'
expect_invalid 'a/../wallpaper.png'
expect_invalid 'double..dot.png'
expect_invalid 'no-extension'
expect_invalid '.'
expect_invalid '..'

echo 'background filename validator: 12 cases passed'
