#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MoneyNote 전기차 보조금·일정 허브 페이지(ev-subsidy.html) 본문.

build.py의 shell() 안에 들어가는 inner HTML과 extra_head(스타일)만 만듭니다.
수치는 2026-12-20 공개 자료 기준이며, 각 섹션에 출처와 기준일을 표기합니다.
"""

import json

# 지자체별 2026년 전기승용 데이터 (무공해차 통합누리집 「지자체별 보조금 현황」 2026-12-15 내려받기 값)
# (지자체명, 시·도, 지방비 만원(더 뉴 아이오닉5 2WD 롱레인지 19인치, 국비 564만원 기준),
#  공고 대수, 출고 대수, 출고잔여 대수, 일부 모델 지방비 0 표시 여부)
REGIONS = [
    ("제주특별자치도", "제주", 389, 4200, 4805, 0, 0),
    ("울산광역시", "울산", 219, 3186, 3859, 0, 0),
    ("광주광역시", "광주", 169, 2606, 2643, 0, 1),
    ("대구광역시", "대구", 169, 5187, 5476, 0, 0),
    ("대전광역시", "대전", 169, 1726, 2345, 0, 1),
    ("부산광역시", "부산", 169, 8629, 8757, 0, 0),
    ("서울특별시", "서울", 169, 19648, 19437, 211, 0),
    ("세종특별자치시", "세종", 169, 1221, 904, 317, 0),
    ("인천광역시", "인천", 169, 9036, 9128, 0, 0),
    ("연천군", "경기", 535, 242, 151, 91, 0),
    ("광명시", "경기", 394, 1050, 805, 245, 0),
    ("여주시", "경기", 388, 441, 447, 0, 0),
    ("양평군", "경기", 376, 462, 462, 0, 0),
    ("안성시", "경기", 338, 689, 691, 0, 0),
    ("동두천시", "경기", 315, 85, 241, 0, 0),
    ("과천시", "경기", 282, 283, 283, 0, 0),
    ("구리시", "경기", 282, 840, 724, 116, 0),
    ("의왕시", "경기", 282, 606, 597, 9, 0),
    ("이천시", "경기", 282, 878, 892, 0, 0),
    ("파주시", "경기", 282, 1640, 1638, 2, 0),
    ("평택시", "경기", 282, 165, 2319, 0, 1),
    ("군포시", "경기", 272, 720, 720, 0, 0),
    ("오산시", "경기", 263, 801, 801, 0, 1),
    ("용인시", "경기", 244, 4242, 4245, 0, 0),
    ("안양시", "경기", 239, 1755, 1756, 0, 0),
    ("수원시", "경기", 235, 4209, 4209, 0, 0),
    ("양주시", "경기", 235, 1445, 1065, 380, 0),
    ("고양시", "경기", 225, 3001, 2995, 6, 0),
    ("김포시", "경기", 225, 1699, 1750, 0, 1),
    ("시흥시", "경기", 225, 783, 783, 0, 0),
    ("안산시", "경기", 225, 1344, 1343, 1, 1),
    ("포천시", "경기", 225, 473, 457, 16, 1),
    ("의정부시", "경기", 206, 909, 921, 0, 0),
    ("가평군", "경기", 188, 203, 208, 0, 1),
    ("화성시", "경기", 188, 4191, 4191, 0, 0),
    ("성남시", "경기", 178, 2824, 2824, 0, 0),
    ("광주시", "경기", 169, 1701, 1286, 415, 1),
    ("남양주시", "경기", 169, 2330, 2523, 0, 0),
    ("부천시", "경기", 169, 727, 727, 0, 1),
    ("하남시", "경기", 169, 1318, 1326, 0, 0),
    ("강릉시", "강원", 282, 740, 753, 0, 0),
    ("고성군", "강원", 282, 86, 79, 7, 0),
    ("동해시", "강원", 282, 362, 245, 117, 0),
    ("삼척시", "강원", 282, 185, 185, 0, 1),
    ("속초시", "강원", 282, 216, 212, 4, 1),
    ("양구군", "강원", 282, 176, 89, 87, 1),
    ("양양군", "강원", 282, 91, 91, 0, 1),
    ("영월군", "강원", 282, 212, 109, 103, 1),
    ("원주시", "강원", 282, 1200, 1375, 0, 0),
    ("인제군", "강원", 282, 166, 115, 51, 1),
    ("정선군", "강원", 282, 150, 138, 12, 0),
    ("철원군", "강원", 282, 116, 116, 0, 1),
    ("춘천시", "강원", 282, 1700, 1160, 540, 0),
    ("태백시", "강원", 282, 264, 171, 93, 1),
    ("평창군", "강원", 282, 130, 107, 23, 1),
    ("홍천군", "강원", 282, 185, 196, 0, 1),
    ("화천군", "강원", 282, 144, 104, 40, 0),
    ("횡성군", "강원", 282, 112, 112, 0, 0),
    ("괴산군", "충북", 564, 162, 106, 56, 0),
    ("단양군", "충북", 564, 158, 158, 0, 0),
    ("보은군", "충북", 564, 140, 145, 0, 1),
    ("영동군", "충북", 564, 184, 180, 4, 1),
    ("옥천군", "충북", 564, 197, 198, 0, 0),
    ("음성군", "충북", 564, 420, 430, 0, 0),
    ("제천시", "충북", 564, 751, 751, 0, 1),
    ("증평군", "충북", 564, 90, 90, 0, 0),
    ("진천군", "충북", 564, 0, 531, 0, 0),
    ("청주시", "충북", 564, 2250, 2779, 0, 0),
    ("충주시", "충북", 564, 1020, 1032, 0, 0),
    ("계룡시", "충남", 583, 257, 258, 0, 0),
    ("공주시", "충남", 583, 195, 352, 0, 0),
    ("금산군", "충남", 583, 215, 201, 14, 0),
    ("논산시", "충남", 583, 256, 284, 0, 0),
    ("당진시", "충남", 583, 721, 774, 0, 1),
    ("보령시", "충남", 583, 300, 276, 24, 1),
    ("부여군", "충남", 583, 300, 197, 103, 0),
    ("서산시", "충남", 583, 580, 580, 0, 0),
    ("서천군", "충남", 583, 146, 135, 11, 0),
    ("아산시", "충남", 583, 1154, 1282, 0, 0),
    ("예산군", "충남", 583, 270, 224, 46, 0),
    ("천안시", "충남", 583, 1056, 1311, 0, 1),
    ("청양군", "충남", 583, 138, 141, 0, 1),
    ("태안군", "충남", 583, 277, 255, 22, 0),
    ("홍성군", "충남", 583, 259, 254, 5, 0),
    ("고창군", "전북", 612, 96, 95, 1, 1),
    ("군산시", "전북", 612, 774, 784, 0, 1),
    ("김제시", "전북", 612, 253, 272, 0, 1),
    ("남원시", "전북", 612, 235, 238, 0, 0),
    ("무주군", "전북", 612, 51, 52, 0, 1),
    ("부안군", "전북", 612, 30, 129, 0, 1),
    ("순창군", "전북", 612, 85, 85, 0, 0),
    ("완주군", "전북", 612, 305, 276, 29, 0),
    ("익산시", "전북", 612, 408, 404, 4, 0),
    ("임실군", "전북", 612, 94, 101, 0, 1),
    ("장수군", "전북", 612, 52, 50, 2, 1),
    ("전주시", "전북", 612, 940, 981, 0, 1),
    ("정읍시", "전북", 612, 388, 397, 0, 1),
    ("진안군", "전북", 612, 91, 93, 0, 1),
    ("보성군", "전남", 846, 20, 123, 0, 1),
    ("완도군", "전남", 846, 96, 94, 2, 0),
    ("강진군", "전남", 752, 80, 81, 0, 0),
    ("담양군", "전남", 752, 75, 125, 0, 0),
    ("장흥군", "전남", 752, 153, 153, 0, 0),
    ("구례군", "전남", 729, 70, 86, 0, 0),
    ("진도군", "전남", 714, 140, 144, 0, 1),
    ("해남군", "전남", 714, 551, 361, 190, 1),
    ("영광군", "전남", 676, 92, 319, 0, 0),
    ("고흥군", "전남", 658, 110, 122, 0, 0),
    ("함평군", "전남", 658, 208, 175, 33, 0),
    ("곡성군", "전남", 564, 89, 91, 0, 1),
    ("신안군", "전남", 564, 120, 129, 0, 1),
    ("장성군", "전남", 564, 238, 238, 0, 0),
    ("화순군", "전남", 564, 115, 115, 0, 0),
    ("영암군", "전남", 545, 120, 94, 26, 0),
    ("나주시", "전남", 394, 280, 389, 0, 0),
    ("목포시", "전남", 394, 201, 182, 19, 0),
    ("무안군", "전남", 394, 340, 239, 101, 0),
    ("순천시", "전남", 394, 494, 494, 0, 0),
    ("여수시", "전남", 394, 950, 1077, 0, 0),
    ("광양시", "전남", 282, 536, 536, 0, 0),
    ("울릉군", "경북", 1065, 144, 142, 2, 0),
    ("경산시", "경북", 580, 750, 750, 0, 1),
    ("경주시", "경북", 580, 1161, 1177, 0, 0),
    ("고령군", "경북", 580, 118, 133, 0, 0),
    ("구미시", "경북", 580, 1300, 1322, 0, 1),
    ("김천시", "경북", 580, 1188, 1187, 1, 0),
    ("문경시", "경북", 580, 302, 287, 15, 1),
    ("봉화군", "경북", 580, 50, 142, 0, 1),
    ("상주시", "경북", 580, 600, 578, 22, 0),
    ("성주군", "경북", 580, 214, 230, 0, 0),
    ("안동시", "경북", 580, 1020, 1036, 0, 0),
    ("영덕군", "경북", 580, 126, 138, 0, 0),
    ("영양군", "경북", 580, 79, 91, 0, 0),
    ("영주시", "경북", 580, 70, 479, 0, 0),
    ("영천시", "경북", 580, 728, 428, 300, 0),
    ("예천군", "경북", 580, 120, 348, 0, 0),
    ("울진군", "경북", 580, 244, 252, 0, 0),
    ("의성군", "경북", 580, 205, 198, 7, 0),
    ("청도군", "경북", 580, 200, 203, 0, 1),
    ("청송군", "경북", 580, 150, 156, 0, 0),
    ("칠곡군", "경북", 580, 293, 293, 0, 0),
    ("포항시", "경북", 580, 1084, 1238, 0, 0),
    ("합천군", "경남", 688, 133, 135, 0, 0),
    ("통영시", "경남", 535, 299, 299, 0, 1),
    ("창녕군", "경남", 392, 206, 153, 53, 0),
    ("거창군", "경남", 348, 60, 135, 0, 0),
    ("밀양시", "경남", 224, 342, 348, 0, 1),
    ("함양군", "경남", 214, 184, 96, 88, 0),
    ("거제시", "경남", 198, 1600, 1060, 540, 0),
    ("사천시", "경남", 198, 375, 382, 0, 1),
    ("고성군", "경남", 170, 214, 148, 66, 0),
    ("김해시", "경남", 170, 2495, 2443, 52, 0),
    ("남해군", "경남", 170, 100, 97, 3, 1),
    ("산청군", "경남", 170, 190, 104, 86, 0),
    ("의령군", "경남", 170, 86, 91, 0, 0),
    ("진주시", "경남", 170, 950, 974, 0, 0),
    ("창원시", "경남", 170, 4300, 4235, 65, 0),
    ("하동군", "경남", 170, 160, 122, 38, 1),
    ("함안군", "경남", 170, 186, 150, 36, 0),
    ("양산시", "경남", 169, 1576, 1667, 0, 1),
]

SIDO_ORDER = ["서울", "부산", "대구", "인천", "광주", "대전", "울산", "세종", "경기", "강원",
              "충북", "충남", "전북", "전남", "경북", "경남", "제주"]

# 2026년 전기승용 모델별 국비·전환지원금 국비 (만원, 무공해차 통합누리집 「지자체별 차종·모델 보조금」 2026-12-15 조회)
MODELS = [
    ("현대", "더 뉴 아이오닉6 2WD 롱레인지 18인치", 570, 100),
    ("현대", "더 뉴 아이오닉5 2WD 롱레인지 19인치", 564, 100),
    ("현대", "더 뉴 아이오닉5 AWD 롱레인지 19인치", 558, 100),
    ("현대", "더 뉴 아이오닉5 2WD 스탠다드 19인치", 483, 97),
    ("현대", "코나 일렉트릭 2WD 롱레인지 17인치", 514, 100),
    ("현대", "코나 일렉트릭 2WD 스탠다드 17인치", 437, 87),
    ("현대", "캐스퍼 일렉트릭 기본형 15인치", 490, 98),
    ("현대", "아이오닉9 항속형 2WD", 274, 55),
    ("현대", "GV60 스탠다드 2WD 19인치", 285, 57),
    ("현대", "ELECTRIFIED G80", 270, 54),
    ("현대", "스타리아 라운지 일렉트릭 7인승", 229, 46),
    ("기아", "더뉴EV6 롱레인지 2WD 19인치", 570, 100),
    ("기아", "EV3 롱레인지 2WD 17인치", 555, 100),
    ("기아", "EV4 롱레인지 2WD 17인치", 555, 100),
    ("기아", "EV5 롱레인지 2WD", 552, 100),
    ("기아", "EV4 스탠다드 2WD 17인치", 512, 100),
    ("기아", "EV3 스탠다드 2WD", 469, 94),
    ("기아", "PV5 패신저 5인승 롱레인지", 458, 92),
    ("기아", "PV5 프라임 롱레인지", 439, 88),
    ("기아", "레이 EV 2WD 14인치 4인승 승용", 457, 91),
    ("기아", "EV9 롱레인지 2WD 19인치", 270, 54),
    ("기아", "EV9 롱레인지 4WD 21인치", 260, 52),
    ("KGM", "토레스 EVX 18인치(2026)", 361, 72),
    ("테슬라", "Model 3 Premium Long Range RWD", 420, 84),
    ("테슬라", "Model Y Premium Long Range", 210, 42),
    ("테슬라", "Model Y Premium RWD", 170, 34),
    ("테슬라", "Model 3 RWD", 168, 34),
    ("BMW·MINI", "MINI Aceman E", 400, 80),
    ("BMW·MINI", "MINI Cooper SE", 396, 79),
    ("BMW·MINI", "iX3 50 xDrive", 285, 57),
    ("BMW·MINI", "i5 eDrive 40", 262, 52),
    ("BMW·MINI", "iX1 eDrive20", 235, 47),
    ("폭스바겐·아우디", "ID.5 Pro", 473, 95),
    ("폭스바겐·아우디", "ID.4 Pro", 432, 86),
    ("폭스바겐·아우디", "Q4 45 e-tron", 206, 41),
    ("볼보", "EX30 Single Motor ER", 247, 49),
    ("볼보", "ES90 Twin Motor", 174, 35),
    ("벤츠", "EQA 250(Facelift)", 190, 38),
    ("폴스타", "Polestar 4 Coupe Rear Motor", 181, 36),
]


def _model_options():
    out = []
    current = None
    for i, (maker, name, guk, conv) in enumerate(MODELS):
        if maker != current:
            if current is not None:
                out.append("</optgroup>")
            out.append('<optgroup label="%s">' % maker)
            current = maker
        selected = " selected" if i == 1 else ""
        out.append('<option value="%d"%s>%s (%d만 원)</option>' % (i, selected, name, guk))
    out.append("</optgroup>")
    return "".join(out)


def head():
    return """<style>
