#!/usr/bin/env python3
"""
config.yaml을 읽어 prompt_template.md에 값을 주입하여 최종 프롬프트를 생성합니다.
stdout으로 출력하므로 run.sh에서 캡처하여 claude CLI에 전달합니다.
"""

import yaml
import json
import sys
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR / "config.yaml"
TEMPLATE_PATH = SCRIPT_DIR / "prompt_template.md"
HISTORY_PATH = SCRIPT_DIR / "history.json"


def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_template():
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        return f.read()


def build_keywords_section(keywords):
    return "\n".join(f"- {kw}" for kw in keywords)


def build_follow_section(follow):
    lines = []
    if follow.get("people"):
        lines.append("### 인물")
        for p in follow["people"]:
            affil = f" ({p['affiliation']})" if p.get("affiliation") else ""
            lines.append(f"- {p['name']}{affil}")
    if follow.get("organizations"):
        lines.append("\n### 조직")
        for org in follow["organizations"]:
            url = f" — {org['url']}" if org.get("url") else ""
            lines.append(f"- {org['name']}{url}")
    return "\n".join(lines)


def build_sources_section(sources, keywords):
    lines = []
    enabled = sorted(
        [s for s in sources if s.get("enabled", True)],
        key=lambda s: s.get("priority", 99),
    )
    for src in enabled:
        lines.append(f"### {src['name']} (우선순위: {src['priority']})")
        lines.append(f"- 최대 항목: {src.get('max_items', 5)}개")
        lines.append("- 검색 쿼리:")
        query_tmpl = src.get("search_query", "{keyword}")
        for kw in keywords:
            query = query_tmpl.replace("{keyword}", kw)
            lines.append(f'  - "{query}"')
        lines.append("")
    return "\n".join(lines)


def load_history():
    if HISTORY_PATH.exists():
        with open(HISTORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def build_history_section(history):
    if not history:
        return "(이전에 수집한 자료 없음)"
    lines = []
    for item in history[-100:]:  # 최근 100개만 포함 (프롬프트 길이 관리)
        lines.append(f"- [{item.get('date', '')}] {item.get('title', '')} — {item.get('url', '')}")
    return "\n".join(lines)


def build_output_filename(config):
    today = datetime.now().strftime("%Y-%m-%d")
    keywords = config.get("keywords", [])
    # 파일명용 키워드: 첫 3개, 영문/숫자만, 소문자, 하이픈 연결
    short_keywords = []
    for kw in keywords[:3]:
        clean = kw.split("(")[0].strip().lower().replace(" ", "-")
        clean = "".join(c for c in clean if c.isalnum() or c == "-")
        short_keywords.append(clean)
    keyword_slug = "_".join(short_keywords)
    return f"{today}_{keyword_slug}.md"


def main():
    config = load_config()
    template = load_template()

    today_date = datetime.now().strftime("%Y-%m-%d")
    keywords = config.get("keywords", [])
    follow = config.get("follow", {})
    sources = config.get("sources", [])
    processing = config.get("processing", {})
    output_cfg = config.get("output", {})

    output_dir = output_cfg.get("directory", "./output")
    filename = build_output_filename(config)
    output_path = f"{output_dir}/{filename}"

    style = processing.get("style", "detailed")
    language = processing.get("language", "ko")
    language_label = "한국어" if language == "ko" else "English"
    max_total = processing.get("max_total_items", 15)
    keywords_display = ", ".join(keywords)
    history = load_history()
    history_path_str = str(HISTORY_PATH)

    prompt = template.replace("{today_date}", today_date)
    prompt = prompt.replace("{keywords_section}", build_keywords_section(keywords))
    prompt = prompt.replace("{follow_section}", build_follow_section(follow))
    prompt = prompt.replace("{sources_section}", build_sources_section(sources, keywords))
    prompt = prompt.replace("{processing_style}", style)
    prompt = prompt.replace("{language_label}", language_label)
    prompt = prompt.replace("{max_total_items}", str(max_total))
    prompt = prompt.replace("{output_path}", output_path)
    prompt = prompt.replace("{keywords_display}", keywords_display)
    prompt = prompt.replace("{history_section}", build_history_section(history))
    prompt = prompt.replace("{history_path}", history_path_str)

    print(prompt)


if __name__ == "__main__":
    main()
