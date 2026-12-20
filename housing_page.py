#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MoneyNote 부동산·청약·GTX·3기 신도시 허브 페이지(housing.html) 본문.

build.py의 shell() 안에 들어가는 inner HTML과 extra_head(스타일)만 만듭니다.
수치는 2026-12-20 공개 자료 기준이며, 각 섹션에 출처를 표기합니다.
"""


def head():
    return """<style>
#hx{--hx-ink:#17181c;--hx-ink2:#34383f;--hx-sub:#656a73;--hx-faint:#8d939b;--hx-line:#e6e8eb;--hx-soft:#f6f7f8;--hx-accent:#0b7a6b;--hx-yellow:#ffe45e}
#hx *{box-sizing:border-box}
#hx .hx-hero{padding:38px 0 20px}
#hx .hx-eyebrow{margin:0 0 10px;font-size:12.5px;color:var(--hx-accent);font-weight:700;letter-spacing:.01em}
#hx .hx-hero h1{margin:0 0 14px;font-size:clamp(25px,4.5vw,31px);line-height:1.4;letter-spacing:-.035em;font-weight:800;word-break:keep-all}
#hx .hx-lead{margin:0;font-size:15.5px;line-height:1.78;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-meta{margin:14px 0 0;font-size:12.5px;color:var(--hx-faint)}
#hx .hx-jump{background:linear-gradient(135deg,#0f2027,#203a43);padding:13px 0;margin-bottom:6px}
#hx .hx-jump .wrap{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;line-height:1.6}
#hx .hx-jump a{color:var(--hx-yellow);font-weight:700}
#hx .hx-sec{padding:8px 0 6px;scroll-margin-top:64px}
#hx .hx-sec h2{margin:26px 0 6px;font-size:21px;letter-spacing:-.03em;font-weight:800}
#hx .hx-sec .hx-sub{margin:0 0 10px;font-size:14px;color:var(--hx-sub);line-height:1.7;word-break:keep-all}
#hx .hx-card{background:#fff;border:1px solid var(--hx-line);border-radius:18px;padding:20px 18px;margin:14px 0;box-shadow:0 8px 24px rgba(15,32,39,.06);scroll-margin-top:64px}
#hx .hx-card h3{margin:0 0 4px;font-size:19px;letter-spacing:-.03em}
#hx .hx-tag{display:inline-block;background:#eaf6f3;color:var(--hx-accent);font-weight:800;border-radius:999px;padding:3px 10px;font-size:12px;margin-bottom:10px}
#hx .hx-form{display:grid;gap:12px}
#hx .hx-field label{display:block;font-size:13.5px;font-weight:700;color:var(--hx-ink2);margin-bottom:6px}
#hx select{width:100%;padding:12px 12px;border:2px solid #dfe4e8;border-radius:12px;font-family:inherit;font-size:16px;color:var(--hx-ink);background:#fff}
#hx select:focus{outline:none;border-color:#ffb800}
#hx .hx-result{margin-top:16px;background:linear-gradient(135deg,#0f2027,#203a43);color:#fff;border-radius:16px;padding:18px;text-align:center}
#hx .hx-score{font-size:46px;font-weight:900;color:var(--hx-yellow);line-height:1.1;letter-spacing:-.03em}
#hx .hx-score small{font-size:16px;font-weight:700;color:#cfe3ea;letter-spacing:0}
#hx .hx-break{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:10px;font-size:12.5px}
#hx .hx-break span{background:rgba(255,255,255,.13);border-radius:999px;padding:4px 10px}
#hx .hx-bar{display:flex;height:10px;border-radius:999px;overflow:hidden;background:rgba(255,255,255,.16);margin:12px 0 0}
#hx .hx-bar i{display:block;height:100%}
#hx .hx-bar .b1{background:var(--hx-yellow)}
#hx .hx-bar .b2{background:#6fd3c3}
#hx .hx-bar .b3{background:#7aa7ff}
#hx .hx-verdict{margin-top:14px;background:var(--hx-soft);border-radius:14px;padding:14px;font-size:14.5px;line-height:1.72;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-verdict b{color:var(--hx-ink)}
#hx .hx-bench{margin-top:12px;border-top:1px solid var(--hx-line)}
#hx .hx-brow{display:grid;grid-template-columns:1fr auto auto;gap:4px 10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--hx-line);font-size:13.5px}
#hx .hx-bname{line-height:1.5;color:var(--hx-ink)}
#hx .hx-bname small{display:block;color:var(--hx-faint);font-size:12px;line-height:1.5}
#hx .hx-bscore{font-weight:800;color:var(--hx-ink);white-space:nowrap}
#hx .hx-bstate{font-size:12px;font-weight:800;border-radius:999px;padding:3px 9px;white-space:nowrap}
#hx .hx-bstate.ok{background:#e6f5ef;color:#0b7a6b}
#hx .hx-bstate.no{background:#fff1e0;color:#b45309}
#hx .hx-special{margin-top:14px;border:1px solid #f0cf7a;background:#fffaf0;border-radius:14px;padding:14px;font-size:14px;line-height:1.72;color:#4a3a12;word-break:keep-all}
#hx .hx-special b{color:#7a4a00}
#hx .hx-special a{color:#0b6fa4;font-weight:700;text-decoration:underline}
#hx .hx-note{font-size:12.5px;color:var(--hx-faint);line-height:1.7;margin:10px 0 0;word-break:keep-all}
#hx .hx-grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
#hx .hx-mini{background:var(--hx-soft);border-radius:14px;padding:12px 14px}
#hx .hx-mini h4{margin:0 0 8px;font-size:14px;letter-spacing:-.02em}
#hx .hx-row{display:flex;justify-content:space-between;gap:8px;font-size:13px;line-height:1.9;border-bottom:1px dashed #e1e5e8;color:var(--hx-ink2)}
#hx .hx-row:last-child{border-bottom:0}
#hx .hx-row b{color:var(--hx-ink);white-space:nowrap}
#hx .hx-tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-top:10px}
#hx .hx-table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.55;min-width:430px}
#hx .hx-table th{background:var(--hx-soft);font-size:12.5px;text-align:left;padding:9px 8px;border-bottom:2px solid var(--hx-line);white-space:nowrap}
#hx .hx-table td{padding:9px 8px;border-bottom:1px solid var(--hx-line);vertical-align:top}
#hx .hx-table td b{white-space:nowrap}
#hx .hx-table small{color:var(--hx-faint)}
#hx .hx-callout{background:#eef5fb;border-left:4px solid #2f6fb5;border-radius:0 12px 12px 0;padding:12px 14px;font-size:14px;line-height:1.72;color:#23384d;margin-top:12px;word-break:keep-all}
#hx .hx-callout b{color:#17304a}
#hx .hx-sp{border:1px solid var(--hx-line);border-radius:14px;padding:14px;margin-top:10px;background:#fff}
#hx .hx-sp h4{margin:0 0 6px;font-size:16px;letter-spacing:-.02em}
#hx .hx-sp ul{margin:0;padding:0;list-style:none}
#hx .hx-sp li{position:relative;padding-left:14px;font-size:13.5px;line-height:1.72;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-sp li::before{content:"";position:absolute;left:2px;top:.72em;width:5px;height:5px;border-radius:50%;background:var(--hx-accent)}
#hx .hx-sp li b{color:var(--hx-ink)}
#hx .hx-chips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 4px}
#hx .hx-chips button{font-family:inherit;font-size:13.5px;font-weight:700;color:var(--hx-sub);background:#fff;border:1.5px solid var(--hx-line);border-radius:999px;padding:8px 14px;cursor:pointer}
#hx .hx-chips button.is-on{background:#17181c;border-color:#17181c;color:#fff}
#hx .hx-gtxs{display:grid;gap:12px;margin-top:12px}
#hx .hx-gtx{border:1px solid var(--hx-line);border-left:5px solid #999;border-radius:14px;padding:15px 15px 13px;background:#fff;box-shadow:0 6px 18px rgba(15,32,39,.05)}
#hx .hx-gtx[data-status="run"]{border-left-color:#0b7a6b}
#hx .hx-gtx[data-status="build"]{border-left-color:#1d4ed8}
#hx .hx-gtx[data-status="plan"]{border-left-color:#b45309}
#hx .hx-ghead{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:6px}
#hx .hx-ghead h3{margin:0;font-size:20px;letter-spacing:-.03em}
#hx .hx-badge{font-size:11.5px;font-weight:800;border-radius:999px;padding:3px 9px;white-space:nowrap}
#hx .hx-badge.run{background:#e6f5ef;color:#0b7a6b}
#hx .hx-badge.build{background:#e8efff;color:#1d4ed8}
#hx .hx-badge.plan{background:#fff1e0;color:#b45309}
#hx .hx-len{margin-left:auto;font-size:12px;color:var(--hx-faint);white-space:nowrap}
#hx .hx-route{margin:0 0 8px;font-size:13px;color:var(--hx-ink2);line-height:1.65;background:var(--hx-soft);border-radius:10px;padding:8px 10px;word-break:keep-all}
#hx .hx-route b{color:var(--hx-ink)}
#hx .hx-gtx ul{margin:0;padding:0;list-style:none}
#hx .hx-gtx li{position:relative;padding-left:14px;font-size:13.5px;line-height:1.72;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-gtx li::before{content:"";position:absolute;left:2px;top:.72em;width:5px;height:5px;border-radius:50%;background:#9aa3ad}
#hx .hx-gtx li b{color:var(--hx-ink)}
#hx .hx-src{margin:8px 0 0;font-size:12px;color:var(--hx-faint);line-height:1.6}
#hx .hx-src a{color:#0b6fa4;text-decoration:underline}
#hx .hx-nts{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin-top:12px}
#hx .hx-nt{border:1px solid var(--hx-line);border-radius:16px;padding:15px;background:#fff;box-shadow:0 6px 18px rgba(15,32,39,.05)}
#hx .hx-nt header{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin-bottom:8px}
#hx .hx-nt h3{margin:0;font-size:18px;letter-spacing:-.03em}
#hx .hx-nt dl{margin:0;display:grid;grid-template-columns:48px 1fr;gap:5px 8px;font-size:13px;line-height:1.62}
#hx .hx-nt dt{color:var(--hx-faint);font-weight:700}
#hx .hx-nt dd{margin:0;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-nt dd b{color:var(--hx-ink)}
#hx .hx-wide{margin-top:12px}
#hx .hx-links{display:grid;gap:8px;margin-top:8px}
#hx .hx-link{display:block;border:1px solid var(--hx-line);border-radius:12px;padding:11px 13px;font-size:14px;font-weight:700;color:var(--hx-ink);background:#fff}
#hx .hx-link span{display:block;font-size:12.5px;font-weight:500;color:var(--hx-sub);margin-top:2px}
#hx .hx-link:hover{border-color:var(--hx-accent)}
#hx details{border:1px solid var(--hx-line);border-radius:12px;padding:0 14px;margin-top:8px;background:#fff}
#hx details summary{cursor:pointer;font-weight:700;font-size:14.5px;padding:12px 0;list-style:none}
#hx details summary::-webkit-details-marker{display:none}
#hx details summary::before{content:"Q. ";color:var(--hx-accent);font-weight:800}
#hx details p{margin:0 0 12px;font-size:14px;line-height:1.75;color:var(--hx-ink2);word-break:keep-all}
#hx .hx-sources{margin:8px 0 0;padding-left:18px;font-size:12.5px;line-height:1.85;color:var(--hx-sub);word-break:keep-all}
#hx .hx-sources a{color:#0b6fa4;text-decoration:underline}
@media (max-width:600px){
 #hx .hx-tablewrap{overflow:visible}
 #hx .hx-table{min-width:0;font-size:14px}
 #hx .hx-table thead{display:none}
 #hx .hx-table tbody{display:block}
 #hx .hx-table tr{display:block;padding:12px 14px;margin:0 0 8px;background:var(--hx-soft);border-radius:12px}
 #hx .hx-table tr:last-child{margin-bottom:0}
 #hx .hx-table td{display:flex;gap:10px;padding:2px 0;border:0;font-size:14px;line-height:1.65}
 #hx .hx-table td::before{content:attr(data-label);flex:0 0 58px;color:var(--hx-faint);font-size:12px;font-weight:700;padding-top:3px}
}
@media (max-width:520px){
 #hx .hx-brow{grid-template-columns:1fr auto;}
 #hx .hx-bstate{grid-column:2;}
 #hx .hx-len{margin-left:0;width:100%}
 #hx .hx-nts{grid-template-columns:1fr}
}
</style>"""


def inner():
    return r"""<div id="hx">

