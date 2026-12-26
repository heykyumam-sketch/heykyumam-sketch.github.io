#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
오늘의 돈되는 정보 (MoneyNote) 정적 사이트 빌더.

posts/*.json 을 읽어 아래 파일을 생성합니다.

    index.html
    category/{category}.html
    posts/{slug}.html
    about.html
    privacy.html
    contact.html
    404.html
    sitemap.xml
    robots.txt
    rss.xml

사용법
    python3 build.py

새 글을 추가할 때는 posts/ 폴더에 JSON 파일 하나를 만들고 build.py 를 실행한 뒤
커밋·푸시하면 됩니다.
"""

import hashlib
import html
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "posts"

import housing_page
import ev_subsidy_page

SITE_URL = "https://heykyumam-sketch.github.io"
SITE_NAME = "오늘의 돈되는 정보"
SITE_EN = "MoneyNote"
SITE_DESC = "증시·반도체, 지원금·환급, 공모주, 할인·이벤트를 매일 짧게 정리합니다."
KST = timezone(timedelta(hours=9))

# 운영 주체 표기와 공용 문의 창구. 개인 실명·개인 연락처는 쓰지 않습니다.
OPERATOR = "MoneyNote 편집팀"
CONTACT_EMAIL = "medikuripartners@gmail.com"
POLICY_DATE = "2026-12-10"

# Google Analytics 4 측정 ID. 값(예: "G-XXXXXXXXXX")을 넣으면 모든 페이지 <head>에
# GA4 태그가 자동으로 들어갑니다. 비어 있으면 아무것도 넣지 않습니다.
# 2026-12-10 생성: 계정 MoneyNote / 속성 MoneyNote / 스트림 "MoneyNote 웹"(16514607729)
GA_MEASUREMENT_ID = "G-FHPGVHH5TJ"

# Google AdSense 게시자 ID. 값("ca-pub-...")을 넣으면 모든 페이지 <head>에 애드센스
# 코드 스니펫이 자동으로 들어가고, 루트에 ads.txt가 생성됩니다.
# 2026-12-17 애드센스 가입(pub-7727632278879933) 후 연결.
# 주의: shiny.html(시니 공식 허브 미러)은 이 스크립트가 만들지 않는 정적 파일이며
#       무광고 원칙에 따라 애드센스 코드를 넣지 않습니다.
AD_CLIENT = "ca-pub-7727632278879933"
ADS_TXT_LINES = [
    "google.com, pub-7727632278879933, DIRECT, f08c47fec0942fa0",
]

PRETENDARD = (
    "https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/variable/"
    "pretendardvariable-dynamic-subset.css"
)

# 2026-12-20: MoneyNote 일반 목록·피드·사이트맵에서는 시니(Shiny)·음악 관련 글을 제외합니다.
# (시니 공식 허브는 https://shinymgmt.github.io/ 로 따로 운영하고,
#  shiny.html 은 매체 제출용 무광고 정적 미러로 그대로 둡니다.)
# "music" 은 기존 글 페이지(posts/shiny-love-or-pain-7-tracks.html)를 렌더링하기 위한 정의만 남기고
# 목록·카테고리·피드·사이트맵 대상에서는 뺍니다.
CATEGORIES = {
    "stock": {"name": "증시", "desc": "삼성전자·SK하이닉스와 오늘 시장에서 볼 것만 골라 짧게 정리합니다.", "color": "#1e40af"},
    "ipo": {"name": "공모주", "desc": "청약 일정과 공모가, 주간사를 한 번에 확인합니다.", "color": "#4338ca"},
    "money": {"name": "지원금·환급", "desc": "받을 수 있는데 몰라서 놓치는 돈을 찾습니다.", "color": "#0b7a6b"},
    "deal": {"name": "할인·이벤트", "desc": "마감 전에 챙겨야 할 무료 응모와 할인 소식을 모읍니다.", "color": "#b45309"},
    "music": {"name": "음악", "desc": "새로 나온 음원과 밤에 어울리는 곡을 짧게 소개합니다.", "color": "#6d28d9"},
}
CAT_ORDER = ["stock", "ipo", "money", "deal"]

# 글 카테고리가 아닌 고정 페이지
NEWS_PATH = "category/news.html"
CALC_PATH = "calculator.html"
HOUSING_PATH = "housing.html"
EV_PATH = "ev-subsidy.html"

# 카테고리 상단에 붙는 관련 계산기 바로가기 링크
CATEGORY_CALC_LINKS = {
    "stock": ("🧮", [("/calculator.html#stock", "주식 수익률"), ("/calculator.html#dividend", "배당 계산기"), ("/calculator.html#gold", "금시세 환산")]),
    "ipo": ("🧮", [("/calculator.html#ipo", "공모주 증거금 계산기")]),
    "money": ("🧮", [("/calculator.html#yearend", "연말정산 카드공제"), ("/calculator.html#taxfree", "절세 계좌"), ("/calculator.html#loan", "대출 이자"), ("/calculator.html#cartax", "자동차세 연납"), ("/calculator.html#acquisition", "취득세"), ("/calculator.html#capital", "양도세"), ("/ev-subsidy.html", "전기차 보조금"), ("/housing.html", "청약 가점")]),
    "deal": ("🔮", [("/calculator.html#fortune", "2027 신년운세"), ("/calculator.html#tojeong", "토정비결"), ("/calculator.html#compat", "궁합")]),
}

# 글 본문 하단에 붙는 관련 계산기 앵커 링크 (slug -> [(href, label)])
POST_CALC_LINKS = {
    "year-end-tax-credit-3": [("/calculator.html#yearend", "연말정산 카드공제 계산기")],
    "year-end-hidden-refunds-4": [("/calculator.html#yearend", "연말정산 카드공제 계산기")],
    "car-tax-december-2nd": [("/calculator.html#cartax", "자동차세 연납 계산기"), ("/ev-subsidy.html", "2026 전기차 보조금 계산기·지역별 잔여")],
    "2026-12-ipo-subscription-schedule": [("/calculator.html#ipo", "공모주 증거금 계산기")],
    "ipo-dec-third-week-two-left": [("/calculator.html#ipo", "공모주 증거금 계산기")],
    "ipo-dec-fourth-week-listings": [("/calculator.html#ipo", "공모주 증거금 계산기")],
    "year-end-dividend-record-date-2026": [("/calculator.html#dividend", "배당금 세후 계산기"), ("/calculator.html#stock", "주식 수익률 계산기")],
    "ev-subsidy-2027-pv5-cargo": [("/ev-subsidy.html", "2026 전기차 보조금 계산기·지자체별 잔여 물량"), ("/ev-subsidy.html#schedule", "2027 지자체 공고 일정"), ("/calculator.html#acquisition", "취득세 계산기")],
    "smallbiz-voucher-dec31-extension": [("/ev-subsidy.html", "소상공인 전기화물차 보조금·2027 일정")],
    "2026-12-card-events-no-spend-condition": [("/calculator.html#yearend", "연말정산 카드공제 계산기")],
    "samsung-hynix-fomc-3-things": [("/calculator.html#stock", "주식 수익률 계산기")],
    "fomc-hike-result-quad-witching": [("/calculator.html#stock", "주식 수익률 계산기")],
    "kospi200-semi-plunge": [("/calculator.html#stock", "주식 수익률 계산기")],
    "skhynix-buyback-end-week": [("/calculator.html#stock", "주식 수익률 계산기")],
    "samsung-texas-133b-semi-rally": [("/calculator.html#stock", "주식 수익률 계산기")],
    "micron-record-q2-guide": [("/calculator.html#stock", "주식 수익률 계산기"), ("/calculator.html#dividend", "배당금 세후 계산기")],
    "2027-january-rule-changes": [("/calculator.html#cartax", "1월 자동차세 연납 계산기"), ("/calculator.html#yearend", "연말정산 카드공제 계산기")],
    "2027-tax-free-accounts-3": [("/calculator.html#taxfree", "절세 계좌 비교·절세액 계산기"), ("/calculator.html#compound", "적립식 복리 계산기"), ("/calculator.html#dividend", "배당금 세후 계산기")],
    "2027-year-end-tax-checklist": [("/calculator.html#yearend", "연말정산 카드공제 계산기")],
    "2027-loan-rules-jeonse-dsr": [("/calculator.html#loan", "대출 이자 계산기"), ("/housing.html", "청약 가점·GTX·3기 신도시 허브")],
    "2027-cheongyak-gajeom-special-supply": [("/housing.html#score", "청약 가점 계산기"), ("/housing.html#special", "특별공급 핵심 기준"), ("/housing.html#cutoff", "2026년 청약 커트라인")],
    "2027-gtx-a-f-opening-transfer": [("/housing.html#gtx", "GTX A~F 노선별 현황"), ("/housing.html#newtown", "3기 신도시 6개 지구 비교"), ("/housing.html", "청약 가점·GTX·3기 신도시 허브")],
    "2027-comprehensive-income-tax-freelancer": [("/calculator.html#taxfree", "절세 계좌 비교·절세액 계산기"), ("/calculator.html#yearend", "연말정산 카드공제 계산기"), ("/calculator.html#compound", "적립식 복리 계산기")],
}

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")

# --------------------------------------------------------------------------- #
# 알리익스프레스 공식 프로모션 배너 (어필리에이트)
#   출처: portals.aliexpress.com > Ad Center > Campaign Banner > Get Link
#   캠페인이 바뀌면 아래 값을 새 캠페인의 배너·링크로 교체하고
#   assets/banners/ 에 이미지를 함께 내려받으면 됩니다.
#   until(종료 시각, KST)이 지나면 자동으로 배너를 내립니다.
# --------------------------------------------------------------------------- #
PROMO = {
    "campaign": "1220-1223 Brand Day (for Northern Hemisphere)",
    "until": "2026-12-24 17:00",  # KST. 12/23 23:59 PT(미국 태평양시각) 종료 시점
    "label": "AD · 알리익스프레스 브랜드데이",
    "alt": "알리익스프레스 브랜드데이, 브랜드+에서 안심 쇼핑 배너",
    "wide": {
        "src": "/assets/banners/ali-1220-brandday-725x90.png",
        "w": 725,
        "h": 90,
        "url": "https://s.click.aliexpress.com/e/_c31zl4Ut?bz=725*90",
    },
    "square": {
        "src": "/assets/banners/ali-1220-brandday-300x250.png",
        "w": 300,
        "h": 250,
        "url": "https://s.click.aliexpress.com/e/_c31zl4Ut?bz=300*250",
    },
    "note": (
        "이 배너에는 알리익스프레스 어필리에이트 제휴 링크가 포함되어 있으며, "
        "구매 시 일정액의 수수료를 제공받을 수 있습니다. "
        "알리익스프레스 브랜드데이 캠페인(2026년 12월 20일~23일, 미국 태평양시각) "
        "공식 배너입니다."
    ),
}


def promo_anchor(item, variant):
    return (
        '<a class="promo-link promo-%s" href="%s" target="_blank" '
        'rel="noopener noreferrer nofollow sponsored">'
        '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">'
        "</a>"
        % (
            variant,
            html.escape(item["url"], quote=True),
            html.escape(item["src"], quote=True),
            html.escape(PROMO["alt"], quote=True),
            item["w"],
            item["h"],
        )
    )


def promo_banner():
    """진행 중인 알리 캠페인 배너. 판매 기간이 끝나면 빈 문자열을 돌려줍니다."""
    now = datetime.now(KST).strftime("%Y-%m-%d %H:%M")
    if now > PROMO["until"]:
        return ""
    return """<aside class="promo" aria-label="알리익스프레스 프로모션 배너">
  <p class="promo-label">%s</p>
  %s
  %s
  <p class="promo-note">%s</p>
</aside>""" % (
        inline(PROMO["label"]),
        promo_anchor(PROMO["wide"], "wide"),
        promo_anchor(PROMO["square"], "square"),
        inline(PROMO["note"]),
    )


def _asset_version(name):
    path = ROOT / "assets" / name
    if not path.exists():
        return "1"
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


# --------------------------------------------------------------------------- #
# 문자열 도우미
# --------------------------------------------------------------------------- #
def inline(text):
    out = html.escape(text, quote=False)
    out = LINK_RE.sub(
        lambda m: '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
        % (m.group(2), m.group(1)),
        out,
    )
    out = BOLD_RE.sub(lambda m: "<strong>%s</strong>" % m.group(1), out)
    return out


def plain(text):
    text = LINK_RE.sub(lambda m: m.group(1), text)
    return BOLD_RE.sub(lambda m: m.group(1), text)


def kdate(iso):
    return iso.replace("-", ".")


def human_date(iso):
    d = datetime.strptime(iso, "%Y-%m-%d")
    return "%d년 %d월 %d일" % (d.year, d.month, d.day)


def blocks_text(blocks, prose_only=False):
    """본문 글자를 이어 붙입니다. prose_only면 표·구매 버튼처럼 훑어보는 요소는 빼고
    실제로 읽는 문장만 세어 읽는 시간 계산에 씁니다."""
    chunks = []
    for b in blocks:
        t = b.get("type")
        if t in ("p", "h2", "h3", "note", "quote"):
            chunks.append(plain(b.get("text", "")))
        elif t in ("ul", "ol"):
            chunks.extend(plain(x) for x in b.get("items", []))
        elif t == "table" and not prose_only:
            chunks.extend(plain(str(c)) for c in b.get("head", []))
            for row in b.get("rows", []):
                chunks.extend(plain(str(c)) for c in row)
        elif t == "dl":
            for k, v in b.get("items", []):
                chunks.append(plain(k) + " " + plain(v))
        elif t == "cta":
            chunks.append(plain(b.get("text", "")))
            if not prose_only:
                chunks.append(plain(b.get("note", "")))
    return " ".join(chunks)


# --------------------------------------------------------------------------- #
# 본문
# --------------------------------------------------------------------------- #
def render_blocks(blocks):
    parts = []
    h2_count = 0
    for block in blocks:
        kind = block.get("type")
        if kind == "h2":
            h2_count += 1
            parts.append('<h2 id="s%d">%s</h2>' % (h2_count - 1, inline(block["text"])))
        elif kind == "h3":
            parts.append("<h3>%s</h3>" % inline(block["text"]))
        elif kind == "p":
            parts.append("<p>%s</p>" % inline(block["text"]))
        elif kind == "ul":
            parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in block["items"]))
        elif kind == "ol":
            parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x) for x in block["items"]))
        elif kind == "table":
            heads = block["head"]
            head_html = "".join(
                '<th scope="col">%s</th>' % inline(str(c)) for c in heads
            )
            trs = []
            for row in block["rows"]:
                tds = []
                for i, cell in enumerate(row):
                    label = heads[i] if i < len(heads) else ""
                    tds.append(
                        '<td role="cell" data-label="%s">%s</td>'
                        % (html.escape(str(label), quote=True), inline(str(cell)))
                    )
                trs.append('<tr role="row">%s</tr>' % "".join(tds))
            cap = block.get("caption")
            cap_html = "<caption>%s</caption>" % inline(cap) if cap else ""
            parts.append(
                '<div class="table-wrap"><table role="table">%s'
                '<thead role="rowgroup"><tr role="row">%s</tr></thead>'
                '<tbody role="rowgroup">%s</tbody></table></div>'
                % (cap_html, head_html, "".join(trs))
            )
        elif kind == "note":
            parts.append(
                '<div class="callout"><span class="callout-label">%s</span><p>%s</p></div>'
                % (inline(block.get("label", "참고")), inline(block["text"]))
            )
        elif kind == "quote":
            parts.append("<blockquote><p>%s</p></blockquote>" % inline(block["text"]))
        elif kind == "dl":
            rows = "".join(
                '<div class="dl-row"><dt>%s</dt><dd>%s</dd></div>' % (inline(k), inline(v))
                for k, v in block["items"]
            )
            parts.append('<dl class="dl">%s</dl>' % rows)
        elif kind == "figure":
            caption = block.get("caption")
            parts.append(
                '<figure class="post-figure">\n  <img src="%s" alt="%s" loading="lazy" decoding="async" width="%d" height="%d">%s\n</figure>'
                % (
                    html.escape(block["src"], quote=True),
                    html.escape(block.get("alt", ""), quote=True),
                    int(block.get("width", 1000)),
                    int(block.get("height", 1000)),
                    '<figcaption>%s</figcaption>' % inline(caption) if caption else "",
                )
            )
        elif kind == "gallery":
            cells = []
            for it in block.get("items", []):
                src = html.escape(it["src"], quote=True)
                cells.append(
                    '<li><a href="%s" target="_blank" rel="noopener noreferrer">'
                    '<img src="%s" alt="%s" loading="lazy" decoding="async" width="%d" height="%d">'
                    '<span>%s</span></a></li>'
                    % (
                        src, src, html.escape(it.get("alt", ""), quote=True),
                        int(it.get("width", 800)), int(it.get("height", 800)),
                        inline(it.get("caption", "")),
                    )
                )
            parts.append(
                '<section class="deal-gallery" aria-label="실제 상품 사진 더 보기">\n'
                '  <p class="deal-gallery-title">실제 상품 사진 더 보기 <span>사진을 누르면 크게 볼 수 있어요</span></p>\n'
                '  <ul class="deal-gallery-grid">%s</ul>\n'
                '</section>' % "".join(cells)
            )
        elif kind == "cta":
            if block.get("style") == "deal":
                text_html = ('<p class="deal-bottom-text">%s</p>' % inline(block["text"])) if block.get("text") else ""
                note_html = ('<p class="deal-cta-foot">%s</p>' % inline(block["note"])) if block.get("note") else ""
                parts.append(
                    '<div class="deal-bottom">\n  %s\n  <a class="deal-cta-btn" href="%s" target="_blank" '
                    'rel="noopener noreferrer nofollow sponsored">%s</a>\n  %s\n</div>'
                    % (text_html, html.escape(block["url"], quote=True), inline(block.get("label", "알리익스프레스에서 보기")) + " →", note_html)
                )
                continue
            text_html = (                '<p class="cta-text">%s</p>' % inline(block["text"]) if block.get("text") else ""
            )
            note_html = (
                '<p class="cta-note">%s</p>' % inline(block["note"]) if block.get("note") else ""
            )
            parts.append(
                '<div class="cta">\n  %s\n  <a class="cta-btn" href="%s" target="_blank" '
                'rel="noopener noreferrer nofollow sponsored">%s</a>\n  %s\n</div>'
                % (text_html, html.escape(block["url"], quote=True), inline(block.get("label", "상품 보기")), note_html)
            )
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# 공통 레이아웃
# --------------------------------------------------------------------------- #
def nav(active=""):
    active = active.lstrip("/")
    # 일반 글 카테고리
    cats = [
        ("", "전체"),
        ("category/stock.html", "증시"),
        ("category/ipo.html", "공모주"),
        ("category/money.html", "지원금·환급"),
        ("category/deal.html", "할인·이벤트"),
        (NEWS_PATH, "뉴스"),
    ]
    # 도구·계산기 웹앱 (글 카테고리와 시각적으로 구분)
    tools = [
        (CALC_PATH, "💰 돈 계산기", "금융·운세 계산기"),
        (HOUSING_PATH, "🏠 청약·GTX", "청약 가점·GTX·3기 신도시"),
        (EV_PATH, "⚡ 전기차 보조금", "전기차 보조금 계산·지자체 일정"),
    ]
    out = []
    for href, label in cats:
        cls = ' class="active"' if href == active else ""
        out.append('<a href="/%s"%s>%s</a>' % (href, cls, label))
    out.append('<span class="nav-sep" aria-hidden="true"></span>')
    for href, label, tip in tools:
        cls = "tool-link active" if href == active else "tool-link"
        out.append('<a href="/%s" class="%s" title="%s">%s</a>' % (href, cls, html.escape(tip, quote=True), label))
    out.append('<span class="nav-sep" aria-hidden="true"></span>')
    about_cls = ' class="active"' if active == "about.html" else ""
    out.append('<a href="/about.html"%s>소개</a>' % about_cls)
    return "".join(out)


def header(active=""):
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/index.html" aria-label="{SITE_NAME} 홈">
      <strong>{SITE_NAME}</strong><span>{SITE_EN}</span>
    </a>
    <nav class="site-nav" aria-label="주요 메뉴">{nav(active)}</nav>
  </div>
</header>"""


def ga_tag():
    """GA_MEASUREMENT_ID 가 설정돼 있을 때만 GA4 태그를 만듭니다."""
    if not GA_MEASUREMENT_ID:
        return ""
    return f"""<!-- Google Analytics 4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_MEASUREMENT_ID}');
</script>
"""


def footer():
    year = datetime.now(KST).year
    return f"""<footer class="site-footer">
  <div class="wrap">
    <nav class="footer-nav" aria-label="운영 정보 메뉴">
      <a href="/about.html">소개</a>
      <a href="/privacy.html">개인정보처리방침</a>
      <a href="/contact.html">문의</a>
    </nav>
    <nav class="footer-nav" aria-label="바닥글 메뉴">
      <a href="/index.html">전체 글</a>
      <a href="/category/stock.html">증시</a>
      <a href="/category/ipo.html">공모주</a>
      <a href="/category/money.html">지원금·환급</a>
      <a href="/category/deal.html">할인·이벤트</a>
      <a href="/category/news.html">뉴스</a>
      <a href="/calculator.html">💰 돈 계산기</a>
      <a href="/housing.html">🏠 청약·GTX</a>
      <a href="/ev-subsidy.html">⚡ 전기차 보조금</a>
    </nav>
    <p>본 사이트는 정보 제공 목적이며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다.</p>
    <p>일정·금액·경품은 작성 시점의 공개 자료를 기준으로 하며, 주최 기관의 사정에 따라 변경되거나 조기 종료될 수 있습니다. 응모·투자·환급 신청 전에 공식 안내를 확인하세요.</p>
    <p class="copyright">© {year} {SITE_NAME} · 운영 {OPERATOR}</p>
  </div>
</footer>"""


def adsense_tag():
    """AD_CLIENT 가 설정돼 있을 때만 애드센스 코드 스니펫을 만듭니다."""
    if not AD_CLIENT:
        return ""
    return f"""<!-- Google AdSense -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={AD_CLIENT}" crossorigin="anonymous"></script>
"""


def shell(title, description, inner, canonical, active="", extra_head="", body_class=""):
    full_title = title if title.startswith(SITE_NAME) else f"{title} · {SITE_NAME}"
    head = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="ip-CpsrQwvfGQnY3Zb2mhHhca0gN0wm1s6WBwv_kbqA" />
<meta name="google-site-verification" content="g-2Qkk8rpukan2fqZJxBTcLqRxURufSyByqKgUkWTyM" />
<meta name="naver-site-verification" content="6e72f4d5dd7e429c594a4f5d1f7830b89e046c51" />
<meta name="naver-site-verification" content="4ff050ea7178a731ca97ad2a50ce0d4e3f3cce98" />
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{html.escape(full_title)}">
<meta name="twitter:description" content="{html.escape(description)}">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{PRETENDARD}">
<link rel="stylesheet" href="/assets/style.css?v={_asset_version('style.css')}">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}" href="/rss.xml">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2317181c'/%3E%3Ctext x='32' y='44' font-size='34' font-family='sans-serif' font-weight='700' fill='%23ffffff' text-anchor='middle'%3E%E2%82%A9%3C/text%3E%3C/svg%3E">
{ga_tag()}{adsense_tag()}{extra_head}</head>
<body class="{body_class}">
<main>
{header(active)}
{inner}
</main>
{footer()}
<script src="/assets/app.js?v={_asset_version('app.js')}" defer></script>
</body>
</html>
"""
    return head


# --------------------------------------------------------------------------- #
# 리스트
# --------------------------------------------------------------------------- #
def is_deal_post(post):
    """알리 어필리에이트 글(deal 메타데이터가 있는 ali-* 글)인지 판별합니다."""
    return bool(post.get("deal")) and str(post.get("slug", "")).startswith("ali-")


def deal_item(post, cat, search):
    """메인·카테고리 목록의 알리 쇼핑 카드: 실제 상품 사진 + 1줄 가격 비교 훅 + 큰 구매 버튼."""
    deal = post["deal"]
    extra = " ".join(
        [deal.get("price", ""), deal.get("discount") or "", deal.get("product", ""), deal.get("hook", "")]
        + [plain(deal.get("price_hook", ""))]
        + [plain(x) for x in deal.get("points", [])]
    )
    search = (search + " " + extra).lower()
    off = (
        '<span class="deal-off-badge">%s</span>' % html.escape(deal["discount"])
        if deal.get("discount") else ""
    )
    badge = (
        '<span class="deal-badge deal-badge-off">%s</span>' % html.escape(deal["discount"])
        if deal.get("discount") else ""
    )
    name = (
        '<p class="deal-card-name">%s</p>' % html.escape(deal["product"])
        if deal.get("product") else ""
    )
    hook = (
        inline(deal["price_hook"]) if deal.get("price_hook")
        else '<s class="deal-was">%s</s>' % html.escape(deal.get("was", ""))
        if deal.get("was") else html.escape(deal.get("price", ""))
    )
    slug = post["slug"]
    title_attr = html.escape(post["title"], quote=True)
    return f"""<article class="item item-deal" data-post data-cat="{post['category']}" data-search="{html.escape(search, quote=True)}">
  <div class="deal-card">
    <a class="deal-thumb" href="/posts/{slug}.html" aria-label="{title_attr} 글 보기">
      <img src="{html.escape(deal['image'], quote=True)}" alt="{html.escape(deal.get('image_alt', ''), quote=True)}" width="{int(deal.get('w', 800))}" height="{int(deal.get('h', 800))}" loading="lazy" decoding="async">
      {off}
    </a>
    <div class="deal-card-body">
      <div class="item-meta"><span class="cat" style="color:{cat['color']}">{cat['name']}</span><time datetime="{post['date']}">{kdate(post['date'])}</time><span class="deal-ad">AD · 알리익스프레스</span></div>
      <a class="deal-title" href="/posts/{slug}.html"><h3>{html.escape(post['title'])}</h3></a>
      {name}
      <p class="deal-card-price">{badge}{hook}</p>
      <div class="deal-card-actions">
        <a class="deal-buy" href="{html.escape(deal['cta_url'], quote=True)}" target="_blank" rel="noopener noreferrer nofollow sponsored">{html.escape(deal.get('cta_label', '알리익스프레스에서 보기'))} →</a>
        <a class="deal-more" href="/posts/{slug}.html">상세 보기</a>
      </div>
    </div>
  </div>
</article>"""


def item(post):
    cat = CATEGORIES[post["category"]]
    search = " ".join([post["title"], post["summary"], cat["name"]] + post.get("tags", [])).lower()
    if is_deal_post(post):
        return deal_item(post, cat, search)
    return f"""<article class="item" data-post data-cat="{post['category']}" data-search="{html.escape(search, quote=True)}">
  <a href="/posts/{post['slug']}.html">
    <div class="item-meta"><span class="cat" style="color:{cat['color']}">{cat['name']}</span><time datetime="{post['date']}">{kdate(post['date'])}</time></div>
    <h3>{html.escape(post['title'])}</h3>
    <p>{html.escape(post['summary'])}</p>
  </a>
</article>"""


def toolbar(keys):
    chips = ['<button type="button" class="chip is-on" data-filter="all">전체</button>']
    for key in CAT_ORDER:
        if key in keys:
            chips.append(
                '<button type="button" class="chip" data-filter="%s">%s</button>'
                % (key, CATEGORIES[key]["name"])
            )
    return f"""<div class="filters">
  <div class="chips" role="group" aria-label="카테고리">{''.join(chips)}</div>
  <label class="search">
    <input id="q" type="search" inputmode="search" placeholder="검색" aria-label="글 검색">
  </label>
</div>
<p class="result-note" id="result-note" aria-live="polite"></p>"""


EMPTY = """<div class="empty" id="empty" hidden>
  <p class="empty-title">찾는 글이 없습니다</p>
  <p>다른 단어로 검색하거나 ‘전체’로 돌아가 보세요.</p>
</div>"""


def build_index(posts):
    today = datetime.now(KST).strftime("%Y-%m-%d")
    counts = {k: sum(1 for p in posts if p["category"] == k) for k in CAT_ORDER}
    intro = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">매일 아침, 돈 되는 정보만</p>
    <h1>놓치면 아까운 돈,<br>오늘 챙길 것부터</h1>
    <p class="lead">오늘 아침에 챙길 것만 골라 짧게 정리했습니다. 마감이 가까운 것부터 읽고 바로 움직이면 됩니다.</p>
    <p class="meta-line">{human_date(today)} 기준 · 글 {len(posts)}편</p>
    <p class="today-cta"><a href="/category/news.html">📰 돈되는 아침신문 보기</a><a href="/calculator.html">🧮 돈 계산기 바로 쓰기</a><a href="/calculator.html#fortune">🔮 2027 신년운세</a></p>
  </div>
</section>"""
    calc = f"""<section class="tools-hub" aria-label="도구·계산기 웹앱 바로가기">
  <div class="wrap">
    <div class="tools-hub-head">
      <p class="tools-hub-title">🧰 도구·계산기 <span>글과 따로, 숫자만 넣으면 바로 나와요</span></p>
      <p class="tools-hub-sub">매일 올라오는 글과 별개로 계속 업데이트하는 웹앱 3개입니다.</p>
    </div>
    <div class="tool-cards">
      <a class="tool-card tc-calc" href="/calculator.html">
        <span class="tool-badge">금융·운세</span>
        <strong>💰 돈 계산기</strong>
        <span class="tool-desc">취득세·양도세·공모주 증거금·배당·복리·절세 계좌·연말정산·자동차세</span>
        <span class="tool-links">2027 신년운세 · 토정비결 · 궁합 →</span>
      </a>
      <a class="tool-card tc-house" href="/housing.html">
        <span class="tool-badge">청약·부동산</span>
        <strong>🏠 청약·GTX·신도시</strong>
        <span class="tool-desc">청약 가점 계산기, 2026 실제 당첨 커트라인, 특별공급 기준</span>
        <span class="tool-links">GTX A~F 현황 · 3기 신도시 6개 지구 →</span>
      </a>
      <a class="tool-card tc-ev" href="/ev-subsidy.html">
        <span class="tool-badge">전기차</span>
        <strong>⚡ 전기차 보조금·일정</strong>
        <span class="tool-desc">거주지·차종별 2026 보조금 계산, 160개 지자체 지방비와 남은 물량</span>
        <span class="tool-links">2027 확정 내용 · 지자체 공고 일정 →</span>
      </a>
    </div>
    <p class="tools-hub-quick">바로 가기: <a href="/calculator.html#acquisition">취득세</a> · <a href="/calculator.html#capital">양도세</a> · <a href="/calculator.html#ipo">공모주 증거금</a> · <a href="/calculator.html#dividend">배당 세후</a> · <a href="/calculator.html#compound">복리</a> · <a href="/calculator.html#taxfree">절세 계좌</a> · <a href="/calculator.html#yearend">연말정산</a> · <a href="/calculator.html#cartax">자동차세 연납</a> · <a href="/calculator.html#fortune">2027 신년운세</a> · <a href="/housing.html">청약 가점</a> · <a href="/ev-subsidy.html">전기차 보조금 계산기</a></p>
  </div>
</section>"""

    listing = f"""<section class="listing">
  <div class="wrap">
    {toolbar({k: v for k, v in counts.items() if v})}
    <div class="list" id="grid">
{chr(10).join(item(p) for p in posts)}
    </div>
    {EMPTY}
    {promo_banner()}
  </div>
</section>"""
    return shell(
        f"{SITE_NAME} · 증시·지원금·공모주·할인 정보",
        SITE_DESC,
        intro + calc + listing,
        SITE_URL + "/",
    )


def build_category(posts, key):
    cat = CATEGORIES[key]
    items = [p for p in posts if p["category"] == key]
    calc_lead = ""
    if key in CATEGORY_CALC_LINKS:
        emoji, links = CATEGORY_CALC_LINKS[key]
        calc_lead = '\n    <p class="lead">%s %s</p>' % (
            emoji,
            " · ".join('<a href="%s">%s</a>' % (href, html.escape(label)) for href, label in links),
        )
    intro = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow"><a href="/index.html">전체 글</a></p>
    <h1>{cat['name']}</h1>
    <p class="lead">{cat['desc']}</p>
    <p class="meta-line">글 {len(items)}편</p>{calc_lead}
  </div>
</section>"""
    listing = f"""<section class="listing">
  <div class="wrap">
    {toolbar({key: len(items)})}
    <div class="list" id="grid">
{chr(10).join(item(p) for p in items)}
    </div>
    {EMPTY}
    {promo_banner()}
  </div>
</section>"""
    return shell(
        f"{cat['name']} · {SITE_NAME}",
        f"{cat['name']} 정보 {len(items)}편. {cat['desc']}",
        intro + listing,
        f"{SITE_URL}/category/{key}.html",
        active=f"category/{key}.html",
    )


# --------------------------------------------------------------------------- #
# 글
# --------------------------------------------------------------------------- #
def related_posts(post, posts, limit=3):
    others = [p for p in posts if p["slug"] != post["slug"]]
    same = [p for p in others if p["category"] == post["category"]]
    rest = [p for p in others if p["category"] != post["category"]]
    return (same + rest)[:limit]


DEAL_DISCLOSURE = (
    "이 글은 알리익스프레스 어필리에이트 활동의 일환으로, "
    "구매 시 일정액의 수수료를 제공받을 수 있습니다."
)


def checked_label(post):
    """확인 시점 표기: '2026년 12월 25일 18:15 KST' 형태."""
    ca = post.get("checked_at")
    if ca:
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})(?:\s+(\d{2}:\d{2}))?\s*(KST)?", ca)
        if m:
            y, mo, d, hm, kst = m.groups()
            out = "%d년 %d월 %d일" % (int(y), int(mo), int(d))
            if hm:
                out += " " + hm
            if kst:
                out += " KST"
            return out
    d = datetime.strptime(post.get("checked") or post["date"], "%Y-%m-%d")
    return "%d년 %d월 %d일" % (d.year, d.month, d.day)


def deal_tags_html(deal):
    tags = [t if str(t).startswith("#") else "#" + str(t) for t in deal.get("hashtags", [])][:4]
    if not tags:
        return ""
    return '<ul class="deal-tags" aria-label="관련 해시태그">%s</ul>' % "".join(
        "<li>%s</li>" % html.escape(t) for t in tags
    )


def deal_shop_card(item, main=True):
    """초압축 쇼핑 카드 한 장: 실제 상품 사진 → 1줄 가격 비교 훅 → 실사용 포인트 2~3줄 → 큰 구매 버튼."""
    badge = (
        '<span class="deal-off-badge">%s</span>' % html.escape(item["discount"])
        if item.get("discount") else ""
    )
    name = (
        '<p class="deal-shop-name">%s</p>' % html.escape(item["product"])
        if item.get("product") else ""
    )
    hook = (
        '<p class="deal-price-hook">%s</p>' % inline(item["price_hook"])
        if item.get("price_hook") else ""
    )
    pricenote = (
        '<p class="deal-pricenote">%s</p>' % html.escape(item["pricenote"])
        if item.get("pricenote") else ""
    )
    points = "".join("<li>%s</li>" % inline(p) for p in item.get("points", [])[:3])
    points_html = '<ul class="deal-points">%s</ul>' % points if points else ""
    foot = (
        '<p class="deal-cta-foot">%s</p>' % html.escape(item["cta_note"])
        if item.get("cta_note") else ""
    )
    if main:
        load_attr = 'fetchpriority="high" decoding="async"'
        cls = "deal-shop"
    else:
        load_attr = 'loading="lazy" decoding="async"'
        cls = "deal-shop deal-shop-sub"
    return f"""<div class="{cls}">
  <div class="deal-shop-media">
    <img src="{html.escape(item['image'], quote=True)}" alt="{html.escape(item.get('image_alt', ''), quote=True)}" width="{int(item.get('w', 800))}" height="{int(item.get('h', 800))}" {load_attr}>
    {badge}
  </div>
  <div class="deal-shop-body">
    {name}
    {hook}
    {pricenote}
    {points_html}
    <a class="deal-cta-btn" href="{html.escape(item['cta_url'], quote=True)}" target="_blank" rel="noopener noreferrer nofollow sponsored">{html.escape(item.get('cta_label', '알리익스프레스에서 보기'))} →</a>
    {foot}
  </div>
</div>"""


def deal_video_html(post, deal):
    """승인된 짧은 미리보기 영상이 있으면 공정위 고지 바로 아래에 세로형 플레이어로 배치합니다."""
    v = deal.get("video")
    if not v:
        return ""
    cap = v.get("caption") or "짧은 영상으로 먼저 보기"
    label = html.escape((deal.get("product") or post["title"]) + " 미리보기 영상", quote=True)
    return f"""<figure class="deal-video">
  <video src="{html.escape(v['src'], quote=True)}" poster="{html.escape(v.get('poster', ''), quote=True)}" width="{int(v.get('w', 1080))}" height="{int(v.get('h', 1920))}" autoplay muted loop playsinline controls preload="metadata" aria-label="{label}"></video>
  <figcaption>{html.escape(cap)}</figcaption>
</figure>"""


def render_deal_hero(post, deal):
    """알리 글 첫 화면(초압축 쇼핑 카드): 공정위 수수료 안내 1줄 → (영상) → 실제 상품 사진 → 1줄 가격 비교 훅 → 실사용 포인트 2~3줄 → 큰 구매 버튼 → 해시태그."""
    cards = [deal_shop_card(deal, main=True)]
    for item in deal.get("more", []):
        cards.append(deal_shop_card(item, main=False))
    disclosure = (
        '<p class="deal-disclosure-top">%s <span>가격은 %s 확인 기준</span></p>'
        % (html.escape(DEAL_DISCLOSURE), html.escape(checked_label(post)))
    )
    video = deal_video_html(post, deal)
    parts = [disclosure]
    if video:
        parts.append(video)
    parts.append("\n".join(cards))
    parts.append(deal_tags_html(deal))
    return "\n".join(p for p in parts if p)


def build_post(post, posts):
    cat = CATEGORIES[post["category"]]
    deal = post.get("deal") if is_deal_post(post) else None
    body_blocks = post["blocks"]
    hero = ""
    if deal:
        body_blocks = [
            b for b in post["blocks"]
            if not (b.get("type") == "note" and "제휴" in b.get("label", ""))
        ]
        hero = render_deal_hero(post, deal)
    body = render_blocks(body_blocks)

    sources = ""
    if post.get("sources"):
        rows = "".join(
            '<li><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></li>'
            % (html.escape(url, quote=True), html.escape(label))
            for label, url in post["sources"]
        )
        checked_note = (
            f"확인 기준 {post['checked_at']}."
            if post.get("checked_at")
            else f"확인일 {human_date(post.get('checked', post['date']))}."
        )
        sources = f"""<section class="sources">
  <h2>자료 출처</h2>
  <ul>{rows}</ul>
  <p class="sources-note">{checked_note} 수치는 위 공식 페이지에서 확인한 값이며, 이후 변경될 수 있습니다.</p>
</section>"""

    def rel_summary(p):
        if is_deal_post(p) and p.get("deal", {}).get("price_hook"):
            return "%s · %s" % (p["deal"].get("product", ""), plain(p["deal"]["price_hook"]))
        return p["summary"]

    rel_items = "".join(
        f"""<div class="related-item">
  <a href="/posts/{p['slug']}.html">
    <div class="r-meta">{CATEGORIES[p['category']]['name']}</div>
    <div class="r-title">{html.escape(p['title'])}</div>
    <p class="r-sum">{html.escape(rel_summary(p))}</p>
  </a>
</div>"""
        for p in related_posts(post, posts)
    )

    updated = ""
    if post.get("updated") and post["updated"] != post["date"]:
        updated = f'<span>수정 {kdate(post["updated"])}</span>'

    jsonld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "NewsArticle",
            "headline": post["title"],
            "description": post["summary"],
            "datePublished": post["date"] + "T08:00:00+09:00",
            "dateModified": (post.get("updated") or post["date"]) + "T08:00:00+09:00",
            "inLanguage": "ko-KR",
            "articleSection": cat["name"],
            "mainEntityOfPage": {"@type": "WebPage", "@id": f"{SITE_URL}/posts/{post['slug']}.html"},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
        },
        ensure_ascii=False,
    )

    video_ld = ""
    if deal and deal.get("video"):
        v = deal["video"]
        vo = json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "VideoObject",
                "name": deal.get("product") or post["title"],
                "description": plain(deal.get("price_hook", "")) or post["summary"][:120],
                "thumbnailUrl": SITE_URL + v.get("poster", ""),
                "uploadDate": post["date"] + "T18:00:00+09:00",
                "contentUrl": SITE_URL + v["src"],
                "duration": "PT%dS" % int(v.get("duration", 13)),
                "width": int(v.get("w", 1080)),
                "height": int(v.get("h", 1920)),
            },
            ensure_ascii=False,
        )
        video_ld = '<script type="application/ld+json">%s</script>\n' % vo

    calc_links = POST_CALC_LINKS.get(post["slug"], [])
    calc_box = ""
    if calc_links:
        calc_box = f"""<section class="calc-cta" aria-label="관련 계산기">
      <p class="calc-cta-title">🧮 관련 계산기·도구로 바로 가기</p>
      <p class="calc-cta-links">{' · '.join('<a href="%s">%s</a>' % (href, html.escape(label)) for href, label in calc_links)}</p>
    </section>
    """
    hidden = bool(post.get("hidden"))
    robots = '<meta name="robots" content="noindex">\n' if hidden else ""

    inner = f"""<article class="post">
  <div class="wrap post-wrap">
    <header class="post-head{' post-head-deal' if deal else ''}">
      <p class="post-kicker">{cat['name']}{' · 알리익스프레스' if deal else ''}</p>
      <h1>{html.escape(post['title'])}</h1>
      {hero if deal else '<p class="post-summary">%s</p>' % html.escape(post['summary'])}
      <div class="post-meta">
        <time datetime="{post['date']}">{human_date(post['date'])}</time>
        {updated}
        <span>읽는 시간 {post['reading']}분</span>
      </div>
    </header>
    <div class="post-body">
{body}
    </div>
    {sources}
    <p class="post-disclaimer">이 글은 공개된 공식 자료를 정리한 정보입니다. 최종 판단과 신청은 본인 책임으로 진행해 주세요.</p>
    {calc_box}<section class="related" aria-label="이어서 읽기">
      <p class="related-title">이어서 읽기</p>
      <p class="related-desc">지금 챙길 수 있는 것들만 골랐습니다.</p>
      <div class="related-list">{rel_items}</div>
    </section>
    {promo_banner()}
    <p class="back-home"><a href="/index.html">← 전체 글 보기</a></p>
  </div>
</article>"""

    return shell(
        post["title"],
        post.get("seo_description", post["summary"]),
        inner,
        f"{SITE_URL}/posts/{post['slug']}.html",
        active=f"category/{post['category']}.html",
        extra_head=robots + '<script type="application/ld+json">%s</script>\n' % jsonld + video_ld,
        body_class="page-post",
    )


def build_about(posts):
    inner = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">소개</p>
    <h1>돈 되는 정보는<br>짧고 정확하게</h1>
    <p class="lead">{SITE_NAME}는 돈되는 아침신문, 지원금·환급, 공모주 청약 일정, 돈 계산기와 운세를 매일 정리하는 생활 금융 정보 사이트입니다.</p>
  </div>
</section>
<section class="wrap prose">
  <h2>무엇을 다루나요</h2>
  <p><strong>공모주</strong>는 그달의 청약 일정과 희망·확정 공모가, 주간사를 표로 정리합니다. <strong>지원금·환급</strong>은 신청하지 않으면 사라지는 제도와 조회 방법을 찾아 안내합니다. <strong>할인·이벤트</strong>는 마감일이 있는 무료 응모와 카드 혜택 중 실제로 참여할 만한 것만 골라 담습니다. <strong>돈되는 아침신문</strong>은 날씨, 간밤 미국증시, 한국증시, 정치 핵심과 청약 일정을 짧게 전합니다.</p>

  <h2>어떻게 쓰나요</h2>
  <p>모든 글은 주최 기관의 공식 페이지에서 기간·금액·참여 방법을 직접 확인한 뒤 작성합니다. 확인한 날짜와 출처 링크를 글마다 함께 남기며, 숫자는 확인된 값만 씁니다. 확인되지 않은 내용은 쓰지 않습니다.</p>
  <p>제도와 이벤트는 예고 없이 바뀌거나 조기 마감될 수 있습니다. 글에 적힌 날짜는 확인 시점의 기준이므로, 실제 응모·신청 전에는 공식 안내를 한 번 더 확인해 주세요.</p>

  <h2>운영 정보</h2>
  <dl class="dl">
    <div class="dl-row"><dt>사이트명</dt><dd>{SITE_NAME} ({SITE_EN})</dd></div>
    <div class="dl-row"><dt>성격</dt><dd>개인이 운영하는 정보 정리 사이트</dd></div>
    <div class="dl-row"><dt>발행 주기</dt><dd>평일 하루 1편 내외, 일정표는 매달 갱신</dd></div>
    <div class="dl-row"><dt>현재 글</dt><dd>{len(posts)}편</dd></div>
    <div class="dl-row"><dt>운영</dt><dd>{OPERATOR}</dd></div>
    <div class="dl-row"><dt>문의·정정</dt><dd><a href="/contact.html">문의 페이지</a>의 메일로 받습니다. 글 내용에 대한 정정은 근거 자료와 함께 보내주시면 확인 후 반영합니다.</dd></div>
    <div class="dl-row"><dt>개인정보</dt><dd>방문 기록·쿠키 처리에 관한 내용은 <a href="/privacy.html">개인정보처리방침</a>에 정리해 두었습니다.</dd></div>
  </dl>

  <h2>광고와 링크</h2>
  <p>본 사이트는 정보 제공을 목적으로 하며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다. 수수료 여부가 글의 내용이나 평가에 영향을 주지 않습니다.</p>

  <h2>투자 정보 안내</h2>
  <p>공모주 청약, 환급금 신청 등 금융 관련 내용은 일반적인 정보 제공일 뿐 투자 권유나 금융 자문이 아닙니다. 공모주는 상장 후 주가가 공모가 아래로 떨어질 수 있으며, 원금 손실이 발생할 수 있습니다. 모든 결정과 그 결과는 본인에게 있습니다.</p>
  <p class="prose-note">개인정보(이름, 연락처, 주민등록번호 등)는 사이트 어디에도 게시하지 않습니다. 글에 표시된 전화번호는 기관 대표 상담번호입니다.</p>
</section>"""
    return shell(
        "소개·운영 정보",
        f"{SITE_NAME} 소개와 운영 정보, 광고·투자 정보 관련 안내입니다.",
        inner,
        SITE_URL + "/about.html",
        active="about.html",
    )


def build_privacy():
    if GA_MEASUREMENT_ID:
        ga_para = (
            "방문 통계를 위해 <strong>Google Analytics 4(GA4)</strong>를 사용하고 있습니다. "
            "GA4는 쿠키(<code>_ga</code>, <code>_ga_*</code>)를 이용해 방문 수, 유입 경로, 어떤 글을 "
            "읽었는지, 접속 기기 정도를 모아 통계로 보여 줍니다. 이 통계는 방문자를 개인별로 "
            "식별하는 데 쓰지 않습니다. 수집을 원하지 않으시면 브라우저에서 쿠키를 차단하거나 아래 "
            "‘쿠키를 거부하는 방법’의 Google Analytics 차단 기능을 설치하시면 됩니다."
        )
    else:
        ga_para = (
            "방문 통계를 위해 <strong>Google Analytics 4(GA4)</strong>를 사용할 수 있습니다. "
            "이 경우 GA4는 쿠키(<code>_ga</code>, <code>_ga_*</code>)를 이용해 방문 수, 유입 경로, "
            "어떤 글을 읽었는지, 접속 기기 정도를 모아 통계로 보여 주며, 방문자를 개인별로 "
            "식별하는 데 쓰지 않습니다. 수집을 원하지 않으시면 브라우저에서 쿠키를 차단하거나 아래 "
            "‘쿠키를 거부하는 방법’의 Google Analytics 차단 기능을 설치하시면 됩니다."
        )

    inner = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">정책</p>
    <h1>개인정보처리방침</h1>
    <p class="lead">{SITE_NAME}({SITE_EN})는 개인정보를 최소한으로 다루고, 어떤 정보가 어떤 목적으로 쓰이는지 이 페이지에 모두 적습니다.</p>
    <p class="meta-line">시행일 {human_date(POLICY_DATE)} · 운영 {OPERATOR}</p>
  </div>
</section>
<section class="wrap prose">
  <h2>1. 기본 방침</h2>
  <p>{SITE_NAME}는 회원가입이나 로그인 없이 누구나 읽을 수 있는 정보 정리 사이트입니다. 이름·전화번호·주민등록번호·계좌번호처럼 개인을 식별하는 정보를 입력받는 양식(회원가입, 게시판, 설문 등)을 운영하지 않으며, 직접 받는 개인정보는 문의 메일뿐입니다.</p>
  <p>사이트의 광고와 방문 통계에는 아래 3항에 적은 대로 제3자 서비스가 쿠키를 사용합니다. 쿠키는 방문자의 기기에 저장되는 작은 기록 파일로, 그 자체로는 이름이나 연락처를 담지 않습니다.</p>

  <h2>2. 문의 메일로 받는 정보</h2>
  <p>문의나 정정 요청을 메일로 보내주시면 아래 정보를 받습니다. 보내주신 정보는 문의에 답하고 내용을 확인하는 목적으로만 쓰며, 답변이 끝난 뒤 1년이 지나면 삭제합니다. 다만 법령에 따라 보존해야 하거나 분쟁 대응이 진행 중인 경우에는 해당 기간 동안 보관합니다.</p>
  <ul>
    <li>보내주신 메일 주소</li>
    <li>메일에 적어 주신 이름(기재한 경우)</li>
    <li>문의 내용과 첨부하신 자료</li>
  </ul>
  <p>위 항목은 문의에 답하려면 필요한 범위에서만 확인하며, 다른 목적으로 이용하거나 제3자에게 판매·제공하지 않습니다.</p>

  <h2>3. 쿠키를 사용하는 제3자 서비스</h2>
  <h3>3-1. Google AdSense 광고</h3>
  <p>이 사이트에는 Google AdSense를 통한 제3자 광고가 게재될 수 있습니다. Google을 비롯한 제3자 광고 사업자는 쿠키를 사용해 방문자의 이전 방문 기록을 바탕으로 맞춤형 광고를 게재할 수 있습니다. 맞춤형 광고를 원하지 않으시면 <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Google 광고 설정</a>에서 맞춤 광고를 끄실 수 있습니다. Google이 광고에 쿠키를 사용하는 방식은 <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google 광고 기술 안내</a>에서 확인하실 수 있습니다.</p>
  <h3>3-2. Google Analytics(GA4) 방문 통계</h3>
  <p>{ga_para}</p>
  <h3>3-3. 알리익스프레스 제휴 링크</h3>
  <p>사이트의 일부 글에는 알리익스프레스 어필리에이트(제휴) 링크가 포함되어 있고, 글 안에도 그 사실을 표시합니다. 이 링크를 눌러 상품을 구매하시면 저희가 일정액의 수수료를 제공받을 수 있으며, 구매 가격은 링크를 거치지 않고 구매하실 때와 같습니다.</p>
  <p>제휴 링크를 누르면 알리익스프레스와 제휴 추적 사업자가 어떤 사이트를 보고 왔는지 확인하기 위한 쿠키를 저장할 수 있습니다. 이 쿠키에 대한 자세한 내용과 거부 방법은 알리익스프레스의 개인정보·쿠키 정책을 따릅니다.</p>

  <h2>4. 쿠키를 거부하는 방법</h2>
  <p>브라우저 설정에서 쿠키 허용 방식을 바꾸거나 저장된 쿠키를 삭제하실 수 있습니다. 맞춤형 광고와 방문 통계는 아래 방법으로만 따로 거부하실 수도 있습니다.</p>
  <ul>
    <li>맞춤형 광고 해제: <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Google 광고 설정</a> 또는 <a href="https://www.aboutads.info/choices" target="_blank" rel="noopener noreferrer">aboutads.info</a></li>
    <li>Google Analytics 수집 차단: <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener noreferrer">Google Analytics 차단 브라우저 부가기능</a></li>
    <li>브라우저별 쿠키 설정: Chrome·Edge·Safari·Firefox의 ‘설정 &gt; 개인정보 및 보안’ 메뉴</li>
  </ul>
  <p>쿠키를 차단하셔도 글을 읽는 데는 아무 문제가 없습니다.</p>

  <h2>5. 개인정보를 사이트에 게시하지 않습니다</h2>
  <p>글, 표, 이미지, 예시 어디에도 특정 개인의 실명·개인 전화번호·개인 계정 아이디를 싣지 않습니다. 글에 나오는 전화번호·주소는 기관이나 업체가 공개한 대표 창구입니다.</p>

  <h2>6. 제3자 제공과 처리 위탁</h2>
  <p>운영자는 방문자의 개인정보를 판매하거나 대여하지 않습니다. 법령에 따라 요구되는 경우를 빼고는 동의 없이 제3자에게 제공하지 않습니다.</p>
  <p>사이트는 GitHub Pages로 운영되며, 접속할 때 GitHub가 접속 기록(IP 주소, 브라우저 정보 등)을 자체 정책에 따라 처리합니다. 해당 내용은 <a href="https://docs.github.com/ko/site-policy/privacy-policies" target="_blank" rel="noopener noreferrer">GitHub 개인정보 보호 정책</a>에서 확인하실 수 있습니다.</p>

  <h2>7. 이용자의 권리</h2>
  <p>문의 메일로 보내주신 정보의 열람·정정·삭제나 처리 정지를 요청하실 수 있습니다. 본인 확인이 되면 지체 없이 처리하고 결과를 알려 드립니다. 광고·통계 쿠키는 4항의 방법으로 직접 거부하실 수 있습니다.</p>

  <h2>8. 아동의 개인정보</h2>
  <p>이 사이트는 만 14세 미만 아동을 대상으로 하지 않으며, 아동의 개인정보를 알면서 수집하지 않습니다. 아동의 정보가 게시되거나 전달된 것을 발견하시면 문의처로 알려 주시면 바로 삭제합니다.</p>

  <h2>9. 문의처</h2>
  <dl class="dl">
    <div class="dl-row"><dt>운영</dt><dd>{OPERATOR}</dd></div>
    <div class="dl-row"><dt>이메일</dt><dd><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></dd></div>
    <div class="dl-row"><dt>대상</dt><dd>개인정보 열람·정정·삭제 요청, 광고·쿠키 관련 문의, 기사 정정 요청</dd></div>
  </dl>

  <h2>10. 방침의 변경</h2>
  <p>이 방침이 바뀌면 이 페이지에 바뀐 내용과 시행일을 함께 게시합니다. 이용자에게 중요한 변경은 최소 7일 전에 미리 알립니다.</p>
  <p class="prose-note">공고일 {human_date(POLICY_DATE)} · 시행일 {human_date(POLICY_DATE)}</p>
</section>"""
    return shell(
        "개인정보처리방침",
        f"{SITE_NAME}의 개인정보처리방침입니다. 광고·방문 통계 쿠키, 제휴 링크, 개인정보 수집 범위와 문의처를 안내합니다.",
        inner,
        SITE_URL + "/privacy.html",
        active="privacy.html",
    )


def build_contact():
    inner = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">문의</p>
    <h1>문의 안내</h1>
    <p class="lead">기사 정정, 오류 제보, 제휴·광고 문의를 아래 메일로 받습니다. 보내주신 내용은 확인 후 답변드립니다.</p>
    <p class="meta-line">운영 {OPERATOR}</p>
  </div>
</section>
<section class="wrap prose">
  <h2>문의 창구</h2>
  <p>이메일 <a href="mailto:{CONTACT_EMAIL}"><strong>{CONTACT_EMAIL}</strong></a></p>
  <p>사이트 운영에 관한 모든 문의는 위 메일 한 곳에서 받습니다. 사이트에는 댓글 기능을 운영하지 않으므로 메일로 보내주시면 됩니다.</p>

  <h2>이런 문의를 받습니다</h2>
  <dl class="dl">
    <div class="dl-row"><dt>정정 요청</dt><dd>글에 적힌 일정·금액·조건이 공식 안내와 다른 경우. 근거가 되는 공식 페이지 주소를 함께 보내주시면 빠르게 확인합니다.</dd></div>
    <div class="dl-row"><dt>오류 제보</dt><dd>깨진 링크, 잘못된 표, 열리지 않는 페이지, 이미 지난 이벤트 등.</dd></div>
    <div class="dl-row"><dt>제휴·광고</dt><dd>광고·제휴 제안, 콘텐츠 협업, 자료 제공 문의.</dd></div>
    <div class="dl-row"><dt>개인정보</dt><dd>개인정보 열람·정정·삭제 요청, 광고·쿠키 관련 문의. 자세한 내용은 <a href="/privacy.html">개인정보처리방침</a>을 참고해 주세요.</dd></div>
    <div class="dl-row"><dt>저작권</dt><dd>사진·자료의 권리 침해나 인용 범위에 관한 안내.</dd></div>
  </dl>

  <h2>메일에 함께 적어 주시면 좋은 것</h2>
  <ul>
    <li>문제가 된 글의 주소(URL)와 글 제목</li>
    <li>어떤 부분이 어떻게 다른지, 또는 어떤 오류인지</li>
    <li>확인할 수 있는 공식 페이지나 자료 링크</li>
  </ul>
  <p>위 내용이 있으면 확인이 빨라집니다. 정정이 필요한 경우에는 확인 후 글을 고치고, 수정한 날짜를 글에 함께 남깁니다.</p>

  <h2>답변 안내</h2>
  <p>보통 영업일 기준 2~3일 안에 답변드리며, 문의가 많은 시기에는 더 걸릴 수 있습니다. 광고·제휴 제안은 내용을 검토한 뒤 회신드리며, 사이트의 방침과 맞지 않는 제안은 답변을 드리지 못할 수 있습니다.</p>

  <h2>보내지 않으셔도 되는 정보</h2>
  <p>문의에 주민등록번호, 계좌번호, 카드번호 같은 민감한 정보는 적지 마세요. 문의 확인에 필요하지 않습니다. 이미 보내셨다면 같은 메일로 알려 주시면 바로 삭제합니다.</p>

  <h2>운영 정보</h2>
  <dl class="dl">
    <div class="dl-row"><dt>사이트명</dt><dd>{SITE_NAME} ({SITE_EN})</dd></div>
    <div class="dl-row"><dt>주소</dt><dd><a href="/index.html">{SITE_URL.replace('https://', '')}</a></dd></div>
    <div class="dl-row"><dt>성격</dt><dd>생활 금융·지원금·이벤트 정보를 정리해 매일 발행하는 정보 사이트</dd></div>
    <div class="dl-row"><dt>운영</dt><dd>{OPERATOR}</dd></div>
    <div class="dl-row"><dt>문의</dt><dd><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></dd></div>
    <div class="dl-row"><dt>정책</dt><dd><a href="/about.html">소개·운영 정보</a> · <a href="/privacy.html">개인정보처리방침</a></dd></div>
  </dl>
</section>"""
    return shell(
        "문의",
        f"{SITE_NAME} 문의 안내. 기사 정정 요청, 오류 제보, 제휴·광고 문의 창구를 안내합니다.",
        inner,
        SITE_URL + "/contact.html",
        active="contact.html",
    )


def build_404():
    inner = """<section class="intro">
  <div class="wrap">
    <p class="eyebrow">404</p>
    <h1>페이지를 찾을 수 없습니다</h1>
    <p class="lead">주소가 바뀌었거나 삭제된 글일 수 있습니다.</p>
    <p><a class="btn" href="/index.html">전체 글 보기</a></p>
  </div>
</section>"""
    return shell(
        "페이지를 찾을 수 없습니다",
        "요청한 페이지를 찾을 수 없습니다.",
        inner,
        SITE_URL + "/404.html",
    ).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')


def build_housing():
    """부동산·청약·GTX·3기 신도시 허브 페이지(housing.html)."""
    return shell(
        "청약 가점 계산기 · GTX A~F 현황 · 3기 신도시 비교",
        "무주택기간·부양가족·청약통장 가입기간으로 84점 만점 청약 가점을 바로 계산하고, 2026년 실제 당첨 커트라인과 비교합니다. GTX A~F 노선 현황과 3기 신도시 6개 지구 정보도 한 화면에 정리했습니다.",
        housing_page.inner(),
        SITE_URL + "/housing.html",
        active=HOUSING_PATH,
        extra_head=housing_page.head(),
    )


def build_ev_subsidy():
    """전기차 보조금·일정 허브 페이지(ev-subsidy.html)."""
    return shell(
        "2026 전기차 보조금 계산기·지자체별 잔여 물량·2027 일정",
        "거주지 시·군·구와 차종을 고르면 2026년 전기차 보조금(국비·지방비·전환지원금)이 바로 계산됩니다. 160개 지자체 지방비와 공고·출고·잔여 물량, 2026년 공고 흐름과 2027년 확정 내용·지자체 안내 일정을 공식 자료 기준으로 정리했습니다.",
        ev_subsidy_page.inner(),
        SITE_URL + "/ev-subsidy.html",
        active=EV_PATH,
        extra_head=ev_subsidy_page.head(),
    )


def build_sitemap(posts):
    today = datetime.now(KST).strftime("%Y-%m-%d")
    urls = [
        (SITE_URL + "/", today, "1.0"),
        (SITE_URL + "/calculator.html", today, "0.9"),
        (SITE_URL + "/housing.html", today, "0.9"),
        (SITE_URL + "/ev-subsidy.html", today, "0.9"),
        (SITE_URL + "/about.html", today, "0.3"),
        (SITE_URL + "/contact.html", today, "0.3"),
        (SITE_URL + "/privacy.html", today, "0.3"),
        (SITE_URL + "/category/news.html", today, "0.6"),
    ]
    for key in CAT_ORDER:
        urls.append((f"{SITE_URL}/category/{key}.html", today, "0.6"))
    for p in posts:
        urls.append((f"{SITE_URL}/posts/{p['slug']}.html", p.get("updated") or p["date"], "0.8"))
    body = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>%s</priority>\n  </url>"
        % u
        for u in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body
        + "\n</urlset>\n"
    )


def build_rss(posts):
    now = datetime.now(KST).strftime("%a, %d %b %Y %H:%M:%S +0900")
    items = []
    for p in posts[:20]:
        items.append(
            """    <item>
      <title>%s</title>
      <link>%s/posts/%s.html</link>
      <guid isPermaLink="true">%s/posts/%s.html</guid>
      <pubDate>%s</pubDate>
      <category>%s</category>
      <description>%s</description>
    </item>"""
            % (
                html.escape(p["title"]),
                SITE_URL,
                p["slug"],
                SITE_URL,
                p["slug"],
                datetime.strptime(p["date"], "%Y-%m-%d")
                .replace(hour=8, tzinfo=KST)
                .strftime("%a, %d %b %Y 08:00:00 +0900"),
                html.escape(CATEGORIES[p["category"]]["name"]),
                html.escape(p["summary"]),
            )
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>\n'
        f"  <title>{SITE_NAME}</title>\n"
        f"  <link>{SITE_URL}/</link>\n"
        f"  <description>{html.escape(SITE_DESC)}</description>\n"
        "  <language>ko</language>\n"
        f"  <lastBuildDate>{now}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n</channel></rss>\n"
    )


def load_posts():
    posts = []
    for path in sorted(POSTS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["reading"] = max(2, round(len(blocks_text(data["blocks"], prose_only=True)) / 550))
        posts.append(data)
    # 정렬은 발행일·슬러그 기준. 수정일(updated)은 표시와 sitemap lastmod 에만 쓰고 순서는 바꾸지 않는다.
    posts.sort(key=lambda d: (d["date"], d["slug"]), reverse=True)
    return posts


def is_listed(post):
    """MoneyNote 일반 목록·피드·사이트맵에 노출할 글인지 판단합니다."""
    return post["category"] in CAT_ORDER and not post.get("hidden")


def main():
    all_posts = load_posts()
    if not all_posts:
        raise SystemExit("posts/ 폴더에 글이 없습니다.")
    posts = [p for p in all_posts if is_listed(p)]

    (ROOT / "index.html").write_text(build_index(posts), encoding="utf-8")

    cat_dir = ROOT / "category"
    cat_dir.mkdir(exist_ok=True)
    for key in CAT_ORDER:
        (cat_dir / f"{key}.html").write_text(build_category(posts, key), encoding="utf-8")

    post_dir = ROOT / "posts"
    for old in post_dir.glob("*.html"):
        old.unlink()
    for p in all_posts:
        (post_dir / f"{p['slug']}.html").write_text(build_post(p, posts), encoding="utf-8")

    (ROOT / "about.html").write_text(build_about(posts), encoding="utf-8")
    (ROOT / "privacy.html").write_text(build_privacy(), encoding="utf-8")
    (ROOT / "contact.html").write_text(build_contact(), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404(), encoding="utf-8")
    (ROOT / HOUSING_PATH).write_text(build_housing(), encoding="utf-8")
    (ROOT / EV_PATH).write_text(build_ev_subsidy(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(build_sitemap(posts), encoding="utf-8")
    (ROOT / "rss.xml").write_text(build_rss(posts), encoding="utf-8")
    if ADS_TXT_LINES:
        (ROOT / "ads.txt").write_text("\n".join(ADS_TXT_LINES) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE_URL, encoding="utf-8"
    )

    print("빌드 완료: 글 %d편 (목록 노출 %d편, 숨김 %d편)" % (len(all_posts), len(posts), len(all_posts) - len(posts)))


if __name__ == "__main__":
    main()
