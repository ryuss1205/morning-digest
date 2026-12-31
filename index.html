def render_news_block(items, label_top="TOP ISSUE", label_sub="BRIEF", compact=False):
    if not items:
        return '<p style="color:#888; font-size:12px; margin:8px 0;">지난 24시간 내 신규 주요 기사 없음.</p>'
    html = ""
    for i, item in enumerate(items):
        if i == 0 and not compact:
            html += f'''
            <div style="background:#FAF8F5; border-left:3px solid #8B2635; padding:14px 16px; margin:8px 0 14px 0;">
              <div style="font-size:10px; font-weight:bold; letter-spacing:1px; color:#8B2635; margin-bottom:6px;">{label_top}</div>
              <div style="font-size:17px; font-weight:bold; color:#111; line-height:1.45; font-family:'Georgia','Batang',serif;">
                <a href="{item['link']}" target="_blank" style="color:#111; text-decoration:none;">{item['title']}</a>
              </div>
              <div style="font-size:11px; color:#666; margin-top:8px;">
                {item['source']}  |  <a href="{item['link']}" target="_blank" style="color:#1A2B4C; font-weight:bold; text-decoration:underline;">기사 원문 →</a>
              </div>
            </div>'''
        else:
            html += f'''
            <div style="padding:8px 0; border-bottom:1px solid #EAE6DF;">
              <span style="font-size:10px; font-weight:bold; color:#1A2B4C; letter-spacing:0.5px;">[{label_sub}]</span>
              <div style="font-size:13px; color:#222; line-height:1.45; margin-top:3px;">
                <a href="{item['link']}" target="_blank" style="color:#222; text-decoration:none;">{item['title']}</a>
              </div>
              <div style="font-size:11px; color:#888; margin-top:2px;">{item['source']}</div>
            </div>'''
    return html


def build_html(sections, extras):
    jp_list = extras.get("japanese", [])
    jp_cards = ""
    for idx, row in enumerate(jp_list[:3], 1):
        jp_cards += f'''
        <td width="33.3%" valign="top" style="padding:0 6px;">
          <div style="background:#FFFFFF; border:1px solid #1A2B4C; border-top:3px solid #8B2635; padding:12px 12px 14px 12px; min-height:110px;">
            <div style="font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1px;">PHRASE 0{idx}</div>
            <div style="font-size:15px; font-weight:bold; color:#111; margin:6px 0 3px 0; line-height:1.35;">{row.get('jp','')}</div>
            <div style="font-size:12px; color:#1A2B4C; font-weight:bold; margin-bottom:6px;">({row.get('pron','')})</div>
            <div style="font-size:12px; color:#333; border-top:1px dashed #D5D0C8; padding-top:6px;">{row.get('kr','')}</div>
            <div style="font-size:11px; color:#666; margin-top:4px; line-height:1.35;">{row.get('tip','')}</div>
          </div>
        </td>'''

    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>THE MORNING DIGEST - {TODAY_STR}</title>
