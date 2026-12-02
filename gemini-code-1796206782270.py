import base64
from PIL import Image
import io

img = Image.open("input_file_21.png").convert("RGBA")
img_small = img.resize((320, 320), Image.Resampling.LANCZOS)
buf = io.BytesIO()
img_small.save(buf, format="PNG", optimize=True)
logo_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

img_icon = img.resize((192, 192), Image.Resampling.LANCZOS)
buf_icon = io.BytesIO()
img_icon.save(buf_icon, format="PNG", optimize=True)
icon_b64 = base64.b64encode(buf_icon.getvalue()).decode("utf-8")

html_content = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<meta name="theme-color" content="#FFD426" />
<meta name="apple-mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-status-bar-style" content="default" />
<meta name="apple-mobile-web-app-title" content="수암점 2027달력" />
<link rel="apple-touch-icon" href="data:image/png;base64,{icon_b64}" />
<link rel="icon" type="image/png" href="data:image/png;base64,{icon_b64}" />
<title>스마트폰 면세점 수암점 · 2027 새해 달력 & 일정관리</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap');
  :root {{
    --yellow: #FFD426;
    --yellow-light: #FFF8D6;
    --yellow-dark: #F5B800;
    --brown: #3B2314;
    --coral: #FF6B5B;
    --green: #169C53;
    --bg: #FFFDF7;
    --card: #FFFFFF;
    --border: #F2E6C2;
    --sat: #2563EB;
    --sun: #E11D48;
  }}
  * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
  body {{
    margin: 0;
    font-family: 'Noto Sans KR', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--bg);
    color: var(--brown);
    padding-bottom: 84px;
  }}
  .app-wrap {{
    max-width: 480px;
    margin: 0 auto;
    min-height: 100vh;
    background: var(--bg);
    box-shadow: 0 0 24px rgba(59,35,20,0.06);
  }}
  .header {{
    background: linear-gradient(135deg, #FFE047 0%, #FFC700 100%);
    padding: 16px 16px 14px;
    border-bottom-left-radius: 24px;
    border-bottom-right-radius: 24px;
    box-shadow: 0 4px 12px rgba(245,184,0,0.22);
    position: sticky;
    top: 0;
    z-index: 20;
  }}
  .header-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand img {{
    width: 52px;
    height: 52px;
    border-radius: 50%;
    border: 2.5px solid #fff;
    background: #fff;
    object-fit: cover;
    box-shadow: 0 2px 6px rgba(0,0,0,0.12);
  }}
  .brand-text .sub {{
    font-size: 11px;
    font-weight: 700;
    background: #fff;
    color: var(--brown);
    display: inline-block;
    padding: 2px 8px;
    border-radius: 99px;
    margin-bottom: 2px;
  }}
  .brand-text h1 {{
    margin: 0;
    font-size: 17px;
    font-weight: 900;
    letter-spacing: -0.4px;
    color: var(--brown);
  }}
  .install-btn {{
    background: var(--brown);
    color: #FFD426;
    border: none;
    border-radius: 99px;
    padding: 8px 13px;
    font-size: 12px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 4px;
    box-shadow: 0 3px 8px rgba(59,35,20,0.2);
    white-space: nowrap;
  }}
  .install-btn:active {{ transform: scale(0.96); }}

  .tab-content {{ display: none; padding: 14px; }}
  .tab-content.active {{ display: block; }}

  .month-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 10px 14px;
    margin-bottom: 12px;
  }}
  .month-bar button {{
    background: var(--yellow-light);
    border: 1px solid var(--yellow-dark);
    color: var(--brown);
    width: 34px;
    height: 34px;
    border-radius: 50%;
    font-weight: 900;
    font-size: 16px;
    cursor: pointer;
  }}
  .month-title {{ text-align: center; }}
  .month-title .yr {{ font-size: 12px; font-weight: 700; color: #8C6D53; }}
  .month-title .mn {{ font-size: 20px; font-weight: 900; color: var(--brown); }}

  .cal-card {{
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 20px;
    padding: 12px 8px;
    box-shadow: 0 4px 12px rgba(59,35,20,0.04);
  }}
  .weekdays {{
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    text-align: center;
    font-size: 12px;
    font-weight: 800;
    padding-bottom: 8px;
    border-bottom: 1px dashed var(--border);
    margin-bottom: 6px;
  }}
  .weekdays div:first-child {{ color: var(--sun); }}
  .weekdays div:last-child {{ color: var(--sat); }}
  .days-grid {{
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 3px;
  }}
  .day-cell {{
    min-height: 54px;
    border-radius: 12px;
    padding: 4px 2px;
    text-align: center;
    cursor: pointer;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    transition: background 0.15s;
  }}
  .day-cell:hover {{ background: var(--yellow-light); }}
  .day-cell.selected {{
    background: #FFE566;
    outline: 2px solid var(--brown);
  }}
  .day-num {{ font-size: 14px; font-weight: 800; line-height: 1.2; }}
  .sun .day-num, .holiday .day-num {{ color: var(--sun); }}
  .sat .day-num {{ color: var(--sat); }}
  .hol-name {{
    font-size: 9px;
    font-weight: 700;
    color: var(--sun);
    line-height: 1.1;
    margin-top: 2px;
    word-break: keep-all;
    max-width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .memo-dot {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--green);
    margin-top: 3px;
  }}

  .sched-card {{
    margin-top: 12px;
    background: var(--card);
    border: 1.5px solid var(--border);
    border-radius: 20px;
    padding: 14px;
  }}
  .sched-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
  }}
  .sched-head h3 {{ margin: 0; font-size: 15px; font-weight: 900; }}
  .quick-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 10px;
  }}
  .qtag {{
    font-size: 11px;
    font-weight: 700;
    background: var(--yellow-light);
    border: 1px solid var(--yellow-dark);
    color: var(--brown);
    padding: 4px 9px;
    border-radius: 99px;
    cursor: pointer;
  }}
  .input-row {{ display: flex; gap: 6px; }}
  .input-row input {{
    flex: 1;
    border: 1.5px solid var(--border);
    border-radius: 12px;
    padding: 10px 12px;
    font-size: 13px;
    font-family: inherit;
    outline: none;
  }}
  .input-row input:focus {{ border-color: var(--yellow-dark); }}
  .add-btn {{
    background: var(--yellow);
    border: 1.5px solid var(--brown);
    color: var(--brown);
    font-weight: 900;
    border-radius: 12px;
    padding: 0 14px;
    font-size: 13px;
    cursor: pointer;
  }}
  .memo-list {{ list-style: none; padding: 0; margin: 10px 0 0; }}
  .memo-item {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #FFFDF2;
    border: 1px solid var(--border);
    padding: 9px 12px;
    border-radius: 12px;
    margin-bottom: 6px;
    font-size: 13px;
    font-weight: 600;
  }}
  .del-btn {{
    background: #FEE2E2;
    color: #DC2626;
    border: none;
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 11px;
    font-weight: 800;
    cursor: pointer;
  }}

  .hero-banner {{
    background: linear-gradient(135deg, #FFF3B0 0%, #FFE066 100%);
    border: 2px solid var(--brown);
    border-radius: 20px;
    padding: 16px;
    text-align: center;
    margin-bottom: 12px;
  }}
  .hero-banner img {{
    width: 82px;
    height: 82px;
    border-radius: 50%;
    border: 3px solid #fff;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    margin-bottom: 8px;
  }}
  .hero-banner h2 {{ margin: 0 0 4px; font-size: 18px; font-weight: 900; }}
  .hero-banner p {{ margin: 0; font-size: 12.5px; font-weight: 600; color: #5C3D28; }}

  .benefit-box {{
    background: #fff;
    border: 1.5px solid var(--border);
    border-radius: 18px;
    padding: 14px;
    margin-bottom: 10px;
  }}
  .badge {{
    display: inline-block;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 9px;
    border-radius: 99px;
    margin-bottom: 6px;
  }}
  .b-red {{ background: #FFE4E6; color: #E11D48; }}
  .b-blue {{ background: #DBEAFE; color: #1D4ED8; }}
  .b-green {{ background: #DCFCE7; color: #15803D; }}
  .benefit-box h4 {{ margin: 0 0 6px; font-size: 15px; font-weight: 900; }}
  .benefit-box p {{ margin: 0; font-size: 13px; line-height: 1.5; color: #4B3621; }}

  .cta-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-top: 12px;
  }}
  .cta-btn {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    text-decoration: none;
    padding: 13px 10px;
    border-radius: 14px;
    font-size: 13px;
    font-weight: 900;
    text-align: center;
  }}
  .cta-call {{ background: var(--brown); color: #FFD426; }}
  .cta-naver {{ background: #03C75A; color: #fff; }}
  .cta-blog {{ background: #FFE047; color: var(--brown); border: 1.5px solid var(--brown); grid-column: span 2; }}

  .bottom-nav {{
    position: fixed;
    bottom: 0;
    left: 50%;
    transform: translateX(-50%);
    width: 100%;
    max-width: 480px;
    background: #fff;
    border-top: 1.5px solid var(--border);
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    padding: 8px 0 10px;
    z-index: 30;
  }}
  .nav-item {{
    background: none;
    border: none;
    font-family: inherit;
    font-size: 11.5px;
    font-weight: 800;
    color: #9C826B;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
    cursor: pointer;
  }}
  .nav-item.active {{ color: var(--brown); }}
  .nav-icon {{ font-size: 20px; }}

  .modal-bg {{
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.55);
    z-index: 50;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }}
  .modal-bg.open {{ display: flex; }}
  .modal-card {{
    background: #fff;
    border-radius: 24px;
    max-width: 400px;
    width: 100%;
    padding: 20px;
    border: 2.5px solid var(--brown);
    text-align: center;
  }}
  .modal-card img {{
    width: 74px;
    height: 74px;
    border-radius: 50%;
    margin-bottom: 8px;
  }}
  .step-box {{
    background: var(--yellow-light);
    border-radius: 14px;
    padding: 12px;
    text-align: left;
    font-size: 12.5px;
    line-height: 1.6;
    margin: 10px 0;
  }}
  .close-modal {{
    width: 100%;
    background: var(--brown);
    color: #FFD426;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-size: 14px;
    font-weight: 900;
    cursor: pointer;
  }}
</style>
</head>
<body>
<div class="app-wrap">
  <header class="header">
    <div class="header-top">
      <div class="brand">
        <img src="data:image/png;base64,{logo_b64}" alt="스마트폰 면세점 수암점 로고" />
        <div class="brand-text">
          <span class="sub">우리동네 휴대폰 성지</span>
          <h1>스마트폰 면세점 수암점</h1>
        </div>
      </div>
      <button class="install-btn" onclick="openInstallModal()">📲 앱 설치하기</button>
    </div>
  </header>

  <section id="tab-cal" class="tab-content active">
    <div class="month-bar">
      <button onclick="changeMonth(-1)">◀</button>
      <div class="month-title">
        <div class="yr">2027년 새해 달력</div>
        <div class="mn" id="monthLabel">1월</div>
      </div>
      <button onclick="changeMonth(1)">▶</button>
    </div>

    <div class="cal-card">
      <div class="weekdays">
        <div>일</div><div>월</div><div>화</div><div>수</div><div>목</div><div>금</div><div>토</div>
      </div>
      <div class="days-grid" id="daysGrid"></div>
    </div>

    <div class="sched-card">
      <div class="sched-head">
        <h3 id="selectedDateLabel">📅 2027년 1월 1일 일정</h3>
      </div>
      <div class="quick-tags">
        <span class="qtag" onclick="quickAdd('📱 휴대폰 약정 만기 체크')">+ 휴대폰 만기</span>
        <span class="qtag" onclick="quickAdd('📺 인터넷·TV 약정 종료일')">+ 인터넷·TV 만기</span>
        <span class="qtag" onclick="quickAdd('🎂 가족 생일 / 기념일')">+ 가족 기념일</span>
      </div>
      <div class="input-row">
        <input type="text" id="memoInput" placeholder="일정이나 약정 만기일을 메모하세요" onkeypress="if(event.key==='Enter') addMemo()" />
        <button class="add-btn" onclick="addMemo()">저장</button>
      </div>
      <ul class="memo-list" id="memoList"></ul>
    </div>
  </section>

  <section id="tab-benefit" class="tab-content">
    <div class="hero-banner">
      <img src="data:image/png;base64,{logo_b64}" alt="수암산 곰돌이" />
      <h2>수암점 고객 전용 2027 VIP 혜택</h2>
      <p>단통법 폐지 이후 전국 최저가 맞춤 컨설팅을 약속합니다!</p>
    </div>

    <div class="benefit-box">
      <span class="badge b-red">🔥 인터넷 · TV 약정 종료 고객</span>
      <h4>그냥 쓰지 마세요! 최대 지원금 60만 원까지</h4>
      <p>약정이 끝났는데 그대로 쓰시면 혜택만 손해! 통신 3사(SK·KT·LGU+) 요금 비교부터 휴대폰 가족결합 할인까지 한 번에 설계해 드립니다.</p>
    </div>

    <div class="benefit-box">
      <span class="badge b-blue">📱 전국 200개 매장 돌파 휴대폰 성지</span>
      <h4>아이폰17·18 / 갤럭시 S25·S26 / 폴드·플립</h4>
      <p>최신 프리미엄폰부터 효도폰·키즈폰까지 쓰던 요금 그대로 부담 없이 체인지! 비교만 해보셔도 친절하게 상담해 드립니다.</p>
    </div>

    <div class="benefit-box">
      <span class="badge b-green">💧 생활가전 렌탈 특별 사은품</span>
      <h4>코웨이 아이콘 얼음정수기 등 렌탈 혜택</h4>
      <p>제휴카드 할인 시 월 8,400원부터 + 특별 사은금 혜택까지! 휴대폰·인터넷·TV·가전 렌탈을 수암점에서 한 번에 챙기세요.</p>
    </div>

    <div class="cta-grid">
      <a class="cta-btn cta-call" href="tel:010-2866-9800">📞 전화 상담하기</a>
      <a class="cta-btn cta-naver" href="https://naver.me/xD8nYj55" target="_blank">📍 네이버 플레이스</a>
      <a class="cta-btn cta-blog" href="https://blog.naver.com/angel100406/224303865216" target="_blank">📝 수암점 실시간 시세·블로그 보기</a>
    </div>
  </section>

  <section id="tab-store" class="tab-content">
    <div class="hero-banner">
      <img src="data:image/png;base64,{logo_b64}" alt="스마트폰 면세점 수암점" />
      <h2>스마트폰 면세점 수암점 오시는 길</h2>
      <p>경기도 안산시 상록구 원당골1길 19, 102호<br/>(수암동주민센터 앞 도보 3분 · 주차 가능)</p>
    </div>

    <div class="benefit-box">
      <h4>⏰ 영업시간 및 상담 안내</h4>
      <p>• <strong>영업시간:</strong> 오전 10:00 ~ 오후 8:00<br/>
         • <strong>상담문의:</strong> 010-2866-9800<br/>
         • <strong>주요업무:</strong> SKT·KT·LGU+·알뜰폰 / 인터넷+TV / 가전렌탈 / 복지·기초연금 할인 전문</p>
    </div>

    <div class="benefit-box">
      <h4>📲 내 스마트폰 바탕화면에 앱으로 설치하는 법</h4>
      <p><strong>1. 갤럭시 (삼성 인터넷 / 크롬):</strong><br/>
         우측 하단 또는 상단 <strong>[≡] 또는 [⋮]</strong> 메뉴 터치 → <strong>[현재 페이지 추가]</strong> 또는 <strong>[홈 화면에 추가]</strong> 선택!<br/><br/>
         <strong>2. 아이폰 (Safari 브라우저):</strong><br/>
         하단 가운데 <strong>[공유 버튼(네모 위 화살표)]</strong> 터치 → 아래로 내려서 <strong>[홈 화면에 추가]</strong> 선택!</p>
    </div>

    <div class="cta-grid">
      <a class="cta-btn cta-call" href="tel:010-2866-9800">📞 010-2866-9800</a>
      <a class="cta-btn cta-naver" href="https://naver.me/xD8nYj55" target="_blank">🗺️ 길찾기 · 리뷰</a>
    </div>
  </section>
</div>

<nav class="bottom-nav">
  <button class="nav-item active" onclick="switchTab('cal', this)">
    <span class="nav-icon">📅</span><span>2027 달력</span>
  </button>
  <button class="nav-item" onclick="switchTab('benefit', this)">
    <span class="nav-icon">🎁</span><span>수암점 혜택</span>
  </button>
  <button class="nav-item" onclick="switchTab('store', this)">
    <span class="nav-icon">🐻</span><span>매장·설치안내</span>
  </button>
</nav>

<div class="modal-bg" id="installModal" onclick="if(event.target===this) closeInstallModal()">
  <div class="modal-card">
    <img src="data:image/png;base64,{logo_b64}" alt="곰돌이 아이콘" />
    <h3 style="margin:0 0 4px;font-size:17px;font-weight:900;">폰 홈 화면에 달력 앱 설치하기</h3>
    <p style="margin:0;font-size:12px;color:#6B4C35;">설치해 두시면 인터넷 없이도 1년 내내 바로 열어볼 수 있어요!</p>
    <div id="pwaPromptArea" style="margin-top:10px;display:none;">
      <button onclick="triggerNativeInstall()" style="width:100%;background:#FFD426;border:2px solid #3B2314;border-radius:12px;padding:11px;font-weight:900;font-size:14px;cursor:pointer;">✨ 지금 바로 홈 화면에 추가하기</button>
    </div>
    <div class="step-box">
      <strong>📌 카톡에서 열었을 때 필수 Tip!</strong><br/>
      우측 하단 <strong>[⋮]</strong> → <strong>[다른 브라우저로 열기]</strong> 후 아래 방법으로 추가하세요.<br/><br/>
      • <strong>갤럭시:</strong> 우측 하단 <strong>[≡]</strong> → <strong>[현재 페이지 추가]</strong> → <strong>[홈 화면]</strong><br/>
      • <strong>아이폰:</strong> 하단 <strong>[공유 ⬆️]</strong> → <strong>[홈 화면에 추가]</strong>
    </div>
    <button class="close-modal" onclick="closeInstallModal()">확인했어요!</button>
  </div>
</div>

<script>
  const holidays2027 = {{
    "1-1": "신정",
    "2-6": "설날 연휴",
    "2-7": "설날",
    "2-8": "설날 연휴",
    "2-9": "대체공휴일",
    "3-1": "삼일절",
    "5-5": "어린이날",
    "5-13": "부처님오신날",
    "6-6": "현충일",
    "8-15": "광복절",
    "8-16": "대체공휴일",
    "9-14": "추석 연휴",
    "9-15": "추석",
    "9-16": "추석 연휴",
    "10-3": "개천절",
    "10-4": "대체공휴일",
    "10-9": "한글날",
    "10-11": "대체공휴일",
    "12-25": "크리스마스"
  }};

  let currentMonth = 0;
  let selectedKey = "1-1";
  let memos = JSON.parse(localStorage.getItem("suam_2027_memos") || "{{}}");
  let deferredPrompt = null;

  window.addEventListener('beforeinstallprompt', (e) => {{
    e.preventDefault();
    deferredPrompt = e;
    document.getElementById('pwaPromptArea').style.display = 'block';
  }});

  function triggerNativeInstall() {{
    if (deferredPrompt) {{
      deferredPrompt.prompt();
      deferredPrompt.userChoice.then(() => {{
        deferredPrompt = null;
        closeInstallModal();
      }});
    }}
  }}

  function renderCalendar() {{
    const monthLabel = document.getElementById("monthLabel");
    const daysGrid = document.getElementById("daysGrid");
    monthLabel.textContent = `${{currentMonth + 1}}월`;
    daysGrid.innerHTML = "";

    const firstDay = new Date(2027, currentMonth, 1).getDay();
    const lastDate = new Date(2027, currentMonth + 1, 0).getDate();

    for (let i = 0; i < firstDay; i++) {{
      const empty = document.createElement("div");
      daysGrid.appendChild(empty);
    }}

    for (let d = 1; d <= lastDate; d++) {{
      const key = `${{currentMonth + 1}}-${{d}}`;
      const dow = new Date(2027, currentMonth, d).getDay();
      const hol = holidays2027[key];
      const cell = document.createElement("div");
      cell.className = "day-cell";
      if (dow === 0) cell.classList.add("sun");
      if (dow === 6) cell.classList.add("sat");
      if (hol) cell.classList.add("holiday");
      if (key === selectedKey) cell.classList.add("selected");

      cell.innerHTML = `
        <span class="day-num">${{d}}</span>
        ${{hol ? `<span class="hol-name">${{hol}}</span>` : ""}}
        ${{(memos[key] && memos[key].length > 0) ? `<span class="memo-dot"></span>` : ""}}
      `;
      cell.onclick = () => selectDate(key);
      daysGrid.appendChild(cell);
    }}
    renderMemos();
  }}

  function selectDate(key) {{
    selectedKey = key;
    const [m, d] = key.split("-");
    const hol = holidays2027[key] ? ` (${{holidays2027[key]}})` : "";
    document.getElementById("selectedDateLabel").textContent = `📅 2027년 ${{m}}월 ${{d}}일${{hol}} 일정`;
    renderCalendar();
  }}

  function renderMemos() {{
    const list = document.getElementById("memoList");
    const items = memos[selectedKey] || [];
    if (items.length === 0) {{
      list.innerHTML = `<li style="text-align:center;font-size:12px;color:#9C826B;padding:10px 0;">등록된 일정이 없습니다. 위 태그나 입력창으로 메모해 보세요!</li>`;
      return;
    }}
    list.innerHTML = items.map((txt, idx) => `
      <li class="memo-item">
        <span>${{txt}}</span>
        <button class="del-btn" onclick="deleteMemo(${{idx}})">삭제</button>
      </li>
    `).join("");
  }}

  function addMemo() {{
    const input = document.getElementById("memoInput");
    const val = input.value.trim();
    if (!val) return;
    if (!memos[selectedKey]) memos[selectedKey] = [];
    memos[selectedKey].push(val);
    localStorage.setItem("suam_2027_memos", JSON.stringify(memos));
    input.value = "";
    renderCalendar();
  }}

  function quickAdd(text) {{
    if (!memos[selectedKey]) memos[selectedKey] = [];
    memos[selectedKey].push(text);
    localStorage.setItem("suam_2027_memos", JSON.stringify(memos));
    renderCalendar();
  }}

  function deleteMemo(idx) {{
    memos[selectedKey].splice(idx, 1);
    localStorage.setItem("suam_2027_memos", JSON.stringify(memos));
    renderCalendar();
  }}

  function changeMonth(delta) {{
    currentMonth = (currentMonth + delta + 12) % 12;
    selectDate(`${{currentMonth + 1}}-1`);
  }}

  function switchTab(tabId, btn) {{
    document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
    document.getElementById(`tab-${{tabId}}`).classList.add("active");
    document.querySelectorAll(".nav-item").forEach(el => el.classList.remove("active"));
    btn.classList.add("active");
  }}

  function openInstallModal() {{
    document.getElementById("installModal").classList.add("open");
  }}
  function closeInstallModal() {{
    document.getElementById("installModal").classList.remove("open");
  }}

  renderCalendar();
</script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("FILE_READY")