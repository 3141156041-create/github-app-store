#!/bin/bash
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
command -v python3 >/dev/null || { echo "[需要 Python] https://www.python.org/downloads/ 或下载 Releases 版"; read -p "按回车关闭..."; exit 1; }
if [ $# -eq 0 ]; then python3 -m github_app_store open; else python3 -m github_app_store "$@"; fi
read -p "按回车关闭..."