#evx{--ev-ink:#17181c;--ev-ink2:#34383f;--ev-sub:#656a73;--ev-faint:#8d939b;--ev-line:#e6e8eb;--ev-soft:#f6f7f8;--ev-accent:#1d4ed8;--ev-teal:#0b7a6b;--ev-yellow:#ffe45e}
#evx *{box-sizing:border-box}
#evx .ev-hero{padding:38px 0 20px}
#evx .ev-eyebrow{margin:0 0 10px;font-size:12.5px;color:var(--ev-accent);font-weight:700;letter-spacing:.01em}
#evx .ev-hero h1{margin:0 0 14px;font-size:clamp(25px,4.5vw,31px);line-height:1.4;letter-spacing:-.035em;font-weight:800;word-break:keep-all}
#evx .ev-lead{margin:0;font-size:15.5px;line-height:1.78;color:var(--ev-ink2);word-break:keep-all}
#evx .ev-meta{margin:14px 0 0;font-size:12.5px;color:var(--ev-faint)}
#evx .ev-jump{background:linear-gradient(135deg,#0f2027,#203a43);padding:13px 0;margin-bottom:6px}
#evx .ev-jump .wrap{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;line-height:1.6}
#evx .ev-jump a{color:var(--ev-yellow);font-weight:700}
#evx .ev-sec{padding:8px 0 6px;scroll-margin-top:64px}
#evx .ev-sec h2{margin:26px 0 6px;font-size:21px;letter-spacing:-.03em;font-weight:800}
#evx .ev-sec .ev-sub{margin:0 0 10px;font-size:14px;color:var(--ev-sub);line-height:1.7;word-break:keep-all}
#evx .ev-card{background:#fff;border:1px solid var(--ev-line);border-radius:18px;padding:20px 18px;margin:14px 0;box-shadow:0 8px 24px rgba(15,32,39,.06);scroll-margin-top:64px}
#evx .ev-card h3{margin:0 0 4px;font-size:19px;letter-spacing:-.03em}
#evx .ev-tag{display:inline-block;background:#e8efff;color:var(--ev-accent);font-weight:800;border-radius:999px;padding:3px 10px;font-size:12px;margin-bottom:10px}
#evx .ev-form{display:grid;gap:14px;margin-top:12px}
#evx .ev-field label{display:block;font-size:13.5px;font-weight:700;color:var(--ev-ink2);margin-bottom:6px}
#evx select{width:100%;padding:12px 12px;border:2px solid #dfe4e8;border-radius:12px;font-family:inherit;font-size:16px;color:var(--ev-ink);background:#fff}
#evx select:focus{outline:none;border-color:#ffb800}
#evx input[type="search"]{width:100%;padding:12px 12px;border:2px solid #dfe4e8;border-radius:12px;font-family:inherit;font-size:16px;color:var(--ev-ink);background:#fff}
#evx input[type="search"]:focus{outline:none;border-color:#ffb800}
#evx .ev-checks{display:grid;gap:10px;padding:14px;background:var(--ev-soft);border-radius:14px}
#evx .ev-checks label{display:flex;align-items:flex-start;gap:10px;font-size:14px;line-height:1.6;color:var(--ev-ink2);cursor:pointer;word-break:keep-all}
#evx .ev-checks input{margin:4px 0 0;width:18px;height:18px;flex:0 0 auto;accent-color:var(--ev-accent)}
#evx .ev-result{margin-top:18px;background:linear-gradient(135deg,#0f2027,#203a43);color:#fff;border-radius:16px;padding:18px;text-align:center}
#evx .ev-result-label{margin:0 0 4px;font-size:12.5px;color:#b9d4dd;font-weight:600}
#evx .ev-total{font-size:46px;font-weight:900;color:var(--ev-yellow);line-height:1.1;letter-spacing:-.03em}
#evx .ev-total small{font-size:16px;font-weight:700;color:#cfe3ea;letter-spacing:0;margin-left:4px}
#evx .ev-break{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:12px;font-size:12.5px}
#evx .ev-break span{background:rgba(255,255,255,.13);border-radius:999px;padding:4px 10px}
#evx .ev-verdict{margin-top:14px;background:var(--ev-soft);border-radius:14px;padding:14px;font-size:14.5px;line-height:1.72;color:var(--ev-ink2);word-break:keep-all}
#evx .ev-verdict b{color:var(--ev-ink)}
#evx .ev-verdict .warn{color:#b45309;font-weight:700}
#evx .ev-note{font-size:12.5px;color:var(--ev-faint);line-height:1.7;margin:10px 0 0;word-break:keep-all}
#evx .ev-src{margin:8px 0 0;font-size:12px;color:var(--ev-faint);line-height:1.6}
#evx .ev-src a{color:#0b6fa4;text-decoration:underline}
#evx .ev-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:12px 0}
#evx .ev-stat{background:var(--ev-soft);border-radius:14px;padding:12px 14px}
#evx .ev-stat span{display:block;font-size:12px;color:var(--ev-faint);font-weight:700;margin-bottom:4px}
#evx .ev-stat b{font-size:21px;letter-spacing:-.03em;color:var(--ev-ink)}
#evx .ev-stat small{font-size:12px;color:var(--ev-sub);font-weight:600;margin-left:2px}
#evx .ev-callout{background:#eef5fb;border-left:4px solid #2f6fb5;border-radius:0 12px 12px 0;padding:12px 14px;font-size:14px;line-height:1.72;color:#23384d;margin-top:12px;word-break:keep-all}
#evx .ev-callout b{color:#17304a}
#evx .ev-callout.warn{background:#fffaf0;border-left-color:#d99a1a;color:#4a3a12}
#evx .ev-callout.warn b{color:#7a4a00}
#evx .ev-filter{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
#evx .ev-filter .full{grid-column:1/-1}
#evx .ev-tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-top:12px}
#evx .ev-table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.55;min-width:520px}
#evx .ev-table th{background:var(--ev-soft);font-size:12.5px;text-align:left;padding:9px 8px;border-bottom:2px solid var(--ev-line);white-space:nowrap}
#evx .ev-table td{padding:9px 8px;border-bottom:1px solid var(--ev-line);vertical-align:top}
#evx .ev-table td b{white-space:nowrap}
#evx .ev-table small{color:var(--ev-faint)}
#evx .ev-table td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
#evx .ev-table th.num{text-align:right}
#evx .ev-table td .zero{color:#b45309;font-weight:700}
#evx .ev-table td .left{color:var(--ev-teal);font-weight:700}
#evx .ev-steps{margin:10px 0 0;padding:0;list-style:none;counter-reset:evstep}
#evx .ev-steps li{position:relative;padding:0 0 12px 38px;font-size:14px;line-height:1.7;color:var(--ev-ink2);word-break:keep-all}
#evx .ev-steps li::before{counter-increment:evstep;content:counter(evstep);position:absolute;left:0;top:1px;width:26px;height:26px;border-radius:50%;background:var(--ev-accent);color:#fff;font-size:12.5px;font-weight:800;display:flex;align-items:center;justify-content:center}
#evx .ev-steps li b{color:var(--ev-ink)}
#evx .ev-steps li span{display:block;font-size:12.5px;color:var(--ev-sub)}
#evx .ev-links{display:grid;gap:8px;margin-top:8px}
#evx .ev-link{display:block;border:1px solid var(--ev-line);border-radius:12px;padding:11px 13px;font-size:14px;font-weight:700;color:var(--ev-ink);background:#fff}
#evx .ev-link span{display:block;font-size:12.5px;font-weight:500;color:var(--ev-sub);margin-top:2px}
#evx .ev-link:hover{border-color:var(--ev-accent)}
#evx details{border:1px solid var(--ev-line);border-radius:12px;padding:0 14px;margin-top:8px;background:#fff}
#evx details summary{cursor:pointer;font-weight:700;font-size:14.5px;padding:12px 0;list-style:none}
#evx details summary::-webkit-details-marker{display:none}
#evx details summary::before{content:"Q. ";color:var(--ev-accent);font-weight:800}
#evx details p{margin:0 0 12px;font-size:14px;line-height:1.75;color:var(--ev-ink2);word-break:keep-all}
#evx .ev-sources{margin:8px 0 0;padding-left:18px;font-size:12.5px;line-height:1.85;color:var(--ev-sub);word-break:keep-all}
#evx .ev-sources a{color:#0b6fa4;text-decoration:underline}
#evx .ev-tools{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
#evx .ev-tools a{display:inline-block;padding:10px 16px;border-radius:999px;background:var(--ev-ink);color:#fff;font-size:14px;font-weight:700}
#evx .ev-tools a:hover{background:#000}
#evx .ev-btnrow{margin:16px 0 4px;display:flex;flex-wrap:wrap;gap:10px}
@media (max-width:600px){
 #evx .ev-filter{grid-template-columns:1fr}
 #evx .ev-tablewrap{overflow:visible}
 #evx .ev-table{min-width:0;font-size:14px}
 #evx .ev-table thead{display:none}
 #evx .ev-table tbody{display:block}
 #evx .ev-table tr{display:block;padding:12px 14px;margin:0 0 8px;background:var(--ev-soft);border-radius:12px}
 #evx .ev-table tr:last-child{margin-bottom:0}
 #evx .ev-table td{display:flex;gap:10px;padding:2px 0;border:0;font-size:14px;line-height:1.65;text-align:left}
 #evx .ev-table td::before{content:attr(data-label);flex:0 0 76px;color:var(--ev-faint);font-size:12px;font-weight:700;padding-top:3px}
 #evx .ev-table td.num{text-align:left}
}
</style>"""


def inner():
    model_options = _model_options()
    regions_json = json.dumps(REGIONS, ensure_ascii=False)
    models_json = json.dumps(MODELS, ensure_ascii=False)
    sido_json = json.dumps(SIDO_ORDER, ensure_ascii=False)

    return r"""<div id="evx">

