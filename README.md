# 오늘의 돈되는 정보 (MoneyNote)

지원금·환급, 공모주, 할인·이벤트를 매일 정리하는 정적 정보 사이트입니다.
GitHub Pages로 배포되며, 모든 페이지는 `build.py`가 `posts/*.json`에서 생성합니다.

## 새 글 추가하기

1. `posts/` 폴더에 JSON 파일을 하나 만듭니다. 파일명은 `YYYY-MM-DD-슬러그.json` 형식을 권장합니다.
2. 아래 형식을 채웁니다.

```json
{
  "slug": "url에-쓸-영문-슬러그",
  "title": "글 제목",
  "category": "deal",
  "date": "2026-12-07",
  "checked": "2026-12-07",
  "summary": "목록 카드에 보일 두세 줄 요약",
  "seo_description": "검색 결과에 노출될 설명 (150자 내외)",
  "tags": ["태그1", "태그2"],
  "blocks": [
    { "type": "p", "text": "본문 문단. **굵게**와 [링크](https://example.com)를 쓸 수 있습니다." },
    { "type": "h2", "text": "소제목" },
    { "type": "ul", "items": ["항목1", "항목2"] },
    { "type": "table", "head": ["열1", "열2"], "rows": [["값1", "값2"]] },
    { "type": "note", "label": "참고", "text": "강조 박스" }
  ],
  "sources": [["출처 이름", "https://example.com"]]
}
```

3. `python3 build.py` 를 실행합니다. `index.html`, `category/*.html`, `posts/*.html`,
   `sitemap.xml`, `rss.xml` 이 다시 생성됩니다.
4. `git add -A && git commit -m "Add post: 제목" && git push`

## 카테고리

| 키 | 이름 |
| --- | --- |
| `ipo` | 공모주 |
| `money` | 지원금·환급 |
| `deal` | 할인·이벤트 |

## 로컬 미리보기

```bash
python3 -m http.server 8000
# http://localhost:8000
```
