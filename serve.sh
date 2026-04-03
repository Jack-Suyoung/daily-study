#!/bin/bash
# 리포트를 웹으로 서빙
# 사용법: ./serve.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Daily Study Web Server ==="
echo ""

# output → docs 동기화
echo "[1/2] 리포트 동기화 중..."
python3 sync_docs.py

# MkDocs 서버 시작
echo "[2/2] 웹 서버 시작..."
echo "브라우저에서 http://localhost:8000 으로 접속하세요."
echo "종료: Ctrl+C"
echo ""
python3 -m mkdocs serve