<section class="ev-hero">
  <div class="wrap">
    <p class="ev-eyebrow">전기차 보조금 · 지자체 잔여 물량 · 2026·2027 일정</p>
    <h1>내 지역 전기차 보조금 얼마인지,<br>몇 대 남았는지 바로 확인하세요</h1>
    <p class="ev-lead">거주지 시·군·구와 차종을 고르면 2026년 국비·지방비·전환지원금을 합친 예상 보조금이 바로 나옵니다. 2026년 지자체별 공고·출고·잔여 물량과 2027년 예산·일정 가운데 확정된 것, 아직 발표되지 않은 것도 나눠 정리했습니다.</p>
    <p class="ev-meta">공식 자료 기준일 2026년 12월 20일 · 출처 무공해차 통합누리집(기후에너지환경부·한국환경공단), 기후에너지환경부, 지자체 공고</p>
  </div>
</section>

<nav class="ev-jump" aria-label="페이지 바로가기">
  <div class="wrap">
    <a href="#calc">🧮 보조금 계산기</a>
    <a href="#region">📊 지역별 지방비·잔여</a>
    <a href="#schedule">📅 2026·2027 일정</a>
    <a href="#y2027">💰 2027 확정 내용</a>
    <a href="#process">📋 신청 절차</a>
    <a href="#faq">❓ 자주 묻는 질문</a>
    <a href="#sources">📚 출처</a>
  </div>
</nav>

<!-- ① 보조금 계산기 -->
<section class="ev-sec" id="calc">
  <div class="wrap">
    <div class="ev-card">
      <span class="ev-tag">2026년 보조금 계산기</span>
      <h3>거주지와 차종을 고르세요</h3>
      <div class="ev-form">
        <div class="ev-field">
          <label for="evSido">① 거주지 시·도</label>
          <select id="evSido"></select>
        </div>
        <div class="ev-field">
          <label for="evSgg">② 거주지 시·군·구 (차량 등록지 기준)</label>
          <select id="evSgg"></select>
        </div>
        <div class="ev-field">
          <label for="evModel">③ 차종 (2026년 전기승용 국비, 무공해차 통합누리집 등록 모델)</label>
          <select id="evModel">__MODEL_OPTIONS__</select>
        </div>
        <div class="ev-field">
          <label for="evKids">④ 다자녀 가구 (18세 이하 자녀 2명 이상)</label>
          <select id="evKids">
            <option value="0">해당 없음</option>
            <option value="100">2자녀 (+100만 원)</option>
            <option value="200">3자녀 (+200만 원)</option>
            <option value="300">4자녀 이상 (+300만 원)</option>
          </select>
        </div>
        <div class="ev-checks">
          <label><input type="checkbox" id="evConv"> 3년 이상 보유한 내연기관차를 2026년에 팔거나 폐차했습니다 (전환지원금)</label>
          <label><input type="checkbox" id="evYoung"> 청년 생애 첫차입니다 (19~34세 개인, 국비 +20%)</label>
          <label><input type="checkbox" id="evLow"> 차상위 이하 계층입니다 (개인, 국비 +20%)</label>
        </div>
      </div>

      <div class="ev-result" aria-live="polite">
        <p class="ev-result-label">예상 보조금 합계 (국비+지방비+추가지원, 세금 감면 제외)</p>
        <div class="ev-total"><span id="evTotal">733</span><small>만 원</small></div>
        <div class="ev-break" id="evBreak"></div>
      </div>

      <div class="ev-verdict" id="evVerdict"></div>

      <p class="ev-note">국비는 무공해차 통합누리집에 등록된 2026년 모델별 값(2026-12-15 조회)입니다. 지방비는 거주지의 기준 모델(더 뉴 아이오닉5 2WD 롱레인지 19인치, 국비 564만원) 지방비를 국비 비율로 환산한 참고 값입니다. 지침상 지방비는 국비의 30% 이상이고 국비 수준에 비례합니다. 정확한 모델별 지방비는 누리집 「지자체별 차종·모델 보조금」과 거주지 공고에서 확인하세요.</p>
      <p class="ev-note">2026년 세제는 보조금과 별도입니다. 취득세는 최대 140만원 감면(2026년 12월 31일 취득분까지), 전기차 개별소비세는 최대 300만원 감면(2026년 12월 31일 반출분까지)입니다. 2027년에는 개별소비세 한도가 200만원으로 줄고, 취득세는 정부안(70만원)이 국회 심사 중입니다.</p>
    </div>
  </div>
</section>