<section class="hx-hero">
  <div class="wrap">
    <p class="hx-eyebrow">청약 가점 · GTX · 3기 신도시</p>
    <h1>내 청약 가점 몇 점인지,<br>2026년 실제 커트라인과 비교해 보세요</h1>
    <p class="hx-lead">무주택기간·부양가족 수·청약통장 가입기간만 고르면 84점 만점 청약 가점이 바로 계산되고, 2026년 청약홈에 공개된 실제 당첨 커트라인과 내 점수를 나란히 비교할 수 있습니다. 아래에서 GTX A~F 노선의 현재 상태와 3기 신도시 6개 지구의 위치·규모·일정도 한 화면에서 확인하세요.</p>
    <p class="hx-meta">공식 자료 기준일 2026년 12월 20일 · 출처 청약홈(한국부동산원), 국토교통부, 3기 신도시 정보포털</p>
  </div>
</section>

<nav class="hx-jump" aria-label="페이지 바로가기">
  <div class="wrap">
    <a href="#score">🧮 가점 계산기</a>
    <a href="#cutoff">📊 실제 커트라인</a>
    <a href="#special">🎯 특별공급</a>
    <a href="#gtx">🚄 GTX A~F</a>
    <a href="#newtown">🏙️ 3기 신도시</a>
    <a href="#sources">📚 출처</a>
  </div>
</nav>