</head>
<body style="margin:0; padding:24px 0; background:#EFECE6; font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif; color:#1C1C1C;">
  <table width="800" align="center" cellpadding="0" cellspacing="0" border="0" style="width:800px; margin:0 auto; background:#FFFFFF; border:1px solid #D8D2C8; padding:32px 36px;">
    <tr>
      <td>

        <!-- MASTHEAD (잡지 표지 헤더) -->
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:4px solid #1A2B4C; border-bottom:1px solid #1A2B4C; margin-bottom:24px;">
          <tr>
            <td style="padding:10px 0 4px 0; font-size:11px; color:#8B2635; font-weight:bold; letter-spacing:2px;">
              DAILY EDITORIAL BRIEFING
            </td>
            <td align="right" style="padding:10px 0 4px 0; font-size:11px; color:#555; letter-spacing:1px;">
              {TODAY_STR}
            </td>
          </tr>
          <tr>
            <td colspan="2" align="center" style="padding:12px 0 16px 0;">
              <div style="font-family:'Georgia','Times New Roman',serif; font-size:38px; font-weight:bold; letter-spacing:2px; color:#1A2B4C; line-height:1.1;">
                THE MORNING DIGEST
              </div>
              <div style="font-size:11px; color:#666; margin-top:8px; letter-spacing:1px;">
                REAL ESTATE  ·  ECONOMY  ·  MUSIC  ·  JAPANESE  ·  MYSTERY
                 |  <a href="{WEB_URL}" target="_blank" style="color:#8B2635; font-weight:bold; text-decoration:underline;">웹 매거진 보기</a>
              </div>
            </td>
          </tr>
        </table>

        <!-- PAGE 01: 메인 2단 비대칭 스프레드 -->
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom:2px solid #1A2B4C; padding-bottom:22px; margin-bottom:24px;">
          <tr>
            <!-- 좌측 메인 컬럼 (62%) -->
            <td width="62%" valign="top" style="padding-right:24px; border-right:1px solid #E2DDD5;">
              <div style="font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1.5px;">SECTION 01 · REAL ESTATE POLICY</div>
              <h2 style="margin:2px 0 10px 0; font-size:19px; color:#1A2B4C; font-family:'Georgia','Batang',serif;">부동산 정책 (전국)</h2>
              {render_news_block(sections['real_estate_nat'], "TOP ISSUE · 중", "BRIEF")}

              <div style="margin-top:22px; font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1.5px;">SECTION 02 · STOCKS & ECONOMY</div>
              <h2 style="margin:2px 0 10px 0; font-size:19px; color:#1A2B4C; font-family:'Georgia','Batang',serif;">주식·경제 주요 동향</h2>
              {render_news_block(sections['economy'], "MARKET FOCUS", "BRIEF")}
            </td>

            <!-- 우측 사이드 컬럼 (38%) -->
            <td width="38%" valign="top" style="padding-left:22px;">
              <!-- 대구 부동산 브리프 -->
              <div style="font-size:10px; font-weight:bold; color:#1A2B4C; letter-spacing:1.5px;">LOCAL FOCUS</div>
              <h3 style="margin:2px 0 10px 0; font-size:16px; color:#8B2635; border-bottom:1px solid #8B2635; padding-bottom:4px;">대구 지역 부동산</h3>
              {render_news_block(sections['real_estate_daegu'], "DAEGU", "지역", compact=True)}

              <!-- 오늘의 경제 지식 1줄 (매거진 콜아웃 박스) -->
              <div style="background:#1A2B4C; color:#FFFFFF; padding:16px; margin-top:22px;">
                <div style="font-size:10px; font-weight:bold; letter-spacing:1.5px; color:#E8C547; margin-bottom:6px;">ECONOMIC NOTE</div>
                <div style="font-size:15px; font-weight:bold; margin-bottom:6px; line-height:1.35;">{extras.get('econ_term','')}</div>
                <div style="font-size:12px; color:#E5E9F0; line-height:1.5;">{extras.get('econ_desc','')}</div>
              </div>
            </td>
          </tr>
        </table>

        <!-- PAGE 02: 컬처 2단 대칭 스프레드 -->
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-bottom:26px;">
          <tr>
            <td width="50%" valign="top" style="padding-right:18px; border-right:1px solid #E2DDD5;">
              <div style="font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1.5px;">SECTION 03 · MUSIC & ARTISTS</div>
              <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; font-family:'Georgia','Batang',serif;">국내외 음악·아티스트</h2>
              {render_news_block(sections['music'], "FOCUS", "BRIEF", compact=True)}
            </td>
            <td width="50%" valign="top" style="padding-left:18px;">
              <div style="font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1.5px;">SECTION 05 · MYSTERY BOOKS</div>
              <h2 style="margin:2px 0 10px 0; font-size:18px; color:#1A2B4C; font-family:'Georgia','Batang',serif;">추리소설·미스터리 신간</h2>
              {render_news_block(sections['books'], "PICK", "신간", compact=True)}
            </td>
          </tr>
        </table>

        <!-- SECTION 04: 일본어 여행 회화 3등분 플래시카드 -->
        <div style="background:#FAF8F5; border:1px solid #E2DDD5; padding:18px 14px 20px 14px;">
          <div style="padding:0 6px 10px 6px;">
            <span style="font-size:10px; font-weight:bold; color:#8B2635; letter-spacing:1.5px;">SECTION 04 · DAILY JAPANESE</span>
            <h2 style="margin:2px 0 0 0; font-size:17px; color:#1A2B4C; font-family:'Georgia','Batang',serif;">오늘의 일본어 여행 회화 3가지</h2>
          </div>
          <table width="100%" cellpadding="0" cellspacing="0" border="0">
            <tr>
              {jp_cards}
            </tr>
          </table>
        </div>

        <!-- FOOTER -->
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:24px; border-top:1px solid #1A2B4C;">
          <tr>
            <td style="padding-top:10px; font-size:11px; color:#777;">
              THE MORNING DIGEST · 평일 오전 자동 발행 (광고 제외 / 개별 기사 원문 연결)
            </td>
            <td align="right" style="padding-top:10px; font-size:11px;">
              <a href="{WEB_URL}" target="_blank" style="color:#1A2B4C; font-weight:bold; text-decoration:none;">ARCHIVE →</a>
            </td>
          </tr>
        </table>

      </td>
    </tr>
  </table>
</body>
</html>'''
