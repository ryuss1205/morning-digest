import os
import time
import json
import smtplib
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.header import Header

KST = timezone(timedelta(hours=9))
NOW = datetime.now(KST)
DAY_NAMES = ['월', '화', '수', '목', '금', '토', '일']
TODAY_STR = f"{NOW.strftime('%Y. %m. %d')} ({DAY_NAMES[NOW.weekday()]})"

NAVER_EMAIL = "blood1205@naver.com"
NAVER_APP_PW = os.environ.get("NAVER_APP_PW", "")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
WEB_URL = "https://ryuss1205.github.io/morning-digest/"


def fetch_google_news_rss(query, max_items=3):
    """구글 뉴스 RSS에서 개별 기사 제목·원문 링크·출처를 가져옴"""
    encoded = urllib.parse.quote(query)
    url = f"https://news.google.com/rss/search?q={encoded}+when:1d&hl=ko&gl=KR&ceid=KR:ko"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    items = []
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        for item in root.findall("./channel/item"):
            title_el = item.find("title")
            link_el = item.find("link")
            source_el = item.find("source")
            if title_el is None or link_el is None:
                continue
            title = title_el.text.strip()
            # 광고·홍보성 단순 문구 필터링
            if any(bad in title for bad in ["[AD]", "광고", "협찬", "할인코드", "사전예약 이벤트"]):
                continue
            # 제목 끝의 " - 언론사명" 분리
            source = source_el.text.strip() if source_el is not None else "뉴스"
            if title.endswith(f" - {source}"):
                title = title[: -(len(source) + 3)].strip()
            items.append({
                "title": title,
                "link": link_el.text.strip(),
                "source": source
            })
            if len(items) >= max_items:
                break
    except Exception as e:
        print(f"RSS Error ({query}): {e}")
    return items


