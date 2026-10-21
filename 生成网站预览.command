#!/bin/bash
# Run from Finder or a terminal; paths with spaces and Chinese are supported.
PREVIEW_PROJECT_DIR="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 1
/usr/bin/python3 "$PREVIEW_PROJECT_DIR/scripts/preview_site.py" "$@"
PREVIEW_RESULT=$?
if [ "$PREVIEW_RESULT" -ne 0 ] && [ -t 0 ]; then
  printf '\n生成失败，请保留上面的提示。按回车关闭此窗口……'
  read -r
fi
exit "$PREVIEW_RESULT"