<!-- ① 청약 가점 계산기 -->
<section class="hx-sec" id="score">
  <div class="wrap">
    <div class="hx-card">
      <span class="hx-tag">청약 가점 계산기</span>
      <h3>무주택기간·부양가족·통장 가입기간을 고르세요</h3>
      <div class="hx-form">
        <div class="hx-field">
          <label for="hxH">① 무주택기간 (최대 32점)</label>
          <select id="hxH">
            <option value="0">해당 없음 (유주택 또는 만 30세 미만 미혼)</option>
            <option value="2">1년 미만</option>
            <option value="4">1년 이상 ~ 2년 미만</option>
            <option value="6">2년 이상 ~ 3년 미만</option>
            <option value="8">3년 이상 ~ 4년 미만</option>
            <option value="10">4년 이상 ~ 5년 미만</option>
            <option value="12">5년 이상 ~ 6년 미만</option>
            <option value="14">6년 이상 ~ 7년 미만</option>
            <option value="16">7년 이상 ~ 8년 미만</option>
            <option value="18">8년 이상 ~ 9년 미만</option>
            <option value="20">9년 이상 ~ 10년 미만</option>
            <option value="22" selected>10년 이상 ~ 11년 미만</option>
            <option value="24">11년 이상 ~ 12년 미만</option>
            <option value="26">12년 이상 ~ 13년 미만</option>
            <option value="28">13년 이상 ~ 14년 미만</option>
            <option value="30">14년 이상 ~ 15년 미만</option>
            <option value="32">15년 이상</option>
          </select>
        </div>
        <div class="hx-field">
          <label for="hxF">② 부양가족 수 (본인 제외, 최대 35점)</label>
          <select id="hxF">
            <option value="5">0명</option>
            <option value="10" selected>1명</option>
            <option value="15">2명</option>
            <option value="20">3명</option>
            <option value="25">4명</option>
            <option value="30">5명</option>
            <option value="35">6명 이상</option>
          </select>
        </div>
        <div class="hx-field">
          <label for="hxS">③ 청약통장 가입기간 (본인, 최대 17점)</label>
          <select id="hxS">
            <option value="1">6개월 미만</option>
            <option value="2">6개월 이상 ~ 1년 미만</option>
            <option value="3">1년 이상 ~ 2년 미만</option>
            <option value="4">2년 이상 ~ 3년 미만</option>
            <option value="5">3년 이상 ~ 4년 미만</option>
            <option value="6">4년 이상 ~ 5년 미만</option>
            <option value="7">5년 이상 ~ 6년 미만</option>
            <option value="8">6년 이상 ~ 7년 미만</option>
            <option value="9">7년 이상 ~ 8년 미만</option>
            <option value="10">8년 이상 ~ 9년 미만</option>
            <option value="11">9년 이상 ~ 10년 미만</option>
            <option value="12" selected>10년 이상 ~ 11년 미만</option>
            <option value="13">11년 이상 ~ 12년 미만</option>
            <option value="14">12년 이상 ~ 13년 미만</option>
            <option value="15">13년 이상 ~ 14년 미만</option>
            <option value="16">14년 이상 ~ 15년 미만</option>
            <option value="17">15년 이상</option>
          </select>
        </div>
        <div class="hx-field">
          <label for="hxSp">④ 배우자 통장 가입기간 (합산 최대 3점, 본인과 합쳐 17점 한도)</label>
          <select id="hxSp">
            <option value="0" selected>배우자 없음 또는 통장 미가입</option>
            <option value="1">배우자 가입기간 1년 미만 (6개월 적용, 1점)</option>
            <option value="2">배우자 가입기간 1년 이상 ~ 2년 미만 (1점)</option>
            <option value="3">배우자 가입기간 2년 이상 (3점)</option>
          </select>
        </div>
      </div>

      <div class="hx-result" aria-live="polite">
        <div class="hx-score"><span id="hxTotal">44</span><small> / 84점</small></div>
        <div class="hx-break" id="hxBreak"><span>무주택 22점</span><span>부양 10점</span><span>통장 12점</span></div>
        <div class="hx-bar" aria-hidden="true"><i class="b1" id="hxBar1"></i><i class="b2" id="hxBar2"></i><i class="b3" id="hxBar3"></i></div>
      </div>

      <div class="hx-verdict">
        <b>과거 공개 수치로 본 내 위치(참고):</b> <span id="hxBand"></span>
        <div class="hx-bench" id="hxBench"></div>
      </div>

      <div class="hx-special" id="hxSpecial" hidden>
        <b>가점이 낮다면 특별공급을 먼저 확인하세요.</b><br>
        <span id="hxSpecialMsg"></span>
        <br>· <b>신생아 특별공급</b>: 공고일 현재 2세 미만 자녀(태아·입양 포함), 무주택세대구성원, 혼인 여부 무관
        <br>· <b>신혼부부 특별공급</b>: 혼인 7년 이내 등, 무주택세대구성원, 소득 기준 충족
        <br>· <b>생애최초 특별공급</b>: 세대원 모두 주택 소유 이력 없음, 5년 이상 소득세 납부, 소득 기준 충족
        <br><a href="#special">특별공급 핵심 기준 자세히 보기 →</a>
      </div>

      <p class="hx-note">가점 항목과 점수표는 「주택공급에 관한 규칙」 별표1과 청약홈 청약가점계산 기준입니다. 실제 청약 때는 입주자모집공고일 기준으로 무주택기간·부양가족 수·통장 가입기간이 자동 산정되니, 등본과 통장 순위확인서를 함께 확인하세요. 위 비교는 과거 공개 수치를 기준으로 한 참고용이며 다음 공고의 당첨을 보장하지 않습니다.</p>
    </div>
  </div>
</section>