<!-- ② 2026 지역별 지방비·잔여 -->
<section class="ev-sec" id="region">
  <div class="wrap">
    <h2>📊 2026년 지자체별 지방비와 남은 물량</h2>
    <p class="ev-sub">지방비는 더 뉴 아이오닉5 2WD 롱레인지 19인치(국비 564만원) 기준이고, 물량은 전기승용 전체(민간 구매) 기준입니다. 2026년 12월 20일 현재 대부분 지역은 접수가 끝났습니다.</p>

    <div class="ev-stats" aria-label="2026년 전국 전기승용 보조금 현황 요약">
      <div class="ev-stat"><span>전국 공고</span><b>147,580<small>대</small></b></div>
      <div class="ev-stat"><span>접수</span><b>159,207<small>대</small></b></div>
      <div class="ev-stat"><span>출고</span><b>151,755<small>대</small></b></div>
      <div class="ev-stat"><span>출고잔여</span><b>4,863<small>대</small></b></div>
    </div>
    <p class="ev-src">전국 합계는 무공해차 통합누리집 「지자체별 보조금 현황」을 2026-12-20 14:17에 수집한 값(ev.io.kr 집계)입니다. 같은 시각 159건 가운데 출고잔여가 0인 곳은 103곳이었습니다. 수치는 계속 바뀝니다.</p>

    <div class="ev-callout warn">
      <b>잔여 대수가 남아 있다고 지금 신청할 수 있는 것은 아닙니다.</b><br>
      누리집의 출고잔여는 공고 대수에서 출고 대수를 뺀 값입니다. 서울은 210대가 남아 있지만 신청마감이 2026년 11월 11일 14시로 표시돼 있고, 누리집 비고에는 이미 접수돼 자격 심사 중인 건을 예산 범위에서 선정하겠다고 적혀 있습니다. 출고잔여 상위 8곳(거제시·춘천시 각 540대, 경기 광주시 415대, 양주시 363대, 세종시 317대, 영천시 300대, 광명시 245대, 서울 210대)도 모두 접수 종료 또는 마감 상태입니다. 누리집의 ‘신청마감’ 표시와 지자체 공고를 함께 봐야 합니다.
    </div>

    <div class="ev-card">
      <span class="ev-tag">지역 조회</span>
      <h3>우리 시·군·구 지방비와 출고잔여 찾기</h3>
      <div class="ev-filter">
        <select id="evRegionSido" aria-label="시·도 선택"></select>
        <input id="evRegionQ" type="search" inputmode="search" placeholder="시·군·구 이름 검색" aria-label="지자체 이름 검색">
      </div>
      <p class="ev-note" id="evRegionSummary"></p>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>지역</th><th class="num">지방비</th><th class="num">국비+지방비</th><th class="num">공고</th><th class="num">출고</th><th class="num">출고잔여</th><th>비고</th></tr></thead>
          <tbody id="evRegionBody"></tbody>
        </table>
      </div>
      <p class="ev-note">단위: 지방비·국비+지방비 = 만원(더 뉴 아이오닉5 2WD 롱레인지 19인치, 국비 564만원 기준) · 공고·출고·출고잔여 = 대(전기승용 전체, 민간 구매) · 기준일 2026-12-15, 무공해차 통합누리집 「지자체별 보조금 현황」·「지자체별 차종·모델 보조금」 내려받기 값. †는 누리집 목록에서 일부 모델(수입차와 EV5 스탠다드·PV5 등)의 지방비가 0으로 표시된 곳입니다. 해당 모델을 볼 때는 공고를 꼭 확인하세요.</p>
      <p class="ev-src">공식 조회: <a href="https://ev.or.kr/nportal/buySupprt/initSubsidyPaymentCheckAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 지자체별 보조금 현황</a> · <a href="https://ev.or.kr/nportal/buySupprt/initPsLocalCarPirceAction.do" target="_blank" rel="noopener">지자체별 차종·모델 보조금</a></p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">광역시·도 마감 현황</span>
      <h3>2026년 광역시·도 마지막 공고와 신청 마감</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>지역</th><th>마지막 공고</th><th>접수기간</th><th>신청 마감 표시</th><th class="num">공고</th><th class="num">출고</th><th class="num">출고잔여</th></tr></thead>
          <tbody>
            <tr><td data-label="지역"><b>서울</b></td><td data-label="공고">추경2차</td><td data-label="접수기간">09-17 10:00~11-11 13:45</td><td data-label="마감">2026.11.11 14:00 마감</td><td data-label="공고" class="num">19,648</td><td data-label="출고" class="num">19,438</td><td data-label="잔여" class="num">210</td></tr>
            <tr><td data-label="지역"><b>부산</b></td><td data-label="공고">추경3차</td><td data-label="접수기간">10-14 10:00~10-23 16:13</td><td data-label="마감">2026.10.23 16:13 마감</td><td data-label="공고" class="num">8,629</td><td data-label="출고" class="num">8,757</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>대구</b></td><td data-label="공고">추경3차</td><td data-label="접수기간">10-01 09:00~12-11 17:00</td><td data-label="마감">2026.12.11 17:00 마감</td><td data-label="공고" class="num">5,187</td><td data-label="출고" class="num">5,476</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>인천</b></td><td data-label="공고">추경1차</td><td data-label="접수기간">09-22 10:00~11-30 18:00</td><td data-label="마감">2026.12.02 18:00 마감</td><td data-label="공고" class="num">9,036</td><td data-label="출고" class="num">9,128</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>광주</b></td><td data-label="공고">추경2차</td><td data-label="접수기간">08-20 10:00~12-04 18:00</td><td data-label="마감">2026.08.20 13:46 마감</td><td data-label="공고" class="num">2,606</td><td data-label="출고" class="num">2,643</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>대전</b></td><td data-label="공고">추경1차</td><td data-label="접수기간">07-07 10:00~07-07 18:00</td><td data-label="마감">마감</td><td data-label="공고" class="num">1,726</td><td data-label="출고" class="num">2,345</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>울산</b></td><td data-label="공고">추경2차</td><td data-label="접수기간">09-18 11:00~09-18 11:02</td><td data-label="마감">마감</td><td data-label="공고" class="num">3,186</td><td data-label="출고" class="num">3,859</td><td data-label="잔여" class="num">0</td></tr>
            <tr><td data-label="지역"><b>세종</b></td><td data-label="공고">추경2차</td><td data-label="접수기간">08-20 14:00~08-25 11:17</td><td data-label="마감">마감</td><td data-label="공고" class="num">1,221</td><td data-label="출고" class="num">904</td><td data-label="잔여" class="num">317</td></tr>
            <tr><td data-label="지역"><b>제주</b></td><td data-label="공고">추경1차</td><td data-label="접수기간">08-06 14:00~09-30 18:00</td><td data-label="마감">2026.08.12 14:52 마감</td><td data-label="공고" class="num">4,200</td><td data-label="출고" class="num">4,805</td><td data-label="잔여" class="num">0</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">2026년 접수기간과 신청 마감 표시는 모두 2026년 날짜입니다. 서울·부산·대구는 2026-12-20 누리집 조회값, 나머지 광역시·도는 2026-12-15 내려받기 값입니다. 광주·대전·울산·세종·제주는 접수기간이 남아 있어도 물량이 먼저 소진돼 마감으로 표시돼 있습니다.</p>
      <p class="ev-src">출처: <a href="https://ev.or.kr/nportal/buySupprt/initSubsidyPaymentCheckAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 지자체별 보조금 현황</a> (2026-12-20 조회) · 카카카 「2026 지자체별 전기차 보조금 현황」 2026-12-15 정리</p>
    </div>
  </div>
</section>