def generate_daily_extras():
    """Gemini API로 오늘의 경제 지식 1줄 & 일본어 여행 회화 3가지 생성"""
    fallback = {
        "econ_term": "기준금리 (Base Rate)",
        "econ_desc": "중앙은행이 시중은행과 거래할 때 적용하는 대표 금리로, 대출·예금 금리와 물가에 직접 영향을 주는 지표.",
        "japanese": [
            {"jp": "おすすめは なんですか？", "pron": "오스스메와 난데스카?", "kr": "추천 메뉴는 무엇인가요?", "tip": "식당에서 고민될 때 만능 질문"},
            {"jp": "カードで できますか？", "pron": "카-도데 데키마스카?", "kr": "카드 결제 되나요?", "tip": "가타카나 カード(카드) + できますか"},
            {"jp": "えきは どこですか？", "pron": "에키와 도코데스카?", "kr": "역은 어디인가요?", "tip": "기초 한자 駅(えき, 역) 스캔 연습"}
        ]
    }
    if not GEMINI_API_KEY:
        return fallback

    prompt = f"""오늘은 {TODAY_STR}입니다. 아래 JSON 형식으로만 정확히 응답하세요 (마크다운 기호 없이 순수 JSON만).
1. econ_term / econ_desc: 직장인이 알아두면 좋은 경제·주식 핵심 용어 1개와 1줄 명사형 요약
2. japanese: 번역기 없이 일본 여행에서 바로 쓰는 기초 회화 3가지 (히라가나·가타카나·기초 한자 위주, 식당/쇼핑/이동 상황)

{{
  "econ_term": "용어명 (영문)",
  "econ_desc": "핵심 개념 1줄 명사형 요약.",
  "japanese": [
    {{"jp": "일본어", "pron": "한국어 발음", "kr": "뜻", "tip": "핵심 포인트"}},
    {{"jp": "일본어", "pron": "한국어 발음", "kr": "뜻", "tip": "핵심 포인트"}},
    {{"jp": "일본어", "pron": "한국어 발음", "kr": "뜻", "tip": "핵심 포인트"}}
  ]
}}"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json"}
    }
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception as e:
        print(f"Gemini Error: {e}")
        return fallback


def render_news_block(items, label_top="TOP ISSUE · 중", label_sub="BRIEF · 경"):
    if not items:
        return '<p style="color:#666; font-size:13px; margin:8px 0;">지난 24시간 내 신규 주요 기사 없음.</p>'
    html = ""
    for i, item in enumerate(items):
        if i == 0:
            html += f'''
            <div style="background:#F4F6F9; border-left:4px solid #1A2B4C; padding:12px 14px; margin:10px 0;">
              <span style="display:inline-block; background:#8B2635; color:#fff; font-size:10px; font-weight:bold; padding:2px 6px; margin-bottom:6px;">{label_top}</span>
              <div style="font-size:15px; font-weight:bold; color:#111; line-height:1.45;">
                <a href="{item['link']}" target="_blank" style="color:#111; text-decoration:none;">{item['title']}</a>
              </div>
              <div style="font-size:12px; color:#555; margin-top:4px;">{item['source']} · <a href="{item['link']}" target="_blank" style="color:#1A2B4C; font-weight:bold; text-decoration:underline;">기사 원문 보기 →</a></div>
            </div>'''
        else:
            html += f'''
            <div style="padding:8px 4px; border-bottom:1px solid #EAEAEA;">
              <span style="font-size:11px; font-weight:bold; color:#1A2B4C;">[{label_sub}]</span>
              <a href="{item['link']}" target="_blank" style="font-size:14px; color:#222; text-decoration:none; margin-left:4px;">{item['title']}</a>
              <span style="font-size:11px; color:#777;"> ({item['source']})</span>
            </div>'''
    return html


def build_html(sections, extras):
    jp_rows = ""
    for idx, row in enumerate(extras.get("japanese", []), 1):
        jp_rows += f'''
        <tr>
          <td style="padding:10px 8px; border-bottom:1px solid #E5E7EB; font-weight:bold; color:#1A2B4C; text-align:center; width:36px;">0{idx}</td>
          <td style="padding:10px 8px; border-bottom:1px solid #E5E7EB;">
            <div style="font-size:15px; font-weight:bold; color:#111;">{row.get('jp','')}</div>
            <div style="font-size:12px; color:#8B2635; margin-top:2px;">({row.get('pron','')})</div>
          </td>
          <td style="padding:10px 8px; border-bottom:1px solid #E5E7EB; font-size:13px; color:#222;">{row.get('kr','')}</td>
          <td style="padding:10px 8px; border-bottom:1px solid #E5E7EB; font-size:12px; color:#555;">{row.get('tip','')}</td>
        </tr>'''

    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>THE MORNING DIGEST - {TODAY_STR}</title>
</head>
<body style="margin:0; padding:0; background:#F2F3F5; font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif; color:#222;">
  <div style="max-width:680px; margin:20px auto; background:#FFFFFF; border:1px solid #E0E0E0; padding:28px 24px;">
    
    <!-- Header -->
    <div style="border-top:4px solid #1A2B4C; border-bottom:1px solid #1A2B4C; padding:14px 0; text-align:center; margin-bottom:24px;">
      <div style="font-size:11px; letter-spacing:2px; color:#8B2635; font-weight:bold;">DAILY MAGAZINE BRIEFING</div>
      <h1 style="margin:6px 0; font-size:28px; letter-spacing:1px; color:#1A2B4C;">THE MORNING DIGEST</h1>
      <div style="font-size:13px; color:#555;">{TODAY_STR} · <a href="{WEB_URL}" target="_blank" style="color:#1A2B4C; font-weight:bold; text-decoration:underline;">웹 매거진으로 크게 보기</a></div>
    </div>

    <!-- Section 1: 부동산 -->
    <div style="margin-bottom:26px;">
      <div style="font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:1px;">SECTION 01 · REAL ESTATE</div>
      <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; border-bottom:2px solid #1A2B4C; padding-bottom:4px;">부동산 정책 (전국)</h2>
      {render_news_block(sections['real_estate_nat'])}
      <h3 style="margin:14px 0 6px 0; font-size:14px; color:#8B2635;">▶ 대구 지역 부동산 소식</h3>
      {render_news_block(sections['real_estate_daegu'], "DAEGU · 중", "지역 · 경")}
    </div>

    <!-- Section 2: 주식 & 경제 -->
    <div style="margin-bottom:26px;">
      <div style="font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:1px;">SECTION 02 · STOCKS & ECONOMY</div>
      <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; border-bottom:2px solid #1A2B4C; padding-bottom:4px;">주식·경제 주요 동향</h2>
      {render_news_block(sections['economy'])}
      <div style="background:#FFF8F6; border:1px solid #F0D5D8; padding:10px 12px; margin-top:12px;">
        <span style="font-size:11px; font-weight:bold; color:#8B2635;">오늘의 경제 지식 1줄</span>
        <div style="font-size:14px; font-weight:bold; color:#1A2B4C; margin-top:3px;">{extras.get('econ_term','')}</div>
        <div style="font-size:13px; color:#333; margin-top:2px;">{extras.get('econ_desc','')}</div>
      </div>
    </div>

    <!-- Section 3: 음악 & 아티스트 -->
    <div style="margin-bottom:26px;">
      <div style="font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:1px;">SECTION 03 · MUSIC & ARTISTS</div>
      <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; border-bottom:2px solid #1A2B4C; padding-bottom:4px;">국내외 음악·아티스트 소식</h2>
      {render_news_block(sections['music'], "FOCUS · 중", "BRIEF · 경")}
    </div>

    <!-- Section 4: 일본어 회화 3가지 -->
    <div style="margin-bottom:26px;">
      <div style="font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:1px;">SECTION 04 · DAILY JAPANESE</div>
      <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; border-bottom:2px solid #1A2B4C; padding-bottom:4px;">오늘의 일본어 여행 회화 3가지</h2>
      <table style="width:100%; border-collapse:collapse; border-top:1px solid #1A2B4C;">
        {jp_rows}
      </table>
    </div>

    <!-- Section 5: 추리소설 신간 -->
    <div style="margin-bottom:16px;">
      <div style="font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:1px;">SECTION 05 · MYSTERY BOOKS</div>
      <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; border-bottom:2px solid #1A2B4C; padding-bottom:4px;">추리소설·미스터리 신간 소식</h2>
      {render_news_block(sections['books'], "PICK · 중", "신간 · 경")}
    </div>

    <div style="text-align:center; font-size:11px; color:#888; border-top:1px solid #DDD; padding-top:12px; margin-top:24px;">
      THE MORNING DIGEST · 평일 오전 6시 30분 자동 발송 (광고 제외 / 개별 기사 원문 연결)
    </div>
  </div>
</body>
</html>'''


def send_email(html_body):
    if not NAVER_APP_PW:
        print("NAVER_APP_PW 시크릿이 비어 있어 메일 발송을 건너뜁니다.")
        return
    msg = MIMEMultipart("alternative")
    msg["Subject"] = Header(f"[THE MORNING DIGEST] {TODAY_STR} 아침 브리핑", "utf-8")
    msg["From"] = f"THE MORNING DIGEST <{NAVER_EMAIL}>"
    msg["To"] = NAVER_EMAIL
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    with smtplib.SMTP_SSL("smtp.naver.com", 465) as server:
        server.login(NAVER_EMAIL, NAVER_APP_PW)
        server.sendmail(NAVER_EMAIL, NAVER_EMAIL, msg.as_string())
    print("네이버 메일 발송 완료!")


def main():
    sections = {}
    sections["real_estate_nat"] = fetch_google_news_rss("부동산 정책 OR 아파트 대출 규제", 3)
    time.sleep(2)
    sections["real_estate_daegu"] = fetch_google_news_rss("대구 부동산 OR 대구 미분양 OR 대구 아파트", 2)
    time.sleep(2)
    sections["economy"] = fetch_google_news_rss("코스피 OR 나스닥 OR 기준금리 OR 환율", 3)
    time.sleep(2)
    sections["music"] = fetch_google_news_rss("아티스트 신보 OR 내한 공연 OR 음원 차트", 3)
    time.sleep(2)
    sections["books"] = fetch_google_news_rss("추리소설 신간 OR 미스터리 소설 출간", 2)

    extras = generate_daily_extras()
    html_body = build_html(sections, extras)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_body)
    print("index.html 저장 완료!")

    send_email(html_body)


if __name__ == "__main__":
    main()