<!-- ② 공식 기준표와 실제 커트라인 -->
<section class="hx-sec" id="cutoff">
  <div class="wrap">
    <h2>📊 청약 가점 기준표와 2026년 실제 당첨 커트라인</h2>
    <p class="hx-sub">아래 가점표와 단지별 커트라인은 공개된 공식 자료와 청약홈 당첨 결과를 그대로 정리한 수치입니다. 계산기의 비교 결과와 구분해서 봐 주세요.</p>

    <div class="hx-card">
      <span class="hx-tag">공식 가점표</span>
      <h3>무주택기간 32점 + 부양가족 35점 + 청약통장 17점 = 84점</h3>
      <div class="hx-grid3">
        <div class="hx-mini">
          <h4>① 무주택기간 (32점)</h4>
          <div class="hx-row"><span>1년 미만</span><b>2점</b></div>
          <div class="hx-row"><span>1년 이상 ~ 2년 미만</span><b>4점</b></div>
          <div class="hx-row"><span>2년 이상 ~ 3년 미만</span><b>6점</b></div>
          <div class="hx-row"><span>3년 이상 ~ 4년 미만</span><b>8점</b></div>
          <div class="hx-row"><span>4년 이상 ~ 5년 미만</span><b>10점</b></div>
          <div class="hx-row"><span>5년 이상 ~ 6년 미만</span><b>12점</b></div>
          <div class="hx-row"><span>6년 이상 ~ 7년 미만</span><b>14점</b></div>
          <div class="hx-row"><span>7년 이상 ~ 8년 미만</span><b>16점</b></div>
          <div class="hx-row"><span>8년 이상 ~ 9년 미만</span><b>18점</b></div>
          <div class="hx-row"><span>9년 이상 ~ 10년 미만</span><b>20점</b></div>
          <div class="hx-row"><span>10년 이상 ~ 11년 미만</span><b>22점</b></div>
          <div class="hx-row"><span>11년 이상 ~ 12년 미만</span><b>24점</b></div>
          <div class="hx-row"><span>12년 이상 ~ 13년 미만</span><b>26점</b></div>
          <div class="hx-row"><span>13년 이상 ~ 14년 미만</span><b>28점</b></div>
          <div class="hx-row"><span>14년 이상 ~ 15년 미만</span><b>30점</b></div>
          <div class="hx-row"><span>15년 이상</span><b>32점</b></div>
          <div class="hx-row"><span>유주택 또는 만 30세 미만 미혼</span><b>0점</b></div>
          <p class="hx-note">만 30세가 되는 날부터 기산. 30세 전 혼인하면 혼인신고일부터.</p>
        </div>
        <div class="hx-mini">
          <h4>② 부양가족 수 (35점)</h4>
          <div class="hx-row"><span>0명 (본인 제외)</span><b>5점</b></div>
          <div class="hx-row"><span>1명</span><b>10점</b></div>
          <div class="hx-row"><span>2명</span><b>15점</b></div>
          <div class="hx-row"><span>3명</span><b>20점</b></div>
          <div class="hx-row"><span>4명</span><b>25점</b></div>
          <div class="hx-row"><span>5명</span><b>30점</b></div>
          <div class="hx-row"><span>6명 이상</span><b>35점</b></div>
          <p class="hx-note">배우자, 3년 이상 같은 등본에 있는 직계존속, 미혼 직계비속이 대상입니다. 만 30세 이상 자녀는 1년 이상 같은 등본에 있어야 합니다.</p>
        </div>
        <div class="hx-mini">
          <h4>③ 청약통장 가입기간 (17점)</h4>
          <div class="hx-row"><span>6개월 미만</span><b>1점</b></div>
          <div class="hx-row"><span>6개월 이상 ~ 1년 미만</span><b>2점</b></div>
          <div class="hx-row"><span>1년 이상 ~ 2년 미만</span><b>3점</b></div>
          <div class="hx-row"><span>2년 이상 ~ 3년 미만</span><b>4점</b></div>
          <div class="hx-row"><span>3년 이상 ~ 4년 미만</span><b>5점</b></div>
          <div class="hx-row"><span>4년 이상 ~ 5년 미만</span><b>6점</b></div>
          <div class="hx-row"><span>5년 이상 ~ 6년 미만</span><b>7점</b></div>
          <div class="hx-row"><span>6년 이상 ~ 7년 미만</span><b>8점</b></div>
          <div class="hx-row"><span>7년 이상 ~ 8년 미만</span><b>9점</b></div>
          <div class="hx-row"><span>8년 이상 ~ 9년 미만</span><b>10점</b></div>
          <div class="hx-row"><span>9년 이상 ~ 10년 미만</span><b>11점</b></div>
          <div class="hx-row"><span>10년 이상 ~ 11년 미만</span><b>12점</b></div>
          <div class="hx-row"><span>11년 이상 ~ 12년 미만</span><b>13점</b></div>
          <div class="hx-row"><span>12년 이상 ~ 13년 미만</span><b>14점</b></div>
          <div class="hx-row"><span>13년 이상 ~ 14년 미만</span><b>15점</b></div>
          <div class="hx-row"><span>14년 이상 ~ 15년 미만</span><b>16점</b></div>
          <div class="hx-row"><span>15년 이상</span><b>17점</b></div>
          <p class="hx-note">배우자 가입기간은 50%만 반영해 최대 3점, 본인과 합쳐 17점까지입니다. 미성년 가입기간은 5년까지만 인정됩니다(2024.7.1 시행).</p>
        </div>
      </div>
      <p class="hx-src">출처: <a href="https://www.applyhome.co.kr/ap/apg/selectAddpntCalculatorView.do" target="_blank" rel="noopener">청약홈 청약가점계산</a> · <a href="https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&amp;lsJoLnkSeq=1033570409" target="_blank" rel="noopener">주택공급에 관한 규칙 별표1</a></p>
    </div>

    <div class="hx-card">
      <span class="hx-tag">실제 당첨 결과</span>
      <h3>2026년 수도권 주요 단지 당첨 커트라인</h3>
      <p class="hx-sub" style="margin-bottom:4px">해당지역 1순위 가점제 당첨자 가운데 가장 낮은 가점(최저)과 가장 높은 가점(최고)입니다. 추첨제·특별공급 당첨자는 빠져 있습니다.</p>
      <div class="hx-tablewrap">
        <table class="hx-table">
          <thead><tr><th>단지 (지역)</th><th>발표일</th><th>최저~최고</th></tr></thead>
          <tbody>
            <tr><td data-label="단지">아크로 드 서초 <small>(서울 서초)</small></td><td data-label="발표일">2026.04.09</td><td data-label="가점"><b>69~84점</b><br><small>평균 74.7 · 59㎡C는 84점</small></td></tr>
            <tr><td data-label="단지">오티에르 반포 <small>(서울 서초)</small></td><td data-label="발표일">2026.04.21</td><td data-label="가점"><b>69~74점</b><br><small>평균 72.3</small></td></tr>
            <tr><td data-label="단지">이촌 르엘 <small>(서울 용산)</small></td><td data-label="발표일">2026.04.20</td><td data-label="가점"><b>69점</b><br><small>5개 주택형 모두 69점</small></td></tr>
            <tr><td data-label="단지">공덕역자이르네 <small>(서울 마포)</small></td><td data-label="발표일">2026.05.08</td><td data-label="가점"><b>62~73점</b></td></tr>
            <tr><td data-label="단지">중화역 라온프라이빗 센트로 <small>(서울 중랑)</small></td><td data-label="발표일">2026.11.25</td><td data-label="가점"><b>44~66점</b><br><small>59㎡ 66점 · 84㎡ 54점</small></td></tr>
            <tr><td data-label="단지">해링턴 플레이스 문래 <small>(서울 영등포)</small></td><td data-label="발표일">2026.12.02</td><td data-label="가점"><b>48~56점</b></td></tr>
            <tr><td data-label="단지">경희궁 에피트 <small>(서울 종로)</small></td><td data-label="발표일">2026.12.04</td><td data-label="가점"><b>49~64점</b><br><small>39·59㎡ 64점 · 84A 49점</small></td></tr>
          </tbody>
        </table>
      </div>
      <p class="hx-note"><b>2026년 전체 흐름</b><br>
      · 서울 민영 194개 주택형: 평균 63.1점, 중앙값 64점. 65점 이상이 41.8%, 70점 이상이 19개(한국경제 2026.12.07 청약홈 분석, 청약랩 정리)<br>
      · 2026년 상반기 수도권 민영 평균: 서울 64.12점, 경기 48.89점, 인천 49.03점(홈두부 분석, EBN 2026.08.03)<br>
      · 2026년 12월 당첨 발표 13개 단지 36개 주택형: 커트라인 중앙값 45점, 평균 43.5점(청약피드 2026.12.19 갱신)<br>
      · 최저 커트라인 사례: 동작 드파인 아르티아 109㎡A 29점, 강북 더 리치먼드 미아 32점(청약홈 공개 분포)</p>
      <p class="hx-src">출처: <a href="https://www.yna.co.kr/view/AKR20260409015100003" target="_blank" rel="noopener">연합뉴스 2026.04.09</a> · <a href="https://www.ebn.co.kr/news/articleView.html?idxno=1718788" target="_blank" rel="noopener">EBN 2026.08.03</a> · <a href="https://cheongyaklab.com/junghwa-raon-centro-winning-scores/" target="_blank" rel="noopener">청약랩 중화역 라온프라이빗</a> · <a href="https://cheongyaklab.com/gyeonghuigung-epit-special-supply-result/" target="_blank" rel="noopener">청약랩 경희궁 에피트</a> · <a href="https://chungyak.kr/reports/cutline/" target="_blank" rel="noopener">청약피드 2026.12</a> · 청약홈 당첨 가점 공개 자료</p>

      <div class="hx-callout">
        <b>3기 신도시 공공분양은 가점이 아니라 청약저축 납입인정액 순입니다.</b><br>
        공공분양 일반공급은 무주택 3년 이상 1순위 가운데 청약저축 인정 총액이 많은 순으로 뽑습니다. 2026년 본청약 84㎡ 실제 당첨선(당해/경기/기타)은 고양창릉 S-1 2,785만 / 2,865만 / 3,090만 원, 남양주왕숙2 A-3 2,700만 / 2,995만 / 3,030만 원이었습니다. 같은 왕숙2 A-3 84A에서도 신생아 우선공급 당첨선은 1,770만 원(당해)으로 일반 우선공급보다 930만 원 낮았습니다.
      </div>
      <p class="hx-src">출처: <a href="https://www.fnnews.com/news/202606301818065319" target="_blank" rel="noopener">파이낸셜뉴스 2026.06.30</a> · LH 당첨자 발표(고양창릉 S1, 남양주왕숙2 A1·A3)</p>
    </div>
  </div>
</section>