<!-- ③ 2026·2027 일정 -->
<section class="ev-sec" id="schedule">
  <div class="wrap">
    <h2>📅 2026년·2027년 공고·신청 일정과 마감 흐름</h2>
    <p class="ev-sub">2026년은 지침이 1월 13일에 확정되고 1월 22일부터 첫 접수가 열렸습니다. 2027년은 예산만 확정됐고 지침과 지자체 공고는 아직 나오지 않았습니다(2026-12-20 기준).</p>

    <div class="ev-card">
      <span class="ev-tag">2026년 실제 흐름</span>
      <h3>개편안 발표부터 연말 마감까지</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>시점</th><th>무슨 일이 있었나</th></tr></thead>
          <tbody>
            <tr><td data-label="시점"><b>2026.01.01</b></td><td data-label="내용">기후에너지환경부, 2026년 전기차 구매보조금 개편안 발표</td></tr>
            <tr><td data-label="시점"><b>2026.01.02</b></td><td data-label="내용">보조금 지침(안) 공개, 1월 10일까지 의견 수렴</td></tr>
            <tr><td data-label="시점"><b>2026.01.13</b></td><td data-label="내용">「2026년 전기자동차 보급사업 보조금 업무처리지침」 확정. 차종별 국비를 같은 날 누리집에 공개</td></tr>
            <tr><td data-label="시점"><b>2026.01.14~02.23</b></td><td data-label="내용">지자체 공고 등록. 지침 통보일부터 3주 이내 공고 규정에 따라 2월 3일까지 161건 가운데 124건(77%)이 올라옴</td></tr>
            <tr><td data-label="시점"><b>2026.01.22</b></td><td data-label="내용">전기승용 접수 첫 시작 (경기 연천군·충북 진천군·전남 곡성군)</td></tr>
            <tr><td data-label="시점"><b>2026.01.26</b></td><td data-label="내용">서울 본공고 접수 시작 (1월 20일 공고)</td></tr>
            <tr><td data-label="시점"><b>2026.01.28</b></td><td data-label="내용">부산·대전 접수 시작 (1월 27일 공고)</td></tr>
            <tr><td data-label="시점"><b>2026.02.02</b></td><td data-label="내용">대구 접수 시작 (1월 29일 공고)</td></tr>
            <tr><td data-label="시점"><b>2026.02.05</b></td><td data-label="내용">155개 지자체 접수 시작일 중앙값</td></tr>
            <tr><td data-label="시점"><b>2026.02.10</b></td><td data-label="내용">제주 접수 시작 (2월 9일 공고)</td></tr>
            <tr><td data-label="시점"><b>2026.06.22</b></td><td data-label="내용">서울 본공고 접수기간 종료 (상반기)</td></tr>
            <tr><td data-label="시점"><b>2026.07~11</b></td><td data-label="내용">지자체별 추경 공고. 서울은 추경1차 7.27~8.7, 추경2차 9.17~11.11 13:45 접수</td></tr>
            <tr><td data-label="시점"><b>2026.11.11</b></td><td data-label="내용">서울 신청 마감(14:00). 본공고·추경 합산 공고 19,648대, 출고 19,438대</td></tr>
            <tr><td data-label="시점"><b>2026.12.02</b></td><td data-label="내용">국회 본회의, 2027년 예산 확정 (전기차 보급 2조 1,403억원·43만 대)</td></tr>
            <tr><td data-label="시점"><b>2026.12.04</b></td><td data-label="내용">누리집 공지: 2026년 전기자동차(한국환경공단 신청분) 국고보조금 신청 접수 마감</td></tr>
            <tr><td data-label="시점"><b>2026.12.15</b></td><td data-label="내용">160개 지자체 가운데 102곳 출고잔여 0</td></tr>
            <tr><td data-label="시점"><b>2026.12.20</b></td><td data-label="내용">전국 공고 147,580대·접수 159,207대·출고 151,755대·출고잔여 4,863대 (14:17 수집값)</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-src">출처: 기후에너지환경부 2026-01-01·01-13 보도자료, 무공해차 통합누리집 공지사항(2026-12-04), 같은 누리집 「지자체별 보조금 현황」, 카카카 2026-12-02·12-15 정리, ev.io.kr 2026-12-20 14:17 집계</p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">2026년 접수 시작 분포</span>
      <h3>본공고 접수가 언제 열렸나 (155개 지자체)</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>누리집 표기 접수 시작</th><th class="num">지자체 수</th><th class="num">누적</th></tr></thead>
          <tbody>
            <tr><td data-label="시기"><b>1월</b></td><td data-label="수" class="num">30곳</td><td data-label="누적" class="num">19%</td></tr>
            <tr><td data-label="시기"><b>2월 1~7일</b></td><td data-label="수" class="num">54곳</td><td data-label="누적" class="num">54%</td></tr>
            <tr><td data-label="시기"><b>2월 8일 이후</b></td><td data-label="수" class="num">45곳</td><td data-label="누적" class="num">83%</td></tr>
            <tr><td data-label="시기"><b>3월 이후로 표기</b></td><td data-label="수" class="num">26곳</td><td data-label="누적" class="num">100%</td></tr>
            <tr><td data-label="시기"><b>합계</b></td><td data-label="수" class="num">155곳</td><td data-label="누적" class="num">-</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">누리집에 표기된 2026년 전기승용 접수기간의 시작값을 묶은 것입니다. 3월 이후로 표기된 26곳은 그 날짜가 그 지역의 첫 공고일인지 이 자료만으로는 알 수 없어 표기값 그대로 적었습니다.</p>
      <p class="ev-src">출처: 무공해차 통합누리집 지급현황 표기값을 정리한 ev.bbrrdream.com 「2027 전기차 보조금 공고 일정」 (2026-12-15 수집)</p>
    </div>

    <div class="ev-callout">
      <b>2026년 하반기는 추경 싸움이었습니다.</b><br>
      상반기 본공고 물량이 소진된 뒤 지자체가 추가경정(추경)으로 물량을 다시 열었습니다. 2026년 공고 159건 가운데 144건이 추경을 한 번 이상 냈고, 16건은 추경 3차까지 갔습니다. 추경은 예고 없이 올라오고 며칠 만에 마감되는 경우가 많았습니다. 울산 추경2차는 누리집 표기 접수기간이 9월 18일 11:00~11:02로 2분이었고, 부산 추경1차는 5월 27일 11:00~12:09로 1시간 남짓이었습니다. 12월 20일 현재 남은 접수 창구는 거의 없습니다.
    </div>

    <div class="ev-card">
      <span class="ev-tag">2027년 일정</span>
      <h3>지자체가 직접 안내한 2027년 공고 시기</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>지자체</th><th>2027년 안내 내용</th><th>출처</th></tr></thead>
          <tbody>
            <tr><td data-label="지자체"><b>충남 천안시</b></td><td data-label="내용">2027년 전기자동차 보급사업은 2027년 2~3월 중 시행 예정. 세부 접수 일정과 지원 물량은 확정되는 대로 무공해차 통합누리집과 천안시청 누리집에 공고</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>전북 군산시</b></td><td data-label="내용">2027년 사업은 2~3월 중 공고 예정</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>전북 순창군</b></td><td data-label="내용">2027년도 보조사업은 기후부 업무 지침이 시달되는 2~3월 중 예정</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>경북 예천군</b></td><td data-label="내용">2027년 보급사업은 2027년 1월 말~2월 중 시행 예정. 지침 시달과 보조금 산정 절차에 따라 일정은 바뀔 수 있음</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>경남 진주시</b></td><td data-label="내용">2026년 추가 공고 계획은 없고, 내년 1월 초에 문의</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>경남 양산시</b></td><td data-label="내용">2026년 연내 추가 공고는 없고, 2027년 2월경 내년 사업 공고</td><td data-label="출처">누리집 지급현황 비고</td></tr>
            <tr><td data-label="지자체"><b>경기 고양시</b></td><td data-label="내용">2027년 전기·수소차 등 6,105대(전기승용 5,407대) 보급 계획, 2027년 1~2월 중 시작</td><td data-label="출처">고양시 2026-12-16 보도자료·카카카 정리</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">2026-12-20 현재 무공해차 통합누리집에는 지자체의 2027년 전기차 보조금 공고가 올라와 있지 않습니다. 위 일정은 지자체가 안내문에 적어 둔 예정 시기이고, 확정된 접수일이 아닙니다.</p>
      <p class="ev-src">출처: 무공해차 통합누리집 「지자체별 보조금 현황」 비고 · <a href="https://cacacar.com/blog/goyang-2027-ev-h2-6105-units-plan" target="_blank" rel="noopener">카카카 2026-12-19 고양시 2027년 보급 계획</a> · <a href="https://ev.bbrrdream.com/schedule_2027.html" target="_blank" rel="noopener">ev.bbrrdream.com 2027 공고 일정</a></p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">2027년 예상 흐름</span>
      <h3>전년 실측으로 본 2027년 일정(확정 아님)</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>시점(예상)</th><th>할 일</th><th>2026년 실제</th></tr></thead>
          <tbody>
            <tr><td data-label="시점"><b>2027년 1월 초~중순</b></td><td data-label="할 일">2027년 보조금 업무처리지침 확정</td><td data-label="2026년">2026.01.13 (2025년 01.15, 2024년 02.20)</td></tr>
            <tr><td data-label="시점"><b>지침 통보 후 3주 이내</b></td><td data-label="할 일">지자체 보급사업 공고</td><td data-label="2026년">01.14~02.23, 02.03까지 77% 등록</td></tr>
            <tr><td data-label="시점"><b>2027년 1월 말~2월 초</b></td><td data-label="할 일">첫 접수 시작</td><td data-label="2026년">01.22 최초, 시작일 중앙값 02.05</td></tr>
            <tr><td data-label="시점"><b>2027년 2월 초~중순</b></td><td data-label="할 일">절반 넘는 지역 접수 시작</td><td data-label="2026년">02.07까지 155곳 가운데 84곳(54%)</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">위 표는 2026년 실제 일정에 맞춘 예상이고 2027년 확정 날짜가 아닙니다. 2026년 지침에는 지자체가 지침 통보일부터 3주 이내에 공고하도록 정했지만 2027년 지침에 같은 규정이 들어갈지는 아직 알 수 없습니다. 2027년 설 연휴가 2월 초에 걸려 있어 지자체 접수와 차량 등록이 늦어질 수 있습니다.</p>
      <p class="ev-src">출처: 기후에너지환경부 2026-01-01·01-13 보도자료, 카카카 2026-12-02 「2027년 지침 타임라인」, ev.bbrrdream.com 2027 공고 일정</p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">출고·접수 마감 규칙</span>
      <h3>선정 뒤 2개월 안에 출고, 기준일은 계약일이 아닙니다</h3>
      <ul class="ev-steps">
        <li><b>접수</b><span>지자체 공고에서 정한 기간에 맞춰 구매자가 아니라 제조·수입사(대리점)가 구매 지원신청서를 대신 접수합니다.</span></li>
        <li><b>선정 통보</b><span>전기승용·전기화물은 지자체가 접수 후 7일 이내 통보합니다. 선정 방법은 출고·등록순, 추첨, 접수순 등 차종·지자체마다 다릅니다.</span></li>
        <li><b>출고·등록</b><span>선정일부터 2개월 안에 출고(차량대금 납부와 세금계산서 발급)돼야 합니다. 기한을 넘기면 선정이 취소되거나 대기자로 바뀝니다.</span></li>
        <li><b>지급 신청</b><span>출고·등록 후 10일 이내에 제조·수입사가 지자체에 보조금 지급을 신청하고, 서류가 갖춰지면 14일 이내에 지급하는 것이 원칙입니다.</span></li>
        <li><b>연말 기준일</b><span>전기차 개별소비세 감면은 제조장 반출일, 취득세 감면은 취득일이 기준입니다. 계약일이 아닙니다. 2026년 12월 31일 반출·취득분까지 2026년 기준이 적용됩니다.</span></li>
      </ul>
      <p class="ev-src">출처: <a href="https://ev.or.kr/nportal/buySupprt/initSubsiGuideAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 보조금 지원 대상 및 신청절차</a> · 2026년 보조금 업무처리지침(2026-06-23 개정) · 조세특례제한법·지방세특례제한법</p>
    </div>
  </div>
</section>

<!-- ④ 2027 확정 내용 -->
<section class="ev-sec" id="y2027">
  <div class="wrap">
    <h2>💰 2027년 확정된 것과 아직 안 나온 것</h2>
    <p class="ev-sub">2027년 예산과 세제 일부는 국회를 통과했습니다. 차종별 국비 단가와 지방비는 2027년 지침과 지자체 공고가 나와야 정해집니다.</p>

    <div class="ev-card">
      <span class="ev-tag">2026년 vs 2027년</span>
      <h3>숫자로 보는 달라지는 것</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>항목</th><th>2026년</th><th>2027년</th><th>상태</th></tr></thead>
          <tbody>
            <tr><td data-label="항목"><b>전기차 보급 예산</b></td><td data-label="2026년">1조 7,614억 원</td><td data-label="2027년">2조 1,403억 원</td><td data-label="상태">확정 (2026.12.02 국회)</td></tr>
            <tr><td data-label="항목"><b>재정지원 물량</b></td><td data-label="2026년">30만 대</td><td data-label="2027년">43만 대</td><td data-label="상태">확정</td></tr>
            <tr><td data-label="항목"><b>전기이륜차 단가</b></td><td data-label="2026년">80만 원</td><td data-label="2027년">115만 원</td><td data-label="상태">확정</td></tr>
            <tr><td data-label="항목"><b>전기승용 국비 단가</b></td><td data-label="2026년">중·대형 최대 580만 원, 소형 최대 530만 원</td><td data-label="2027년">지침 미발표</td><td data-label="상태">미정</td></tr>
            <tr><td data-label="항목"><b>승용 전액지원 가격기준</b></td><td data-label="2026년">기본가격 5,300만 원 미만</td><td data-label="2027년">5,000만 원 미만</td><td data-label="상태">예고 (2026년 지침 각주·기후부 2026-01-01)</td></tr>
            <tr><td data-label="항목"><b>승용 50% 지원 기준</b></td><td data-label="2026년">5,300만~8,500만 원 미만</td><td data-label="2027년">5,000만~8,000만 원 미만</td><td data-label="상태">예고</td></tr>
            <tr><td data-label="항목"><b>전기차 개별소비세</b></td><td data-label="2026년">최대 300만 원</td><td data-label="2027년">최대 200만 원 (2028년 100만 원)</td><td data-label="상태">확정 (2026.12.02 국회, 반출분 기준)</td></tr>
            <tr><td data-label="항목"><b>하이브리드 개별소비세</b></td><td data-label="2026년">최대 70만 원</td><td data-label="2027년">감면 종료</td><td data-label="상태">확정 (2026.12.31 반출분까지)</td></tr>
            <tr><td data-label="항목"><b>전기차 취득세</b></td><td data-label="2026년">최대 140만 원</td><td data-label="2027년">정부안 70만 원 (2029년까지)</td><td data-label="상태">국회 심사 중 (2026.12.18 기준). 미통과 시 0원</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">2027년 취득세 70만 원은 국회를 통과한 법이 아니라 정부가 낸 지방세특례제한법 개정안(의안 2221925)의 숫자입니다. 2026-12-18 기준 행정안전위원회 심사 단계이고, 연내 통과하지 못하면 현행 조문대로 2027년 1월 1일 이후 취득분에는 감면이 없습니다. 개별소비세 감면은 조세특례제한법 개정안(대안, 의안 2223419)이 2026-12-02 본회의를 통과해 공포를 기다리고 있습니다.</p>
      <p class="ev-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977139" target="_blank" rel="noopener">기후에너지환경부 2027년 예산 확정 보도자료(2026-12-03)</a> · <a href="https://www.yna.co.kr/view/AKR20261203043500530" target="_blank" rel="noopener">연합뉴스 2026-12-03</a> · 국회 의안정보시스템(의안 2223419·2221925) · 국가법령정보센터 지방세특례제한법 제66조</p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">2027년 제도 변화</span>
      <h3>예산 밖에 정해진 것, 예고만 된 것</h3>
      <ul class="ev-steps">
        <li><b>배터리 리스제 시범</b><span>2027년 1월부터 2년 동안 국산 전기차 2,000대를 대상으로 배터리 구독 서비스 실증 특례를 시작합니다. 차량 초기 구매비용을 약 40% 낮추는 것이 목표입니다.</span></li>
        <li><b>전환지원금 확대</b><span>그동안 개인에게만 주던 내연차 전환지원금을 택시·렌트 등 운수사업자까지 넓힙니다. 3년 이상 경과한 내연차를 바꾸고 전기차를 사면 최대 100만 원을 추가 지원합니다.</span></li>
        <li><b>지역 우대</b><span>재생에너지 생산이 많은 지역에 구매 보조금을 우대하는 방안을 추진합니다. 차등 폭과 적용 기준은 아직 발표되지 않았습니다.</span></li>
        <li><b>보조금 개편방안</b><span>보급사업 사업자 평가를 강화하는 전기차 구매 보조금 개편방안은 2027년 상반기 중에 마련한다고 밝혔습니다.</span></li>
      </ul>
      <p class="ev-src">출처: <a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977008" target="_blank" rel="noopener">관계부처 합동 「전기차 산업 경쟁력 강화방안」(정책브리핑 2026-12-02)</a> · <a href="https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791860" target="_blank" rel="noopener">재정경제부 보도자료(2026-12-02)</a></p>
    </div>

    <div class="ev-callout">
      <b>2027년에 차를 받을 계획이라면</b><br>
      2026년 12월 31일 반출·취득분까지는 개별소비세 300만 원, 취득세 140만 원 감면이 적용됩니다. 2027년에는 개별소비세가 200만 원으로 줄고, 취득세는 개정안 처리 결과에 따라 70만 원 또는 0원입니다. 2026년 12월 20일 기준으로는 2026년 지자체 물량이 사실상 마감된 곳이 대부분이라, 새 구매는 2027년 지침과 거주지 공고가 나온 뒤 조건으로 보는 것이 정확합니다.
    </div>
  </div>
