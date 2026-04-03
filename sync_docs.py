#!/usr/bin/env python3
"""
output/ 디렉토리의 리포트를 docs/reports/로 복사하고
mkdocs.yml의 nav 섹션을 자동 업데이트합니다.
"""

import re
import shutil
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR / "output"
DOCS_REPORTS_DIR = SCRIPT_DIR / "docs" / "reports"
MKDOCS_YML = SCRIPT_DIR / "mkdocs.yml"


def sync():
    DOCS_REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # output/*.md → docs/reports/ 복사
    reports = sorted(OUTPUT_DIR.glob("*.md"), reverse=True)
    for report in reports:
        dest = DOCS_REPORTS_DIR / report.name
        shutil.copy2(report, dest)

    # nav YAML 블록 생성
    report_lines = []
    for report in reports:
        stem = report.stem
        parts = stem.split("_", 1)
        date = parts[0]
        keywords = parts[1].replace("_", ", ").replace("-", " ") if len(parts) > 1 else ""
        title = f"{date} — {keywords}"
        report_lines.append(f'        - "{title}": reports/{report.name}')

    nav_block = "nav:\n"
    nav_block += "  - Home: index.md\n"
    nav_block += "  - Reports:\n"
    nav_block += "\n".join(report_lines) + "\n" if report_lines else ""
    nav_block += "  - 설정 가이드: guide.md\n"

    # mkdocs.yml 읽기
    content = MKDOCS_YML.read_text(encoding="utf-8")

    # 기존 nav 섹션 교체 또는 추가
    if re.search(r"^nav:", content, re.MULTILINE):
        # nav: 부터 다음 최상위 키 또는 파일 끝까지 교체
        content = re.sub(
            r"^nav:.*?(?=^\w|\Z)",
            nav_block,
            content,
            flags=re.MULTILINE | re.DOTALL,
        )
    else:
        content += "\n" + nav_block

    MKDOCS_YML.write_text(content, encoding="utf-8")
    print(f"동기화 완료: {len(reports)}개 리포트")


if __name__ == "__main__":
    sync()