<!-- ③ 특별공급 -->
<section class="hx-sec" id="special">
  <div class="wrap">
    <h2>🎯 가점이 부족할 때 보는 특별공급 핵심 기준</h2>
    <p class="hx-sub">세 유형 모두 무주택세대구성원이 기본이고, 소득·자녀·통장 요건은 「주택공급에 관한 규칙」과 단지 입주자모집공고문을 따릅니다. 아래는 2026년 11월 24일 시행 규칙 기준 핵심 요약입니다.</p>

    <div class="hx-sp">
      <h4>👶 신생아 특별공급</h4>
      <ul>
        <li><b>대상</b>: 입주자모집공고일 현재 <b>2세 미만 자녀</b>(2세가 되는 날 포함, 태아·입양 자녀 포함)가 있는 무주택세대구성원. 혼인 여부는 따지지 않습니다.</li>
        <li><b>소득</b>: 국민주택은 전년도 도시근로자 월평균 소득 <b>130% 이하</b>, 85㎡ 이하 민영주택은 <b>160% 이하</b>. 소득이 넘으면 재산 기준(29등급 평균 이하)으로 예외 인정됩니다.</li>
        <li><b>통장·선정</b>: 1순위 요건을 갖춘 사람이 대상이며, 추첨으로 한 차례만 뽑습니다.</li>
        <li><b>물량</b>: 국민주택 건설량의 15% 범위, 민영주택(85㎡ 이하) 10% 범위. 우선 물량 50%는 소득 100%(국민)·130%(민영) 이하에게 돌아갑니다.</li>
      </ul>
    </div>

    <div class="hx-sp">
      <h4>💑 신혼부부 특별공급</h4>
      <ul>
        <li><b>대상</b>: 혼인기간 <b>7년 이내</b>인 무주택세대구성원. 6세 이하 자녀를 둔 한부모가족이나 예비신혼부부도 해당됩니다(공고문의 세부 요건 확인).</li>
        <li><b>소득</b>: 85㎡ 이하 민영주택은 <b>140% 이하</b>(맞벌이 160% 이하). 공공분양은 우선·일반공급 130% 이하(맞벌이 140% 이하), 추첨공급 130% 이하(맞벌이 200% 이하) 기준이 쓰입니다.</li>
        <li><b>순위</b>: 1순위는 혼인 중 자녀를 출산·임신·입양한 경우, 그 밖은 2순위입니다. 같은 순위에서는 거주지, 자녀 수 순으로 선정합니다.</li>
        <li><b>물량</b>: 85㎡ 이하 민영주택 건설량의 15% 범위.</li>
      </ul>
    </div>

    <div class="hx-sp">
      <h4>🌱 생애최초 특별공급</h4>
      <ul>
        <li><b>대상</b>: 세대에 속한 모든 사람이 과거 주택을 소유한 적이 없고, 혼인 중이거나 자녀가 있는 사람(또는 소득세 5년 이상 납부자)이며, <b>5년 이상 소득세를 납부</b>한 근로자·자영업자.</li>
        <li><b>소득</b>: 국민주택 <b>130% 이하</b>, 85㎡ 이하 민영주택 <b>160% 이하</b>(소득 초과 시 재산 기준 예외).</li>
        <li><b>통장</b>: 국민주택은 1순위이면서 <b>저축액 600만 원 이상</b>(선납금 포함)이어야 합니다. 민영주택도 1순위가 기본입니다.</li>
        <li><b>물량</b>: 국민주택 20% 범위, 85㎡ 이하 민영주택 17% 범위(공공택지 외 택지는 7%). 단독세대주 등은 전용 60㎡ 이하 주택만 신청할 수 있습니다.</li>
      </ul>
    </div>

    <p class="hx-note">소득 기준 금액은 2026년 공공분양 100% 기준 3인 이하 753만 원, 4인 880만 원, 5인 933만 원(LH청약플러스 안내)이며 해마다 바뀝니다. 2023년 3월 28일 이후 출산 자녀가 있으면 일부 유형에서 소득·자산 기준이 완화됩니다. 투기과열지구 민영 일반공급은 1순위 경쟁 시 60㎡ 이하 가점 40%·추첨 60%, 60~85㎡ 가점 70%·추첨 30%로 뽑으니, 가점이 낮아도 추첨 물량을 확인하세요.</p>
    <p class="hx-src">출처: <a href="https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&amp;lsJoLnkSeq=1033570409" target="_blank" rel="noopener">주택공급에 관한 규칙 제35조의3·제41조·제43조</a> · <a href="https://apply.lh.or.kr/lhapply/cm/cntnts/cntntsView.do?cntntsId=1201476&amp;mi=1202028" target="_blank" rel="noopener">LH청약플러스 특별공급 안내</a></p>
  </div>
</section>

<!-- ④ GTX -->
<section class="hx-sec" id="gtx">
  <div class="wrap">
    <h2>🚄 GTX A~F 노선별 공식 현황</h2>
    <p class="hx-sub">2026년 12월 현재 A노선은 일부만 운행 중이고, B·C는 공사 중이며, D·E·F는 제5차 국가철도망 구축계획 공청회안(2026.12.4)에 신규사업으로 올랐습니다. 상태별로 골라 보세요.</p>

    <div class="hx-chips" role="group" aria-label="GTX 노선 상태 필터">
      <button type="button" class="is-on" data-gtx="all">전체 6개 노선</button>
      <button type="button" data-gtx="run">운행 중</button>
      <button type="button" data-gtx="build">공사 중</button>
      <button type="button" data-gtx="plan">계획(5차 계획안)</button>
    </div>

    <div class="hx-gtxs" id="hxGtx">
      <article class="hx-gtx" data-status="run">
        <div class="hx-ghead"><h3>GTX-A</h3><span class="hx-badge run">운행 중 (일부 구간)</span><span class="hx-len">운정중앙~동탄 약 82.1km</span></div>
        <p class="hx-route"><b>주요 역</b> · 운정중앙 · 킨텍스 · 대곡 · 연신내 · 서울역 · (삼성) · 수서 · 성남 · 구성 · 동탄</p>
        <ul>
          <li><b>개통</b>: 수서~동탄 2024년 3월 30일(구성역 6월 29일), 운정중앙~서울역 2024년 12월 28일. 운정중앙~서울역 32.3km, 5개 역.</li>
          <li><b>끊긴 구간</b>: 서울역~수서(삼성역)는 2026년 12월 현재 운행하지 않습니다. 삼성역 기둥 철근 누락 보강방안을 연내 결정할 예정이고, 무정차 통과는 2027년 상반기 정도로 예상합니다(국토부 2026.12.10). 삼성역 정차를 포함한 완전 개통 목표는 2028년입니다.</li>
          <li><b>추가역</b>: 창릉역은 2025년 초 착공, 2030년 개통 예정입니다.</li>
          <li><b>연장</b>: 동탄~평택지제 20.9km는 평택시가 사업비를 부담하는 원인자 부담 방식으로 실시설계 단계입니다.</li>
        </ul>
        <p class="hx-src">출처: <a href="https://www.korea.kr/briefing/pressReleaseView.do?newsId=156665082" target="_blank" rel="noopener">국토부 2024.12.11 보도자료</a> · <a href="https://www.gtx-a.com/releaseDetail.do?boardId=151" target="_blank" rel="noopener">GTX-A 누리집 2024.12.29</a> · <a href="https://www.neonet.co.kr/novo-rebank/view/news/NewsDetail.neo?news_gbn=head&amp;page=&amp;seq=130204" target="_blank" rel="noopener">국토부 2026.12.10 설명자료</a></p>
      </article>

      <article class="hx-gtx" data-status="build">
        <div class="hx-ghead"><h3>GTX-B</h3><span class="hx-badge build">공사 중</span><span class="hx-len">인천대입구~마석 약 82.7km</span></div>
        <p class="hx-route"><b>주요 역</b> · 인천대입구 · 인천시청 · 부평 · 부천종합운동장 · 신도림 · 여의도 · 용산 · 서울역 · 청량리 · 상봉 · 별내 · 왕숙 · 평내호평 · 마석</p>
        <ul>
          <li><b>구간</b>: 인천 송도(인천대입구)~남양주 마석, 정거장 14개.</li>
          <li><b>사업</b>: 용산~상봉 20km는 재정구간, 인천대입구~용산·상봉~마석은 민자구간입니다. 2024년 3월 착공식을 열었고 민자구간은 2025년 8월 본공사에 들어갔습니다.</li>
          <li><b>일정</b>: 개통 목표는 2031년입니다. 재정구간 시공사 선정 입찰이 유찰되면서 2031년 개통도 장담하기 어렵다는 보도가 나왔습니다.</li>
          <li><b>연장</b>: 마석~가평~춘천 55.7km는 지자체가 비용을 부담하는 별도 사업으로 협의 중입니다.</li>
        </ul>
        <p class="hx-src">출처: <a href="https://bucheon.go.kr/site/homepage/menu/viewMenu?menuid=148006006003005001" target="_blank" rel="noopener">부천시 GTX-B 안내</a> · <a href="https://www.namdong.go.kr/main/area/city/traffic/line-b.jsp" target="_blank" rel="noopener">남동구청 사업개요</a> · 국토부 고시 제2024-373호</p>
      </article>

      <article class="hx-gtx" data-status="build">
        <div class="hx-ghead"><h3>GTX-C</h3><span class="hx-badge build">공사 중</span><span class="hx-len">덕정~수원·상록수 86.6km</span></div>
        <p class="hx-route"><b>주요 역</b> · 덕정 · 의정부 · 창동 · 광운대 · 청량리 · 왕십리 · 삼성 · 양재 · 정부과천청사 · 인덕원 · 금정 · 의왕 · 수원 · 상록수</p>
        <ul>
          <li><b>개요</b>: 양주 덕정~수원·안산 상록수, 정거장 14개, 총사업비 4조 9,272억 원(민자 BTO).</li>
          <li><b>진행</b>: 공사비 분쟁 중재 결과를 반영해 2026년 9월 15일 본착공했습니다. 공사기간 60개월, 2031년 9월 개통 목표입니다.</li>
          <li><b>효과</b>: 덕정~삼성역 80분에서 30분, 수원역~청량리역 75분에서 30분으로 줄어듭니다.</li>
          <li><b>연장</b>: 덕정~동두천 9.6km, 수원~온양온천 69.9km 연장은 지자체 부담 방식으로 추진 중이며 제5차 국가철도망 계획안에서는 빠졌습니다.</li>
        </ul>
        <p class="hx-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148971823" target="_blank" rel="noopener">국토부 2026.09.14 보도자료</a> · <a href="https://new.gccity.go.kr/portal/contents.do?mId=0305020300" target="_blank" rel="noopener">과천시 GTX-C 안내</a> · <a href="https://web3.newspim.com/news/view/20261203001219" target="_blank" rel="noopener">뉴스핌 2026.12.03</a></p>
      </article>

      <article class="hx-gtx" data-status="plan">
        <div class="hx-ghead"><h3>GTX-D</h3><span class="hx-badge plan">계획 (5차 계획안)</span><span class="hx-len">김포·인천공항~부천~강남~경기 동부</span></div>
        <p class="hx-route"><b>구상 경로</b> · 인천공항·김포 장기 → 부천 대장 → 서울 강남(신림·사당·강남·삼성·잠실) → 하남·원주 방향</p>
        <ul>
          <li><b>현재 단계</b>: 2026년 12월 4일 제5차 국가철도망 구축계획(2026~2035) 공청회안에 GTX-D·E·F 신설이 반영됐습니다. D·E·F 사업비는 합계 21조 6,000억 원 규모입니다.</li>
          <li><b>아직 정해지지 않은 것</b>: 예비타당성조사 전 단계이고, 세부 정차역과 개통 시기는 공개되지 않았습니다. 공청회안은 연내 확정·고시 목표입니다.</li>
          <li><b>먼저 가는 구간</b>: 서부권 광역급행철도(김포 장기~인천 검단·계양~부천 대장~부천종합운동장)는 GTX-D의 일부 구간으로 2025년 예비타당성조사를 통과했습니다(B/C 0.90, AHP 0.547).</li>
        </ul>
        <p class="hx-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977224" target="_blank" rel="noopener">국토부 2026.12.04 공청회 보도자료</a> · <a href="https://web3.newspim.com/news/view/20261203001219" target="_blank" rel="noopener">뉴스핌 2026.12.03</a></p>
      </article>

      <article class="hx-gtx" data-status="plan">
        <div class="hx-ghead"><h3>GTX-E</h3><span class="hx-badge plan">계획 (5차 계획안)</span><span class="hx-len">인천공항~서울 북부~남양주</span></div>
        <p class="hx-route"><b>구상 경로</b> · 인천공항 → 김포공항 → 부천 대장 → 서울 북부(연신내 등) → 구리 → 남양주 덕소·왕숙2 방향</p>
        <ul>
          <li><b>현재 단계</b>: 제5차 국가철도망 구축계획 공청회안 신규사업입니다.</li>
          <li><b>아직 정해지지 않은 것</b>: 예비타당성조사 전 단계이며 정차역과 개통 시기는 발표되지 않았습니다.</li>
        </ul>
        <p class="hx-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977224" target="_blank" rel="noopener">국토부 2026.12.04 공청회 보도자료</a> · KBS 2026.12.05 보도</p>
      </article>

      <article class="hx-gtx" data-status="plan">
        <div class="hx-ghead"><h3>GTX-F</h3><span class="hx-badge plan">계획 (5차 계획안)</span><span class="hx-len">수도권 외곽 순환</span></div>
        <p class="hx-route"><b>구상 경로</b> · 의정부 · 고양 대곡 · 수원 · 하남 교산 · 남양주 왕숙2 등 수도권 외곽을 잇는 순환 노선</p>
        <ul>
          <li><b>현재 단계</b>: 제5차 국가철도망 구축계획 공청회안 신규사업입니다.</li>
          <li><b>우선 구간 구상</b>: 2024년 정부 계획에서는 하남 교산~남양주 왕숙2 구간을 먼저 추진하는 방안이 제시됐고, 1단계 개통 목표는 2035년이었습니다.</li>
          <li><b>아직 정해지지 않은 것</b>: 예비타당성조사 전 단계이며 구간·정차역·개통 시기는 미정입니다.</li>
        </ul>
        <p class="hx-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977224" target="_blank" rel="noopener">국토부 2026.12.04 공청회 보도자료</a> · <a href="https://web3.newspim.com/news/view/20261203001219" target="_blank" rel="noopener">뉴스핌 2026.12.03</a></p>
      </article>
    </div>

    <p class="hx-note">노선 현황은 2026년 12월 20일 기준 공개 자료입니다. 제5차 국가철도망 계획안은 확정·고시 전이라 노선과 정차역이 바뀔 수 있습니다. 계획에 반영됐다고 해서 착공이나 개통이 확정된 것은 아니고, 예비타당성조사·기본계획·설계·착공 절차가 남아 있습니다.</p>
  </div>