</section>

<!-- ⑤ 신청 절차 -->
<section class="ev-sec" id="process">
  <div class="wrap">
    <h2>📋 2026년 신청 절차와 지원 기준</h2>
    <p class="ev-sub">아래는 무공해차 통합누리집이 안내하는 2026년 기준 개인 신청 절차와 지원 대상입니다. 2027년 절차가 같을지는 새 지침에서 다시 확인해야 합니다.</p>

    <div class="ev-card">
      <span class="ev-tag">신청 절차</span>
      <h3>공고부터 지급까지 7단계</h3>
      <ul class="ev-steps">
        <li><b>보급사업 공고</b><span>지방자치단체가 공고합니다. 법인·개인사업자는 한국환경공단 공고를 봅니다(택시법인, 전기승용·화물 1대만 사는 법인·개인사업자 등은 지자체).</span></li>
        <li><b>전기자동차 구매계약</b><span>구매자가 제조·수입사(대리점)와 계약합니다. 계약서에 출고 예정일이 들어갑니다.</span></li>
        <li><b>구매 지원신청서 접수</b><span>구매자 또는 제조·수입사가 지자체에 냅니다. 신청서 작성과 제출은 제조·수입사가 대행할 수 있습니다.</span></li>
        <li><b>지원 대상자 선정·통보</b><span>전기승용·전기화물은 지자체가 선정해 접수 후 7일 이내 통보하고, 전기승합은 기후에너지환경부가 선정해 지자체가 통보합니다.</span></li>
        <li><b>차량 출고 및 등록</b><span>선정 후 2개월 이내가 원칙입니다.</span></li>
        <li><b>구매보조금 신청 접수</b><span>제조·수입사가 출고·등록 후 10일 이내 지자체에 신청합니다.</span></li>
        <li><b>보조금 지급</b><span>지자체가 제조·수입사에 국비+지방비를 서류 제출 완료 후 14일 이내에 지급하는 것이 원칙입니다.</span></li>
      </ul>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>구분</th><th>개인</th><th>법인·개인사업자</th></tr></thead>
          <tbody>
            <tr><td data-label="구분"><b>보급사업 공고</b></td><td data-label="개인">지방자치단체</td><td data-label="법인">한국환경공단</td></tr>
            <tr><td data-label="구분"><b>신청서 접수</b></td><td data-label="개인">구매자 또는 제조수입사 → 지자체</td><td data-label="법인">구매자 또는 제조수입사 → 한국환경공단</td></tr>
            <tr><td data-label="구분"><b>대상자 선정</b></td><td data-label="개인">승용·화물은 지자체, 승합은 기후부 선정·지자체 통보</td><td data-label="법인">기후부 선정·한국환경공단 통보</td></tr>
            <tr><td data-label="구분"><b>지급 신청</b></td><td data-label="개인">출고·등록 후 10일 이내, 제조수입사 → 지자체</td><td data-label="법인">출고·등록 후 10일 이내, 제조수입사 → 한국환경공단</td></tr>
            <tr><td data-label="구분"><b>지급</b></td><td data-label="개인">지자체 → 제조수입사, 국비+지방비</td><td data-label="법인">한국환경공단 → 제조수입사, 국비</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-src">출처: <a href="https://ev.or.kr/nportal/buySupprt/initSubsiGuideAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 보조금 지원 대상 및 신청절차</a></p>
    </div>

    <div class="ev-card">
      <span class="ev-tag">지원 대상과 금액</span>
      <h3>2026년 차종별 국비 기본 상한</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>차종</th><th>국비 기본 상한</th><th>비고</th></tr></thead>
          <tbody>
            <tr><td data-label="차종"><b>전기승용 중·대형</b></td><td data-label="국비">580만 원</td><td data-label="비고">기본가격 5,300만 원 미만 전액, 5,300만~8,500만 원 미만 50%, 8,500만 원 이상 미지원</td></tr>
            <tr><td data-label="차종"><b>전기승용 소형</b></td><td data-label="국비">530만 원</td><td data-label="비고">같은 가격 기준 적용</td></tr>
            <tr><td data-label="차종"><b>전기승용 초소형</b></td><td data-label="국비">200만 원</td><td data-label="비고">정액</td></tr>
            <tr><td data-label="차종"><b>수소승용</b></td><td data-label="국비">2,250만 원</td><td data-label="비고">정액</td></tr>
            <tr><td data-label="차종"><b>전기화물 대형</b></td><td data-label="국비">6,000만 원</td><td data-label="비고">가격 기준 없음</td></tr>
            <tr><td data-label="차종"><b>전기화물 중형</b></td><td data-label="국비">4,000만 원</td><td data-label="비고">기본가격 8,500만 원 미만</td></tr>
            <tr><td data-label="차종"><b>전기화물 소형</b></td><td data-label="국비">1,050만 원</td><td data-label="비고">기본가격 8,500만 원 미만</td></tr>
            <tr><td data-label="차종"><b>전기화물 경형</b></td><td data-label="국비">770만 원</td><td data-label="비고">기본가격 8,500만 원 미만</td></tr>
            <tr><td data-label="차종"><b>전기화물 초소형</b></td><td data-label="국비">380만 원</td><td data-label="비고">정액</td></tr>
            <tr><td data-label="차종"><b>전기승합 대형·중형·소형</b></td><td data-label="국비">7,000만 / 5,000만 / 1,500만 원</td><td data-label="비고">어린이통학용은 1억 1,500만 / 8,500만 / 3,000만 원</td></tr>
            <tr><td data-label="차종"><b>전기이륜차</b></td><td data-label="국비">일반형 소형 115만 원</td><td data-label="비고">경형 70만, 중형 135만, 대형 150만, 기타형 135만, 화물운반용 150만 원</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">국비 기본 상한은 차량 성능 등에 따라 산출되는 기본 국비의 최대액이고, 차량별 금액은 이보다 적을 수 있습니다. 지방비는 지자체별로 다르고 국비의 30% 이상·국비 수준에 비례해 편성합니다. 지원 대상은 중앙행정기관을 뺀 개인·법인·개인사업자·공공기관·지방자치단체·지방공기업 등이 보조금 지원 대상 차량을 신규 구매해 국내에 신규 등록하는 경우입니다. 등록말소 이력이 있는 차량 등은 제외됩니다. 거주 요건은 지자체 공고에서 정하며 거주기간 3개월 이내, 구매지원 신청서 접수일 기준입니다.</p>

      <h3 style="margin-top:18px">구매자별 추가 지원금 (2026년)</h3>
      <div class="ev-tablewrap">
        <table class="ev-table">
          <thead><tr><th>대상</th><th>차종</th><th>추가 지원</th><th>조건</th></tr></thead>
          <tbody>
            <tr><td data-label="대상"><b>청년 생애 첫차</b></td><td data-label="차종">전기승용</td><td data-label="지원">국비 +20%</td><td data-label="조건">19~34세 개인</td></tr>
            <tr><td data-label="대상"><b>차상위 이하 계층</b></td><td data-label="차종">전기승용</td><td data-label="지원">국비 +20%</td><td data-label="조건">개인</td></tr>
            <tr><td data-label="대상"><b>차상위·소상공인</b></td><td data-label="차종">전기화물 소형·경형·초소형</td><td data-label="지원">국비 +30%</td><td data-label="조건">차상위는 개인</td></tr>
            <tr><td data-label="대상"><b>다자녀 가구</b></td><td data-label="차종">전기승용 중·대형·소형</td><td data-label="지원">2자녀 100만·3자녀 200만·4자녀 이상 300만 원</td><td data-label="조건">18세 이하 자녀 2명 이상, 비율 지원 뒤 마지막에 더함</td></tr>
            <tr><td data-label="대상"><b>전기택시</b></td><td data-label="차종">전기승용 중·대형·소형</td><td data-label="지원">+250만 원</td><td data-label="조건">택시사업자면허 소지자, 택시법인은 중소기업만</td></tr>
            <tr><td data-label="대상"><b>농업인</b></td><td data-label="차종">전기화물 소형·경형·초소형</td><td data-label="지원">국비 +10%</td><td data-label="조건">농업인 확인서 또는 농업경영체 등록확인서</td></tr>
            <tr><td data-label="대상"><b>택배용 차량</b></td><td data-label="차종">전기화물 소형·경형·초소형</td><td data-label="지원">국비 +10%</td><td data-label="조건">화물자동차 운송사업 허가증</td></tr>
            <tr><td data-label="대상"><b>전환지원금</b></td><td data-label="차종">전기승용, 전기화물 소형·경형</td><td data-label="지원">국비 100만 원 이내</td><td data-label="조건">개인, 최초 등록 3년 경과·3년 이상 보유 내연기관차(하이브리드 제외)를 2026.01.01 이후 판매·폐차. 가족 간 제외. 국비가 승용 500만·화물 850만(경형 650만) 원 미만이면 비례 감액</td></tr>
            <tr><td data-label="대상"><b>노후 전기차 폐차 후 재구매</b></td><td data-label="차종">전기승용 중·대형·소형</td><td data-label="지원">+20만 원</td><td data-label="조건">BMS 안전기능 업데이트 불가 차량, 2026.12.31까지</td></tr>
            <tr><td data-label="대상"><b>리스·렌탈 사업 목적</b></td><td data-label="차종">전기승용 중·대형·소형</td><td data-label="지원">국비 180만 원 이내</td><td data-label="조건">법인·개인사업자, 차종별 국비 수준에 비례</td></tr>
          </tbody>
        </table>
      </div>
      <p class="ev-note">전기승용·전기화물의 구매자 특성별 추가 지원금은 함께 받을 수 있습니다. 다만 다자녀 등 정액 지원은 비율 지원을 더한 뒤 마지막에 더합니다. 정확한 금액은 관할 지자체(법인·개인사업자는 한국환경공단)에 확인하세요. 의무운행기간은 등록말소 사유에 따라 2년 또는 8년(수소차 5년)이고, 기간 안에 팔거나 폐차하면 보조금이 일부 회수될 수 있습니다.</p>
      <p class="ev-src">출처: <a href="https://ev.or.kr/nportal/buySupprt/initSubsiGuideAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 보조금 지원 대상 및 신청절차</a> (2026년 기준) · 2026년 전기자동차 보급사업 보조금 업무처리지침</p>
    </div>
  </div>
