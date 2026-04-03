#!/bin/bash
# Daily Study Curation Pipeline
# 사용법: ./run.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# output 디렉토리 생성
mkdir -p output

echo "=== Daily Study Pipeline ==="
echo "날짜: $(date +%Y-%m-%d)"
echo "설정 파일: config.yaml"
echo ""

# config.yaml로부터 프롬프트 생성
echo "[1/2] 프롬프트 생성 중..."
PROMPT=$(python3 build_prompt.py)

if [ -z "$PROMPT" ]; then
    echo "ERROR: 프롬프트 생성 실패"
    exit 1
fi

echo "[2/2] Claude CLI 실행 중... (검색 및 리포트 생성)"
echo ""

# Claude CLI 실행
# ToolSearch: deferred 도구(WebSearch, WebFetch) 로딩에 필요
# WebSearch/WebFetch: 웹 검색 및 페이지 내용 수집
# Write: 리포트 파일 저장
# Read: 파일 읽기
claude -p "$PROMPT" \
    --allowedTools "ToolSearch,WebSearch,WebFetch,Write,Read" \
    --permission-mode bypassPermissions

echo ""

# docs 동기화 (웹 서빙용)
echo "[3/3] 웹 문서 동기화 중..."
python3 sync_docs.py

echo ""
echo "=== 완료 ==="
echo "리포트 위치: output/"
ls -la output/*.md 2>/dev/null | tail -1
echo ""
echo "웹으로 확인: ./serve.sh → http://localhost:8000"