</section>

<!-- ⑤ 3기 신도시 -->
<section class="hx-sec" id="newtown">
  <div class="wrap">
    <h2>🏙️ 3기 신도시 6개 지구 비교</h2>
    <p class="hx-sub">면적과 호수는 3기 신도시 정보포털(국토교통부·LH) 기준입니다. 첫 본청약과 첫 입주 시기는 LH 공고와 2026년 10월 국토부·LH 발표를 바탕으로 한 보도 기준이며, 공정에 따라 달라질 수 있습니다.</p>

    <div class="hx-nts">
      <article class="hx-nt">
        <header><h3>인천 계양</h3><span class="hx-badge run">첫 입주 2026.12 예정</span></header>
        <dl>
          <dt>위치</dt><dd>인천 계양구 귤현·동양·박촌·병방·상야동</dd>
          <dt>규모</dt><dd><b>335만㎡ · 1.8만 호</b>(17,980호)</dd>
          <dt>철도</dt><dd>인천1호선·공항철도 인접, GTX-D·E(5차 계획안)</dd>
          <dt>일정</dt><dd>첫 본청약 2024.9 · 3기 신도시 첫 입주 예정지</dd>
        </dl>
      </article>

      <article class="hx-nt">
        <header><h3>고양 창릉</h3><span class="hx-badge build">첫 입주 2027.12 예정</span></header>
        <dl>
          <dt>위치</dt><dd>고양 덕양구 원흥·동산·용두·향동·화전·도내·행신·화정·성사동</dd>
          <dt>규모</dt><dd><b>812만㎡ · 3.8만 호</b>(38,334호)</dd>
          <dt>철도</dt><dd>GTX-A 창릉역(2030 예정), 고양은평선(계획)</dd>
          <dt>일정</dt><dd>첫 본청약 2025.2 · 첫 입주 2027.12 예정</dd>
        </dl>
      </article>

      <article class="hx-nt">
        <header><h3>부천 대장</h3><span class="hx-badge build">첫 입주 2028.1 예정</span></header>
        <dl>
          <dt>위치</dt><dd>경기 부천 대장·오정·원종·삼정동</dd>
          <dt>규모</dt><dd><b>345만㎡ · 2.0만 호</b>(20,318호)</dd>
          <dt>철도</dt><dd>7호선·서해선 부천종합운동장 인접, 대장홍대선(추진), GTX-D·E(5차 계획안)</dd>
          <dt>일정</dt><dd>첫 본청약 2025.4 · 첫 입주 2028.1 예정</dd>
        </dl>
      </article>

      <article class="hx-nt">
        <header><h3>남양주 왕숙</h3><span class="hx-badge build">첫 입주 2028.8 예정</span></header>
        <dl>
          <dt>위치</dt><dd>경기 남양주 진접읍·진건읍·퇴계원읍</dd>
          <dt>규모</dt><dd><b>1,029만㎡ · 6.4만 호</b>(64,159호)</dd>
          <dt>철도</dt><dd>GTX-B(왕숙역 예정), 별내선·진접선·경춘선 인접</dd>
          <dt>일정</dt><dd>첫 본청약 2025.7 · 첫 입주 2028.8 예정</dd>
        </dl>
      </article>

      <article class="hx-nt">
        <header><h3>남양주 왕숙2</h3><span class="hx-badge build">첫 입주 2029.2 예정</span></header>
        <dl>
          <dt>위치</dt><dd>경기 남양주 일패동·이패동</dd>
          <dt>규모</dt><dd><b>239만㎡ · 1.6만 호</b>(15,955호)</dd>
          <dt>철도</dt><dd>GTX-B·경의중앙선 인접, 강동하남남양주선(계획)</dd>
          <dt>일정</dt><dd>첫 본청약 2026.4 · 첫 입주 2029.2 예정</dd>
        </dl>
      </article>

      <article class="hx-nt">
        <header><h3>하남 교산</h3><span class="hx-badge build">첫 입주 2029.6 예정</span></header>
        <dl>
          <dt>위치</dt><dd>경기 하남 천현·교산·춘궁동 등</dd>
          <dt>규모</dt><dd><b>686만㎡ · 3.7만 호</b>(36,697호)</dd>
          <dt>철도</dt><dd>GTX-D·F(5차 계획안), 송파~하남 도시철도(계획)</dd>
          <dt>일정</dt><dd>첫 본청약 2025.3 · 첫 입주 2029.6 예정</dd>
        </dl>
      </article>
    </div>

    <article class="hx-nt hx-wide">
      <header><h3>광명시흥 (기타 공공주택지구)</h3><span class="hx-badge plan">착공 2027년 말 목표</span></header>
      <dl style="grid-template-columns:48px 1fr">
        <dt>위치</dt><dd>경기 광명·시흥 일원(서울 경계 최단 1km)</dd>
        <dt>규모</dt><dd><b>1,271만㎡ · 6.7만 호</b>, 3기 신도시 가운데 최대</dd>
        <dt>일정</dt><dd>2026년 7월부터 협의보상 시작, 2027년 말 착공·2031년 첫 입주 목표</dd>
      </dl>
    </article>

    <p class="hx-note">그 밖에 3기 신도시 정보포털은 의왕·군포·안산(597만㎡·4.2만 호), 화성 진안(435만㎡·2.9만 호), 인천 구월2, 화성 봉담3, 과천 과천, 안산 장상을 기타 공공주택지구로 안내합니다. 2026년 10월 기준 3기 신도시 6개 지구는 모두 본청약 공고가 한 번 이상 나왔고, 인천 계양을 제외하면 첫 입주까지 1~3년이 남아 있습니다.</p>
    <p class="hx-src">출처: <a href="https://www.xn--3-3u6ey6lv7rsa.kr/kor/CMS/Contents/Contents.do?mCode=MN036" target="_blank" rel="noopener">3기 신도시 정보포털(신도시 소개)</a> · <a href="https://www.xn--3-3u6ey6lv7rsa.kr/kor/CMS/Contents/Contents.do?mCode=MN037" target="_blank" rel="noopener">지구별 개요</a> · <a href="https://www.asiatoday.co.kr/kn/view.php?key=20261018010005496" target="_blank" rel="noopener">아시아투데이 2026.10.18</a> · <a href="https://www.fnnews.com/news/202610310530515433" target="_blank" rel="noopener">파이낸셜뉴스 2026.10.31</a> · <a href="https://www.donga.com/news/Economy/article/all/20260726/134367226/2" target="_blank" rel="noopener">동아일보 2026.07.26</a></p>
  </div>
