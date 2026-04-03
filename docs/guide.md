# 설정 가이드

## config.yaml 설정

### 키워드 수정

```yaml
keywords:
  - autonomous driving
  - VLA (Vision-Language-Action)
  - AI foundation model
  # 추가/삭제 자유롭게
  - occupancy network        # 추가 예시
  - diffusion policy         # 추가 예시
```

### 팔로우 인물/조직 수정

```yaml
follow:
  people:
    - name: Dario Amodei
      affiliation: Anthropic CEO
    - name: Sam Altman
      affiliation: OpenAI CEO
    - name: 노정석
      affiliation: AI researcher
    # 새 인물 추가
    - name: Andrej Karpathy
      affiliation: AI educator

  organizations:
    - name: Waymo
      url: https://waymo.com/blog/
    # 새 조직 추가
    - name: Tesla AI
      url: https://www.tesla.com/AI
```

### 소스 설정

각 소스별로 활성화/비활성화, 우선순위, 최대 수집 수를 조절할 수 있습니다.

```yaml
sources:
  - name: arXiv
    enabled: true          # false로 변경 시 비활성화
    priority: 1            # 숫자가 낮을수록 우선
    search_query: "arxiv.org {keyword} latest research paper"
    max_items: 5

  - name: YouTube
    enabled: false         # 비활성화 예시
    priority: 4
    search_query: "youtube.com {keyword} latest talk lecture"
    max_items: 3
```

`search_query`의 `{keyword}`는 실행 시 keywords 목록의 각 항목으로 자동 치환됩니다.

### 가공 수준 조절

```yaml
processing:
  style: detailed    # 옵션: minimal | summary | detailed
  language: ko       # 옵션: ko | en
  max_total_items: 5 # 리포트에 포함할 총 항목 수
```

| style | 설명 | 항목당 분량 |
|-------|------|-----------|
| `minimal` | 제목 + 한줄 요약 + 링크 | ~50자 |
| `summary` | 핵심 요약 | 200~400자 |
| `detailed` | 논문형 심층 분석 (배경, 방법론, 결과, 시사점) | 3000~5000자 |

## 중복 방지

- 한 번 수집된 자료는 `history.json`에 자동 기록됩니다.
- 다음 실행 시 이전에 수집한 자료는 자동으로 제외됩니다.
- 히스토리를 초기화하려면 `history.json`을 삭제하면 됩니다.

```bash
rm history.json
```

## 자주 쓰는 조합 예시

**빠른 훑어보기** (5분 분량):
```yaml
processing:
  style: summary
  max_total_items: 10
```

**심층 학습** (20분 분량, 기본값):
```yaml
processing:
  style: detailed
  max_total_items: 5
```

**특정 주제 집중 탐색**:
```yaml
keywords:
  - world model autonomous driving
processing:
  style: detailed
  max_total_items: 3
```

## 웹 서빙

```bash
# 로컬 웹 서버 시작 (http://localhost:8000)
./serve.sh

# 정적 사이트 빌드 (배포용)
mkdocs build
```