</section>

<!-- FAQ -->
<section class="ev-sec" id="faq">
  <div class="wrap">
    <h2>자주 묻는 질문</h2>
    <details>
      <summary>2026년 보조금을 지금 신청할 수 있나요?</summary>
      <p>2026년 12월 20일 현재 대부분의 지자체가 접수를 마감했습니다. 누리집에 출고잔여가 남아 있는 곳도 이미 접수된 건을 선정·출고하는 물량일 수 있습니다. 법인·개인사업자·장기렌트용 국비를 받는 한국환경공단 신청분도 2026년 12월 4일 마감 공지가 나왔습니다. 새로 사려면 거주지의 2027년 공고를 기다리는 것이 현실적입니다.</p>
    </details>
    <details>
      <summary>잔여 대수가 남아 있는데 신청할 수 있나요?</summary>
      <p>아닙니다. 누리집의 출고잔여는 공고 대수에서 출고 대수를 뺀 값이고, 선정잔여는 공고 대수에서 선정 대수를 뺀 값입니다. 9월 이후 지방비가 소진되면 개인도 한국환경공단을 통해 국비만 받을 수 있지만, 신청 가능 여부는 누리집의 ‘신청마감’ 표시와 지자체 공고문의 접수 기간을 함께 봐야 판단할 수 있습니다.</p>
    </details>
    <details>
      <summary>지방비는 왜 지역마다 다른가요?</summary>
      <p>2026년 지침은 지방비를 국비의 30% 이상으로 정하고 차종별 국비 수준에 비례하도록 정했습니다. 그 위 금액은 지자체 예산과 정책에 따라 달라집니다. 기준 모델(국비 564만 원)으로 서울·부산은 169만 원, 충북은 564만 원, 경북 울릉군은 1,065만 원입니다. 지방비는 차량을 등록하는 주소지(주민등록상 거주지) 시·군·구 기준입니다.</p>
    </details>
    <details>
      <summary>12월에 계약하면 올해 혜택을 받을 수 있나요?</summary>
      <p>계약일이 아니라 기준일을 봐야 합니다. 개별소비세 감면은 제조장 반출일, 취득세 감면은 취득일이 기준입니다. 2026년 기준은 12월 31일 반출·취득분까지이고, 지자체 접수는 이미 마감된 곳이 대부분이라 연내 보조금까지 받기는 어렵습니다. 차량 인도가 내년으로 넘어가면 2027년 지침과 세제가 적용됩니다.</p>
    </details>
    <details>
      <summary>2027년 전기차 보조금은 얼마인가요?</summary>
      <p>2026년 12월 20일 현재 2027년 차종별 국비 단가와 지방비는 발표되지 않았습니다. 확정된 것은 보급 예산 2조 1,403억 원과 지원 물량 43만 대, 전기이륜차 단가 115만 원입니다. 승용 전액지원 가격기준을 5,000만 원 미만으로, 50% 지원 기준을 5,000만~8,000만 원 미만으로 강화하겠다고 예고했고, 최종 기준은 2027년 지침에서 정해집니다.</p>
    </details>
    <details>
      <summary>장기렌트·리스는 지자체 보조금이 적용되나요?</summary>
      <p>차량이 렌터카사·리스사 명의로 등록되면 개인 지방비가 아니라 법인 기준(한국환경공단 국비)으로 지원되고, 대여 사업 목적 구매에는 국비 180만 원 이내가 더해집니다. 이용자 개인 명의로 등록되는 상품이면 개인 구매 기준과 거주지 지방비가 적용됩니다. 견적 때 등록 명의와 보조금 반영 방식을 확인하세요.</p>
    </details>
    <details>
      <summary>이 페이지의 수치는 언제 기준인가요?</summary>
      <p>2026년 12월 20일 공개 자료 기준입니다. 지자체별 지방비와 공고·출고·잔여 물량은 2026년 12월 15일 무공해차 통합누리집 내려받기 값이고, 전국 합계는 2026년 12월 20일 14시 17분 수집값입니다. 2027년 예산과 세제는 2026년 12월 2일 국회 본회의 확정 내용까지 반영했습니다. 이후 바뀐 수치는 각 항목의 공식 조회 링크에서 확인하세요.</p>
    </details>
  </div>
</section>

<!-- 관련 링크 -->
<section class="ev-sec" id="links">
  <div class="wrap">
    <h2>함께 보면 좋은 계산기와 글</h2>
    <div class="ev-links">
      <a class="ev-link" href="/calculator.html#acquisition">🧮 취득세 계산기 <span>차량·주택 취득세 참고 금액과 전기차 감면 안내</span></a>
      <a class="ev-link" href="/calculator.html#cartax">🧮 자동차세 연납 계산기 <span>1월 연납 공제 5%를 미리 계산해 보기</span></a>
      <a class="ev-link" href="/housing.html">🏠 청약 가점·GTX·3기 신도시 허브 <span>청약 가점 계산기와 2026 당첨 커트라인</span></a>
      <a class="ev-link" href="/posts/ev-subsidy-2027-pv5-cargo.html">2027년 전기차 보조금 확정, PV5 카고는 448만 원 더 듭니다 <span>소형 전기화물차 보조금·개별소비세 감면 변화</span></a>
      <a class="ev-link" href="/posts/car-tax-december-2nd.html">12월 16일부터 자동차세 2기분, 연납했으면 고지서 안 옵니다 <span>전기승용 자동차세 연 10만 원과 1월 연납</span></a>
      <a class="ev-link" href="/category/money.html">지원금·환급 글 모아보기 <span>연말 전에 챙길 감면과 환급금</span></a>
    </div>
    <div class="ev-tools">
      <a href="/calculator.html">💰 돈 계산기 전체 보기</a>
      <a href="/">← 전체 글 보기</a>
    </div>
  </div>
</section>

<!-- 출처 -->
<section class="ev-sec" id="sources">
  <div class="wrap">
    <h2>📚 공식 출처와 확인 기준일</h2>
    <div class="ev-card">
      <p class="ev-note" style="margin-top:0">모든 수치는 2026년 12월 20일에 확인한 공개 자료입니다. 지자체별 지방비·물량은 무공해차 통합누리집 내려받기 값을 옮긴 정리 자료(카카카, 2026-12-15)와 누리집 수집값(ev.io.kr, 2026-12-20 14:17)을 대조했고, 전국 합계는 160개 지자체 값의 합계(공고 147,708·출고 151,786·잔여 4,952, 12-15)와 12-20 수집값을 함께 적었습니다. 지자체 마감 현황과 2027년 안내는 무공해차 통합누리집에서 확인했습니다.</p>
      <ol class="ev-sources">
        <li><a href="https://ev.or.kr/nportal/buySupprt/initSubsidyPaymentCheckAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 지자체별 보조금 현황</a> (기후에너지환경부 보조금관리시스템·한국환경공단, 2026-12-20 조회)</li>
        <li><a href="https://ev.or.kr/nportal/buySupprt/initSubsiGuideAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 보조금 지원 대상 및 신청절차</a> (2026년 기준)</li>
        <li><a href="https://ev.or.kr/nportal/buySupprt/initPsLocalCarPirceAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 지자체별 차종·모델 보조금</a> (모델별 국비·지방비·전환지원금)</li>
        <li><a href="https://ev.or.kr/nportal/partcptn/initNoticeAction.do" target="_blank" rel="noopener">무공해차 통합누리집 – 공지사항</a>: 2026년 전기자동차(한국환경공단 신청분) 국고보조금 신청 접수 마감 안내 (2026-12-04)</li>
        <li><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977139" target="_blank" rel="noopener">기후에너지환경부 – 2027년도 예산 및 기금운용계획 확정</a> (정책브리핑 2026-12-03): 전기차 재정지원 43만 대, 전기이륜차 단가 115만 원</li>
        <li><a href="https://www.yna.co.kr/view/AKR20261203043500530" target="_blank" rel="noopener">연합뉴스 2026-12-03</a>: 전기차 보조금 예산 2조 1,403억 원, 30만 대에서 43만 대로 확대</li>
        <li><a href="https://www.korea.kr/briefing/pressReleaseView.do?newsId=156739487" target="_blank" rel="noopener">기후에너지환경부 – 2026년도 전기차 보조금 업무처리지침 확정</a> (정책브리핑 2026-01-13)</li>
        <li><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977008" target="_blank" rel="noopener">관계부처 합동 – 전기차 산업 경쟁력 강화방안</a> (정책브리핑 2026-12-02): 배터리 리스제, 전환지원금 확대, 지역 우대</li>
        <li><a href="https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791860" target="_blank" rel="noopener">재정경제부 – 「전기차 산업 경쟁력 강화방안」 발표</a> (정책브리핑 2026-12-02)</li>
        <li><a href="https://likms.assembly.go.kr/bill/main.do" target="_blank" rel="noopener">국회 의안정보시스템</a>: 조세특례제한법 일부개정법률안(대안) 의안번호 2223419 (2026-12-02 본회의 의결), 지방세특례제한법 일부개정법률안 의안번호 2221925 (2026-12-18 기준 행정안전위원회 심사 중)</li>
        <li><a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95" target="_blank" rel="noopener">국가법령정보센터 – 지방세특례제한법</a> 제66조(전기차 취득세 140만 원, 2026-12-31까지)</li>
        <li><a href="https://cacacar.com/blog/ev-subsidy-local-2026" target="_blank" rel="noopener">카카카 – 2026 지자체별 전기차 보조금 현황</a> (2026-12-15, 무공해차 통합누리집 내려받기 값 정리)</li>
        <li><a href="https://cacacar.com/blog/ev-subsidy-national-by-model-2026" target="_blank" rel="noopener">카카카 – 2026 전기차 국고보조금 차종별 기준표</a> (2026-12-15, 무공해차 통합누리집 조회값 정리)</li>
        <li><a href="https://cacacar.com/blog/ev-subsidy-2027-guideline-timeline-dec-2026" target="_blank" rel="noopener">카카카 – 2027년 지침 발표 시기와 지자체 공고 걸린 시간</a> (2026-12-02)</li>
        <li><a href="https://cacacar.com/blog/goyang-2027-ev-h2-6105-units-plan" target="_blank" rel="noopener">카카카 – 고양시 2027년 전기차 6,105대 보급 계획</a> (2026-12-19)</li>
        <li><a href="https://ev.io.kr/" target="_blank" rel="noopener">ev.io.kr – 2026 전기차 보조금 조회</a> (무공해차 통합누리집 수집, 2026-12-20 14:17)</li>
        <li><a href="https://dealerworld.io/vehicle-subsidy" target="_blank" rel="noopener">딜러월드 – 전기차 보조금 지역별 현황</a> (무공해차 통합누리집 기준, 2026-12-20 7시)</li>
        <li><a href="https://ev.bbrrdream.com/schedule_2027.html" target="_blank" rel="noopener">ev.bbrrdream.com – 2027 전기차 보조금 공고 일정</a> (2026년 지자체 접수 시작일 155곳, 무공해차 통합누리집 표기값 정리)</li>
      </ol>
    </div>
    <p class="ev-note" style="margin-bottom:28px">이 페이지는 정보 제공 목적이며 보조금 지급을 보장하지 않습니다. 최종 자격·금액·일정은 무공해차 통합누리집과 거주지 지자체 공고문이 기준입니다.</p>
  </div>