</section>

<!-- FAQ -->
<section class="hx-sec" id="faq">
  <div class="wrap">
    <h2>자주 묻는 질문</h2>
    <details>
      <summary>계산기 점수가 실제 당첨 점수와 같나요?</summary>
      <p>점수표는 청약홈과 「주택공급에 관한 규칙」 별표1이 같습니다. 다만 실제 청약 때는 단지 입주자모집공고일을 기준으로 무주택기간·부양가족 수·통장 가입기간을 다시 계산합니다. 공고일이 지나면 무주택기간 점수가 오를 수 있으니 신청 직전에 청약홈의 청약가점계산으로 한 번 더 확인하세요.</p>
    </details>
    <details>
      <summary>3기 신도시는 가점이 높아야 당첨되나요?</summary>
      <p>3기 신도시 공공분양 일반공급은 가점제가 아니라 무주택 3년 이상 1순위 가운데 청약저축 납입인정액이 많은 순으로 뽑습니다. 2026년 본청약에서는 84㎡ 당첨선이 2,700만~3,090만 원 수준이었습니다. 민간참여 단지나 민영주택은 가점제가 적용될 수 있으니 공고문을 확인하세요.</p>
    </details>
    <details>
      <summary>GTX-D·E·F는 언제 개통하나요?</summary>
      <p>2026년 12월 기준으로 제5차 국가철도망 구축계획 공청회안에 이름을 올린 단계이고, 예비타당성조사 전입니다. 정차역과 개통 시기는 아직 정해지지 않았습니다. 계획 고시가 끝나도 예타, 기본계획, 설계, 착공까지 시간이 더 걸립니다.</p>
    </details>
    <details>
      <summary>이 페이지의 수치는 언제 기준인가요?</summary>
      <p>2026년 12월 20일 공개 자료 기준입니다. 청약 커트라인은 새 당첨 발표가 나오면 달라지고, GTX와 3기 신도시 일정도 국토부·LH 발표에 따라 바뀝니다. 각 항목 아래의 공식 출처 링크가 최종 기준입니다.</p>
    </details>
  </div>
</section>

<!-- 관련 링크 -->
<section class="hx-sec" id="links">
  <div class="wrap">
    <h2>함께 보면 좋은 계산기와 글</h2>
    <div class="hx-links">
      <a class="hx-link" href="/calculator.html#acquisition">🧮 취득세 계산기 <span>집값과 전용면적만 넣으면 취득세·지방교육세·농어촌특별세가 바로 나옵니다</span></a>
      <a class="hx-link" href="/calculator.html#capital">🧮 양도세 계산기 <span>판 가격·산 가격·필요경비로 양도세 참고 금액을 확인합니다</span></a>
      <a class="hx-link" href="/calculator.html#compound">🧮 복리 계산기 <span>목돈·월 납입액·수익률로 10년 뒤 금액을 계산합니다</span></a>
      <a class="hx-link" href="/calculator.html">💰 돈 계산기 전체 보기 <span>공모주 증거금, 배당 세후, 연말정산, 자동차세 연납까지</span></a>
      <a class="hx-link" href="/ev-subsidy.html">⚡ 전기차 보조금 계산기·지자체별 잔여·2027 일정 <span>거주지·차종별 2026 보조금과 2027 지자체 공고 일정</span></a>
      <a class="hx-link" href="/posts/ev-subsidy-2027-pv5-cargo.html">2027년 전기차 보조금과 취득세 감면 <span>차량 구입 전에 챙길 세금 감면</span></a>
      <a class="hx-link" href="/posts/year-end-hidden-refunds-4.html">신청하지 않으면 사라지는 돈 네 가지 <span>연말 전에 확인할 환급·감면</span></a>
      <a class="hx-link" href="/posts/car-tax-december-2nd.html">12월 16일부터 자동차세 2기분, 연납했으면 고지서 안 옵니다 <span>자동차세 연납과 1월 할인</span></a>
      <a class="hx-link" href="/posts/year-end-tax-credit-3.html">연말정산, 12월 31일 전에 넣어야 세금 줄어드는 세 가지 <span>카드·연금저축·IRP 공제</span></a>
    </div>
  </div>
</section>

