"""프로필 배너 SVG(notch-v7.svg)를 만든다. 실행: python3 assets/make_banner.py

맥북 화면 위쪽 가장자리를 그린다. 닫힌 노치가 천천히 펼쳐지며
양쪽 날개에 이름과 한 줄을 보여 주고, 마지막에 문구가 떠오른다.

글꼴: SUIT(OFL). 배너에 쓰는 글자만 잘라 assets/fonts/ 에 두고 SVG 안에 넣는다.
문구를 바꾸면 fonttools 가 있는 파이썬으로 실행해 글꼴 조각을 다시 만든다.
(SUIT 원본: ~/Library/Fonts/SUIT-*.otf 또는 SUIT_DIR 환경변수)
"""
import base64
import os
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "notch-v7.svg"

W, H = 1200, 250
CX = W // 2
NOTCH_H = 38
CLOSED_HALF = 100   # 닫힌 노치 가운데 판의 절반 폭
OPEN_HALF = 330     # 펼친 노치 가운데 판의 절반 폭
ACCENT = "#FF7A1A"

WALL, TITLE_C, SUB_C = "#1C1C1E", "#F5F5F7", "#8E8E93"

NAME = "jobok"
STATUS = "작은 앱 수집 중"
LINE1 = "매끄러운 줄거리도, 빈틈없는 지도도, 특별한 무기도 없지만"
LINE2 = "그럼에도"

# 굵기별로 쓰는 글자
WEIGHTS = {
    700: ("SUIT-Bold.otf", LINE2),
    600: ("SUIT-SemiBold.otf", NAME),
    400: ("SUIT-Regular.otf", STATUS + LINE1),
}
FALLBACK = "-apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Pretendard', 'Noto Sans KR', 'Segoe UI', sans-serif"


def font_piece(weight: int) -> Path:
    """굵기별 글꼴 조각. fonttools 와 SUIT 원본이 있으면 새로 자른다."""
    src_name, text = WEIGHTS[weight]
    piece = HERE / "fonts" / f"suit-{weight}-subset.woff2"
    src = Path(os.environ.get("SUIT_DIR", Path.home() / "Library/Fonts")) / src_name
    try:
        from fontTools import subset
    except ImportError:
        subset = None
    if subset and src.exists():
        piece.parent.mkdir(exist_ok=True)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga"]
        font = subset.load_font(str(src), opts)
        sub = subset.Subsetter(opts)
        sub.populate(text=text + " ")
        sub.subset(font)
        subset.save_font(font, str(piece), opts)
    if not piece.exists():
        raise SystemExit(f"글꼴 조각이 없습니다: {piece}. fonttools 와 SUIT 원본으로 실행하세요.")
    return piece


def font_faces() -> str:
    faces = []
    for w in WEIGHTS:
        b64 = base64.b64encode(font_piece(w).read_bytes()).decode()
        faces.append(f"@font-face {{ font-family: 'SUITB'; font-weight: {w}; src: url(data:font/woff2;base64,{b64}) format('woff2'); }}")
    return "\n  ".join(faces)


# 노치 왼쪽 끝 조각(오른쪽 끝이 x=0). 위쪽 귀(안으로 굽은 이음새)와 아래 둥근 모서리.
CAP = (
    f"M -27 0 Q -19 0 -19 7 L -19 {NOTCH_H - 13} "
    f"Q -19 {NOTCH_H} -6 {NOTCH_H} L 2 {NOTCH_H} L 2 0 Z"
)

# 자는 고양이(웅크린 모양). 원점 기준 약 24×16. 감은 눈과 ω 입.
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

EASE = "cubic-bezier(.2,.9,.25,1.08)"


def build() -> str:
    scale = OPEN_HALF / CLOSED_HALF
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">jobok</title>
<desc id="d">닫혀 있던 맥북 노치가 천천히 열리며 이름과 '{STATUS}'을 보여 주는 배너. {LINE1}, {LINE2}.</desc>
<style>
  {font_faces()}
  text {{ font-family: 'SUITB', {FALLBACK}; }}
  .mid {{ transform-box: fill-box; transform-origin: center; transform: scaleX({scale:.4f});
          animation: mid .7s 1.6s {EASE} both; }}
  .capL {{ transform: translate({CX - OPEN_HALF}px, 0); animation: capL .7s 1.6s {EASE} both; }}
  .capR {{ transform: translate({CX + OPEN_HALF}px, 0) scaleX(-1); animation: capR .7s 1.6s {EASE} both; }}
  .wing {{ animation: fade .45s 2.25s ease-out both; }}
  .reveal1 {{ animation: fade 1.2s 2.7s ease-out both; }}
  .reveal2 {{ animation: fade 1.4s 4.0s ease-out both; }}
  @keyframes mid  {{ from {{ transform: scaleX(1); }} }}
  @keyframes capL {{ from {{ transform: translate({CX - CLOSED_HALF}px, 0); }} }}
  @keyframes capR {{ from {{ transform: translate({CX + CLOSED_HALF}px, 0) scaleX(-1); }} }}
  @keyframes fade {{ from {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .mid, .capL, .capR, .wing, .reveal1, .reveal2 {{ animation: none; }}
  }}
</style>
<rect width="{W}" height="{H}" fill="{WALL}"/>

<g fill="#000">
  <rect class="mid" x="{CX - CLOSED_HALF}" y="0" width="{CLOSED_HALF * 2}" height="{NOTCH_H}"/>
  <path class="capL" d="{CAP}"/>
  <path class="capR" d="{CAP}"/>
</g>
<circle cx="{CX}" cy="{NOTCH_H / 2}" r="4.5" fill="#15151a"/>
<circle cx="{CX}" cy="{NOTCH_H / 2}" r="2" fill="#23232b"/>

<g class="wing">
  <g transform="translate({CX - OPEN_HALF + 6}, 10)">{CAT}</g>
  <text x="{CX - OPEN_HALF + 42}" y="25" font-size="15" font-weight="600" fill="#F5F5F7">{NAME}</text>
  <circle cx="{CX + OPEN_HALF - 126}" cy="20" r="3.5" fill="{ACCENT}"/>
  <text x="{CX + OPEN_HALF - 6}" y="25" font-size="14" font-weight="400" fill="#C7C7CC" text-anchor="end">{STATUS}</text>
</g>

<text class="reveal1" x="{CX}" y="122" font-size="27" font-weight="400" fill="{SUB_C}" text-anchor="middle" letter-spacing="-0.2">{LINE1}</text>
<text class="reveal2" x="{CX}" y="190" font-size="48" font-weight="700" fill="{TITLE_C}" text-anchor="middle" letter-spacing="-0.5">{LINE2}</text>
</svg>
"""


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print("wrote", OUT)
