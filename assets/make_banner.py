"""프로필 배너(라이트·다크) SVG 를 만든다. 실행: python3 assets/make_banner.py

맥북 화면 위쪽 가장자리를 그린다. 노치가 한 번 펼쳐지며
Relax 처럼 양쪽 날개에 이름과 한 줄 소개를 보여 준다.
"""
import base64
from pathlib import Path

W, H = 1200, 250
CX = W // 2
NOTCH_H = 38
CLOSED_HALF = 100   # 닫힌 노치 가운데 판의 절반 폭
OPEN_HALF = 330     # 펼친 노치 가운데 판의 절반 폭
ACCENT = "#FF7A1A"

SERIF = base64.b64encode((Path(__file__).parent / "fonts" / "instrument-serif-italic-subset.woff2").read_bytes()).decode()
SERIF_FACE = f"@font-face {{ font-family: 'ISerif'; font-style: italic; src: url(data:font/woff2;base64,{SERIF}) format('woff2'); }}"

THEMES = {
    "dark": {"wall": "#1C1C1E", "title": "#F5F5F7", "sub": "#8E8E93"},
    "light": {"wall": "#E5E5EA", "title": "#1D1D1F", "sub": "#6E6E73"},
}

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Apple SD Gothic Neo', 'Pretendard', 'Noto Sans KR', 'Segoe UI', sans-serif"

# 노치 왼쪽 끝 조각(오른쪽 끝이 x=0). 위쪽 귀(안으로 굽은 이음새)와 아래 둥근 모서리.
CAP = (
    f"M -27 0 Q -19 0 -19 7 L -19 {NOTCH_H - 13} "
    f"Q -19 {NOTCH_H} -6 {NOTCH_H} L 2 {NOTCH_H} L 2 0 Z"
)

# 자는 고양이(웅크린 모양). 원점 기준 약 24×16.
CAT = f"""
<g fill="{ACCENT}">
  <path d="M1 16 Q1 6 10 6 L15 6 Q23 6 23 16 Z"/>
  <path d="M3.5 9 L5 2.5 L9 6.5 Z"/>
  <path d="M10 6.5 L13.5 2.5 L14.5 8 Z"/>
  <path d="M22 15 Q27 15 26 10" fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-linecap="round"/>
</g>
<g fill="none" stroke="#000" stroke-width="1.3" stroke-linecap="round">
  <path d="M5 11 Q6.3 12.3 7.6 11"/>
  <path d="M10 11 Q11.3 12.3 12.6 11"/>
  <path d="M7.4 13.6 Q8.1 14.6 8.8 13.6 Q9.5 14.6 10.2 13.6" stroke-width="1.1"/>
</g>
"""


def build(theme: str) -> str:
    t = THEMES[theme]
    scale = OPEN_HALF / CLOSED_HALF
    shift = OPEN_HALF - CLOSED_HALF
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">jobok</title>
<desc id="d">맥북 노치가 펼쳐지며 이름과 '작은 앱 수집 중'을 보여 주는 배너. 쓰는 사람의 하루를 조금 가볍게.</desc>
<style>
  .mid {{ transform-box: fill-box; transform-origin: center; transform: scaleX({scale:.4f});
          animation: mid .7s 1.6s cubic-bezier(.2,.9,.25,1.08) both; }}
  .capL {{ transform: translate({CX - OPEN_HALF}px, 0); animation: capL .7s 1.6s cubic-bezier(.2,.9,.25,1.08) both; }}
  .capR {{ transform: translate({CX + OPEN_HALF}px, 0) scaleX(-1); animation: capR .7s 1.6s cubic-bezier(.2,.9,.25,1.08) both; }}
  .wing {{ animation: fade .45s 2.25s ease-out both; }}
  .reveal {{ animation: fade 1.2s 2.7s ease-out both; }}
  @keyframes mid  {{ from {{ transform: scaleX(1); }} }}
  @keyframes capL {{ from {{ transform: translate({CX - CLOSED_HALF}px, 0); }} }}
  @keyframes capR {{ from {{ transform: translate({CX + CLOSED_HALF}px, 0) scaleX(-1); }} }}
  @keyframes fade {{ from {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .mid, .capL, .capR, .wing, .reveal {{ animation: none; }}
  }}
  {SERIF_FACE}
  text {{ font-family: {FONT}; }}
  .en {{ font-family: 'ISerif', 'Instrument Serif', Georgia, serif; font-style: italic; }}
</style>
<rect width="{W}" height="{H}" fill="{t['wall']}"/>

<g fill="#000">
  <rect class="mid" x="{CX - CLOSED_HALF}" y="0" width="{CLOSED_HALF * 2}" height="{NOTCH_H}"/>
  <path class="capL" d="{CAP}"/>
  <path class="capR" d="{CAP}"/>
</g>
<circle cx="{CX}" cy="{NOTCH_H / 2}" r="4.5" fill="#15151a"/>
<circle cx="{CX}" cy="{NOTCH_H / 2}" r="2" fill="#23232b"/>

<g class="wing">
  <g transform="translate({CX - OPEN_HALF + 6}, 10)">{CAT}</g>
  <text x="{CX - OPEN_HALF + 42}" y="25" font-size="20" class="en" fill="#F5F5F7">jobok</text>
  <circle cx="{CX + OPEN_HALF - 126}" cy="20" r="3.5" fill="{ACCENT}"/>
  <text x="{CX + OPEN_HALF - 6}" y="25" font-size="14" fill="#C7C7CC" text-anchor="end">작은 앱 수집 중</text>
</g>

<g class="reveal"><text x="{CX}" y="150" font-size="46" font-weight="700" fill="{t['title']}" text-anchor="middle" letter-spacing="-0.5">쓰는 사람의 하루를 조금 가볍게</text>
<text x="{CX}" y="198" font-size="31" class="en" fill="{t['sub']}" text-anchor="middle" letter-spacing="0.3">small things, made slowly, for someone.</text></g>
</svg>
"""


if __name__ == "__main__":
    here = Path(__file__).parent
    for name in ["dark"]:  # 신비주의 콘셉트: 라이트 모드에서도 어두운 배너만 쓴다
        (here / "notch-v5.svg").write_text(build(name), encoding="utf-8")
        print("wrote", here / "notch-v5.svg")