<!-- 출처 -->
<section class="hx-sec" id="sources">
  <div class="wrap">
    <h2>📚 공식 출처와 확인 기준일</h2>
    <div class="hx-card">
      <p class="hx-note" style="margin-top:0">모든 수치는 2026년 12월 20일에 확인한 공개 자료입니다. 청약 커트라인은 청약홈 당첨 결과를 인용한 보도와 공개 데이터 정리 사이트를 대조했고, 노선·지구 일정은 국토교통부와 LH의 발표를 기준으로 했습니다.</p>
      <ol class="hx-sources">
        <li><a href="https://www.applyhome.co.kr/ap/apg/selectAddpntCalculatorView.do" target="_blank" rel="noopener">청약홈 청약가점계산</a> (한국부동산원)</li>
        <li><a href="https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&amp;lsJoLnkSeq=1033570409" target="_blank" rel="noopener">주택공급에 관한 규칙</a> [시행 2026.11.24.] 별표1, 제35조의3, 제41조, 제43조</li>
        <li><a href="https://apply.lh.or.kr/lhapply/cm/cntnts/cntntsView.do?cntntsId=1201476&amp;mi=1202028" target="_blank" rel="noopener">LH청약플러스 특별공급 신청자격</a></li>
        <li><a href="https://www.yna.co.kr/view/AKR20260409015100003" target="_blank" rel="noopener">연합뉴스 2026.04.09</a> 아크로 드 서초 당첨 가점(청약홈 발표)</li>
        <li><a href="https://www.ebn.co.kr/news/articleView.html?idxno=1718788" target="_blank" rel="noopener">EBN 2026.08.03</a> 2026년 상반기 수도권 평균 당첨가점(홈두부 분석)</li>
        <li><a href="https://cheongyaklab.com/seoul-subscription-cutoff-scores-2026/" target="_blank" rel="noopener">청약랩</a> 2026년 서울 민영 194개 주택형 당첨선 정리(한국경제 2026.12.07 분석 인용)</li>
        <li><a href="https://chungyak.kr/reports/cutline/" target="_blank" rel="noopener">청약피드</a> 2026년 12월 당첨 커트라인(청약홈 공개 데이터)</li>
        <li><a href="https://zipdal.com/stats/cutoff/2026/seoul" target="_blank" rel="noopener">집달력</a> 2026년 서울 당첨 가점 분포(청약홈 공공데이터 집계, 2026.12.20 갱신)</li>
        <li><a href="https://www.fnnews.com/news/202606301818065319" target="_blank" rel="noopener">파이낸셜뉴스 2026.06.30</a> 3기 신도시 본청약 청약저축 커트라인</li>
        <li><a href="https://www.korea.kr/briefing/pressReleaseView.do?newsId=156665082" target="_blank" rel="noopener">국토교통부 2024.12.11 보도자료</a> GTX-A 운정중앙~서울역 개통</li>
        <li><a href="https://www.gtx-a.com/releaseDetail.do?boardId=151" target="_blank" rel="noopener">GTX-A 누리집 2024.12.29</a> 운정중앙~서울역 개통·창릉역 2030년 예정</li>
        <li><a href="https://www.neonet.co.kr/novo-rebank/view/news/NewsDetail.neo?news_gbn=head&amp;page=&amp;seq=130204" target="_blank" rel="noopener">국토교통부 2026.12.10</a> GTX 삼성역 안전 확보 방안</li>
        <li><a href="https://bucheon.go.kr/site/homepage/menu/viewMenu?menuid=148006006003005001" target="_blank" rel="noopener">부천시 GTX-B 안내</a> · <a href="https://www.namdong.go.kr/main/area/city/traffic/line-b.jsp" target="_blank" rel="noopener">남동구청 GTX-B 사업개요</a></li>
        <li><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148971823" target="_blank" rel="noopener">국토교통부 2026.09.14</a> GTX-C 착공</li>
        <li><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977224" target="_blank" rel="noopener">국토교통부 2026.12.04</a> 제5차 국가철도망 구축계획 공청회안(GTX-D·E·F)</li>
        <li><a href="https://www.xn--3-3u6ey6lv7rsa.kr/kor/CMS/Contents/Contents.do?mCode=MN036" target="_blank" rel="noopener">3기 신도시 정보포털</a> 지구별 면적·호수·위치</li>
        <li><a href="https://www.asiatoday.co.kr/kn/view.php?key=20261018010005496" target="_blank" rel="noopener">아시아투데이 2026.10.18</a> · <a href="https://www.fnnews.com/news/202610310530515433" target="_blank" rel="noopener">파이낸셜뉴스 2026.10.31</a> 3기 신도시 첫 입주 일정</li>
      </ol>
    </div>
    <p class="hx-note" style="margin-bottom:28px">이 페이지는 정보 제공 목적이며 청약·투자 권유가 아닙니다. 청약 자격과 일정은 단지 입주자모집공고문과 청약홈, LH청약플러스가 최종 기준입니다.</p>
  </div>
</section>

</div>
<script>
(function(){
  var h=document.getElementById('hxH'), f=document.getElementById('hxF'), s=document.getElementById('hxS'), sp=document.getElementById('hxSp');
  if(!h||!f||!s||!sp) return;
  var out=document.getElementById('hxTotal'), br=document.getElementById('hxBreak'), band=document.getElementById('hxBand');
  var bench=document.getElementById('hxBench'), spBox=document.getElementById('hxSpecial'), spMsg=document.getElementById('hxSpecialMsg');
  var b1=document.getElementById('hxBar1'), b2=document.getElementById('hxBar2'), b3=document.getElementById('hxBar3');

  var BENCH=[
    {name:'서울 강남권 선호 단지 최저 커트라인', sub:'아크로 드 서초·오티에르 반포·이촌 르엘, 2026.4 청약홈', score:69},
    {name:'서울 중앙값', sub:'2026년 서울 민영 194개 주택형(한국경제 12.7 분석)', score:64},
    {name:'서울 외곽 최근 사례', sub:'경희궁 에피트 84A 49점, 2026.12.4 청약홈', score:49},
    {name:'경기·인천 상반기 평균', sub:'경기 48.9점·인천 49.0점, 홈두부·EBN 2026.8', score:48.9},
    {name:'2026년 12월 전국 중앙값', sub:'당첨 발표 13개 단지 36개 주택형, 청약피드', score:45}
  ];

  function calc(){
    var hv=+h.value, fv=+f.value, sv=+s.value, spv=+sp.value;
    var sTotal=Math.min(17, sv+spv);
    var total=hv+fv+sTotal;
    out.textContent=total;
    br.innerHTML='<span>무주택 '+hv+'점</span><span>부양 '+fv+'점</span><span>통장 '+sTotal+'점</span>'+(spv?'<span>배우자 '+spv+'점 포함</span>':'');
    b1.style.width=(hv/84*100)+'%';
    b2.style.width=(fv/84*100)+'%';
    b3.style.width=(sTotal/84*100)+'%';

    var text;
    if(total>=84) text='2026년 최고 커트라인(84점, 아크로 드 서초 59㎡C)과 같은 만점입니다.';
    else if(total>=75) text='2026년 서울 선호 단지 평균(아크로 드 서초 74.7점, 오티에르 반포 72.3점) 이상 구간입니다.';
    else if(total>=69) text='서울 핵심 단지 최저 커트라인(69점, 아크로 드 서초·오티에르 반포·이촌 르엘) 이상 구간입니다.';
    else if(total>=64) text='2026년 서울 민영 주택형 중앙값(64점) 이상 구간입니다.';
    else if(total>=55) text='서울 중앙값(64점) 아래이고, 서울 외곽 일부 단지(중화역 84㎡ 54점, 해링턴 문래 48~56점) 부근입니다.';
    else if(total>=45) text='서울 외곽과 경기·인천 평균(48.9점·49.0점) 부근입니다.';
    else text='2026년 12월 전국 커트라인 중앙값(45점) 아래입니다.';
    band.textContent=text;

    var rows='';
    for(var i=0;i<BENCH.length;i++){
      var c=BENCH[i], d=Math.round((total-c.score)*10)/10;
      var ok=total>=c.score;
      var state=ok?('+'+(d>0?d:0)+'점'):(d+'점');
      rows+='<div class="hx-brow"><div class="hx-bname">'+c.name+'<small>'+c.sub+'</small></div><div class="hx-bscore">'+c.score+'점</div><div class="hx-bstate '+(ok?'ok':'no')+'">'+(ok?'도달':'부족')+' '+state+'</div></div>';
    }
    bench.innerHTML=rows;

    if(total<64){
      spBox.hidden=false;
      spMsg.textContent='내 점수 '+total+'점은 2026년 서울 중앙값 64점보다 '+(64-total)+'점 낮습니다.';
    }else{
      spBox.hidden=true;
    }
  }
  [h,f,s,sp].forEach(function(el){ el.addEventListener('change',calc); });
  calc();

  var chips=document.querySelectorAll('[data-gtx]');
  var cards=document.querySelectorAll('#hxGtx .hx-gtx');
  chips.forEach(function(btn){
    btn.addEventListener('click',function(){
      var key=btn.getAttribute('data-gtx');
      chips.forEach(function(b){ b.classList.toggle('is-on', b===btn); });
      cards.forEach(function(c){
        c.hidden = !(key==='all' || c.getAttribute('data-status')===key);
      });
    });
  });
})();
</script>"""