</section>

</div>
<script>
(function(){
  var REGIONS = __REGIONS__;
  var MODELS = __MODELS__;
  var SIDO = __SIDO__;
  var BASE_JIBANG = 564; // 더 뉴 아이오닉5 2WD 롱레인지 19인치 국비

  function fmt(n){ return (Math.round(n)).toLocaleString('ko-KR'); }

  /* ── 계산기 ─────────────────────────────── */
  var sidoSel = document.getElementById('evSido');
  var sggSel = document.getElementById('evSgg');
  var modelSel = document.getElementById('evModel');
  var kidsSel = document.getElementById('evKids');
  var convBox = document.getElementById('evConv');
  var youngBox = document.getElementById('evYoung');
  var lowBox = document.getElementById('evLow');
  var outTotal = document.getElementById('evTotal');
  var outBreak = document.getElementById('evBreak');
  var outVerdict = document.getElementById('evVerdict');

  function regionIndexBySido(sido){
    var idx = [];
    for (var i=0;i<REGIONS.length;i++){ if (REGIONS[i][1]===sido) idx.push(i); }
    return idx;
  }

  function fillSido(){
    if (!sidoSel) return;
    var html = '';
    for (var i=0;i<SIDO.length;i++){
      html += '<option value="'+SIDO[i]+'">'+SIDO[i]+'</option>';
    }
    sidoSel.innerHTML = html;
    sidoSel.value = '서울';
    fillSgg();
  }

  function fillSgg(){
    if (!sggSel) return;
    var idx = regionIndexBySido(sidoSel.value);
    var html = '';
    for (var j=0;j<idx.length;j++){
      var r = REGIONS[idx[j]];
      html += '<option value="'+idx[j]+'">'+r[0]+'</option>';
    }
    sggSel.innerHTML = html;
    calc();
  }

  function calc(){
    if (!sggSel || !modelSel) return;
    var r = REGIONS[+sggSel.value];
    var m = MODELS[+modelSel.value];
    if (!r || !m) return;
    var guk = m[2], convUnit = m[3];
    var jibang = Math.round(guk * r[2] / BASE_JIBANG);
    var ratio = (youngBox.checked ? 0.2 : 0) + (lowBox.checked ? 0.2 : 0);
    var ratioAmt = Math.round(guk * ratio);
    var kidsAmt = +kidsSel.value || 0;
    var convAmt = convBox.checked ? convUnit : 0;
    var total = guk + jibang + ratioAmt + kidsAmt + convAmt;

    outTotal.textContent = fmt(total);
    var chips = '<span>국비 '+fmt(guk)+'만</span><span>지방비 '+fmt(jibang)+'만(추정)</span>';
    if (ratioAmt) chips += '<span>비율 추가 '+fmt(ratioAmt)+'만</span>';
    if (kidsAmt) chips += '<span>다자녀 '+fmt(kidsAmt)+'만</span>';
    if (convAmt) chips += '<span>전환지원 '+fmt(convAmt)+'만</span>';
    outBreak.innerHTML = chips;

    var html = '';
    html += '<b>'+m[1]+'</b> · 국비 '+fmt(guk)+'만 원 + '+r[0]+' 지방비 '+fmt(jibang)+'만 원(참고 추정)';
    if (convAmt) html += ' + 전환지원금 '+fmt(convAmt)+'만 원';
    html += '<br>';
    html += '<b>'+r[0]+' 2026년 전기승용:</b> 공고 '+fmt(r[3])+'대 · 출고 '+fmt(r[4])+'대 · 출고잔여 '+fmt(r[5])+'대 (2026-12-15 기준). ';
    if (r[5] === 0) {
      html += '<span class="warn">이 지역은 2026년 물량이 모두 나갔습니다.</span> 12월 20일 현재 대부분 지역이 접수 마감이니 2027년 공고를 확인하세요.';
    } else {
      html += '출고잔여가 남아 있어도 이미 접수된 건의 선정·출고 대기 물량일 수 있습니다. 누리집의 신청마감 표시와 지자체 공고를 확인하세요.';
    }
    if (r[6]) {
      html += '<br><span class="warn">주의:</span> 이 지역은 누리집에서 일부 모델(수입차·EV5 스탠다드·PV5 등)의 지방비가 0으로 표시되는 곳입니다. 계약 전 공고에서 이 차종의 지방비를 확인하세요.';
    }
    html += '<br>지방비는 '+r[0]+'의 기준 모델(아이오닉5, 국비 564만 원) 지방비 '+fmt(r[2])+'만 원을 국비 비율로 환산한 값입니다. 실제 금액은 지자체 공고와 누리집 「지자체별 차종·모델 보조금」이 기준입니다.';
    outVerdict.innerHTML = html;
  }

  if (sidoSel){
    fillSido();
    sidoSel.addEventListener('change', fillSgg);
    [sggSel, modelSel, kidsSel, convBox, youngBox, lowBox].forEach(function(el){
      if (el) el.addEventListener('change', calc);
    });
    calc();
  }

  /* ── 지역 표 ────────────────────────────── */
  var rSido = document.getElementById('evRegionSido');
  var rQ = document.getElementById('evRegionQ');
  var rBody = document.getElementById('evRegionBody');
  var rSum = document.getElementById('evRegionSummary');
  var SIDO_INDEX = {};
  for (var s=0;s<SIDO.length;s++) SIDO_INDEX[SIDO[s]] = s;

  function renderRegions(){
    if (!rBody) return;
    var sido = rSido.value;
    var q = (rQ.value || '').replace(/\s+/g,'').toLowerCase();
    var rows = [];
    for (var i=0;i<REGIONS.length;i++){
      var r = REGIONS[i];
      if (sido !== 'all' && r[1] !== sido) continue;
      if (q && r[0].toLowerCase().indexOf(q) === -1) continue;
      rows.push(r);
    }
    rows.sort(function(a,b){
      var d = SIDO_INDEX[a[1]] - SIDO_INDEX[b[1]];
      if (d !== 0) return d;
      if (b[2] !== a[2]) return b[2] - a[2];
      return a[0].localeCompare(b[0], 'ko');
    });
    var g=0, c=0, j=0, html='';
    for (var k=0;k<rows.length;k++){
      var x = rows[k];
      g += x[3]; c += x[4]; j += x[5];
      var jCls = x[5] === 0 ? 'zero' : 'left';
      html += '<tr>'
        + '<td data-label="지역"><b>'+x[0]+'</b> <small>'+x[1]+'</small></td>'
        + '<td data-label="지방비" class="num">'+fmt(x[2])+'</td>'
        + '<td data-label="국비+지방비" class="num">'+fmt(x[2]+564)+'</td>'
        + '<td data-label="공고" class="num">'+fmt(x[3])+'</td>'
        + '<td data-label="출고" class="num">'+fmt(x[4])+'</td>'
        + '<td data-label="출고잔여" class="num"><span class="'+jCls+'">'+fmt(x[5])+'</span></td>'
        + '<td data-label="비고">'+(x[6] ? '†' : '')+'</td>'
        + '</tr>';
    }
    if (!rows.length){
      html = '<tr><td colspan="7" data-label="결과">검색 결과가 없습니다.</td></tr>';
    }
    rBody.innerHTML = html;
    rSum.textContent = rows.length + '곳 표시 · 공고 ' + fmt(g) + '대 · 출고 ' + fmt(c) + '대 · 출고잔여 ' + fmt(j) + '대 (2026-12-15 기준)';
  }

  if (rSido){
    var opt = '<option value="all">전체 (160곳)</option>';
    for (var t=0;t<SIDO.length;t++) opt += '<option value="'+SIDO[t]+'">'+SIDO[t]+'</option>';
    rSido.innerHTML = opt;
    rSido.value = 'all';
    rSido.addEventListener('change', renderRegions);
    rQ.addEventListener('input', renderRegions);
    renderRegions();
  }
})();
</script>""".replace("__MODEL_OPTIONS__", model_options).replace("__REGIONS__", regions_json).replace("__MODELS__", models_json).replace("__SIDO__", sido_json)
