"""README 그림(만들어 온 흐름도, 연도별 타임라인)을 라이트·다크로 만든다.
실행: python3 assets/make_diagrams.py
"""
from pathlib import Path

ACCENT = "#FF7A1A"
FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Apple SD Gothic Neo', 'Pretendard', 'Noto Sans KR', 'Segoe UI', sans-serif"
THEMES = {
    "dark": dict(bg="#1C1C1E", box="#2C2C2E", line="#3A3A3C", text="#F5F5F7", sub="#98989D", bar="#48484A"),
    "light": dict(bg="#F2F2F7", box="#FFFFFF", line="#D1D1D6", text="#1D1D1F", sub="#6E6E73", bar="#C7C7CC"),
}


def head(w, h, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<style>text {{ font-family: {FONT}; }}</style>')


# ── 1. 강의실에서 학생 화면까지 ──────────────────────────────
NODES = [
    ("녹화 앱", "강의실 장비 제어", "Electron, Rust, C#"),
    ("업로드·변환 서버", "받고, 검증하고, 변환", "Node.js, ffmpeg"),
    ("전송·스트리밍", "CDN과 실시간 연결", "CDN, WebSocket, RTSP"),
    ("웹 서비스", "LMS, 영상 CMS, 결제", "PHP, React, Next.js"),
    ("모바일 앱", "학생과 선생님용", "React Native, Flutter"),
]


def pipeline(theme):
    t = THEMES[theme]
    W, H = 1200, 330
    bw, gap, x0, y0, bh = 200, 40, 20, 24, 104
    out = [head(W, H, "강의실에서 학생 화면까지",
                "녹화 앱, 업로드·변환 서버, 전송·스트리밍, 웹 서비스, 모바일 앱으로 이어지는 교육 영상 플랫폼 흐름. 그 아래 AI 자막·번역과 운영이 받친다."),
           f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>',
           f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{ACCENT}"/></marker></defs>']
    for i, (name, what, tech) in enumerate(NODES):
        x = x0 + i * (bw + gap)
        out.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="12" fill="{t["box"]}" stroke="{t["line"]}"/>')
        out.append(f'<text x="{x + 18}" y="{y0 + 36}" font-size="18" font-weight="700" fill="{t["text"]}">{name}</text>')
        out.append(f'<text x="{x + 18}" y="{y0 + 62}" font-size="14" fill="{t["sub"]}">{what}</text>')
        out.append(f'<text x="{x + 18}" y="{y0 + 86}" font-size="13" fill="{ACCENT}">{tech}</text>')
        if i < len(NODES) - 1:
            ax = x + bw + 6
            out.append(f'<line x1="{ax}" y1="{y0 + bh / 2}" x2="{ax + gap - 14}" y2="{y0 + bh / 2}" stroke="{ACCENT}" stroke-width="2" marker-end="url(#a)"/>')

    # AI 자막·번역: 변환 서버 ~ 웹 서비스 아래
    ax1 = x0 + 1 * (bw + gap)
    ax2 = x0 + 3 * (bw + gap) + bw
    ay = y0 + bh + 34
    for i in (1, 3):
        cx = x0 + i * (bw + gap) + bw / 2
        out.append(f'<line x1="{cx}" y1="{y0 + bh}" x2="{cx}" y2="{ay}" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    out.append(f'<rect x="{ax1}" y="{ay}" width="{ax2 - ax1}" height="58" rx="12" fill="none" stroke="{ACCENT}" stroke-width="1.5"/>')
    out.append(f'<text x="{ax1 + 18}" y="{ay + 36}" font-size="16" font-weight="700" fill="{t["text"]}">AI 자막·번역</text>')
    out.append(f'<text x="{ax1 + 140}" y="{ay + 36}" font-size="14" fill="{t["sub"]}">음성 인식으로 자막을 만들고, LLM 으로 여러 언어로 옮깁니다</text>')

    # 운영: 전체 아래
    oy = ay + 58 + 16
    out.append(f'<rect x="{x0}" y="{oy}" width="{W - 2 * x0}" height="58" rx="12" fill="{t["box"]}" stroke="{t["line"]}"/>')
    out.append(f'<text x="{x0 + 18}" y="{oy + 36}" font-size="16" font-weight="700" fill="{t["text"]}">운영</text>')
    out.append(f'<text x="{x0 + 80}" y="{oy + 36}" font-size="14" fill="{t["sub"]}">개발서버에서 먼저 시험하고 운영서버에 반영합니다. 보안 점검, 서버 관제 봇, 고객 문의 대응까지 맡습니다.</text>')
    out.append("</svg>")
    return "\n".join(out)


# ── 2. 연도별 타임라인 ──────────────────────────────────────
YEARS = [
    (2021, 302, "디자인 졸업 전시 앱,", "첫 실무 시작"),
    (2022, 763, "학원용 LMS", "개발 시작"),
    (2023, 1709, "학생 앱,", "결제·정산 시스템"),
    (2024, 1038, "의대 실기 시험", "녹화·채점 시스템"),
    (2025, 892, "AI 자막 서버,", "대학 맞춤 영상 CMS"),
    (2026, 5870, "AI 와 함께 일하기,", "실시간 자막·번역"),
]


def timeline(theme):
    t = THEMES[theme]
    W, H = 1200, 300
    col = (W - 40) / len(YEARS)
    base, top = 176, 40
    peak = max(c for _, c, *_ in YEARS)
    out = [head(W, H, "연도별 깃허브 기여와 한 일",
                "2021년 302회에서 2026년 5,870회까지 해마다의 깃허브 기여 수와 그해 주로 만든 것."),
           f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>',
           f'<line x1="20" y1="{base}" x2="{W - 20}" y2="{base}" stroke="{t["line"]}"/>']
    for i, (y, c, l1, l2) in enumerate(YEARS):
        cx = 20 + col * i + col / 2
        h = max(4, (base - top) * c / peak)
        last = i == len(YEARS) - 1
        fill = ACCENT if last else t["bar"]
        out.append(f'<rect x="{cx - 28}" y="{base - h}" width="56" height="{h}" rx="6" fill="{fill}"/>')
        out.append(f'<text x="{cx}" y="{base - h - 10}" font-size="14" font-weight="600" fill="{t["text"] if last else t["sub"]}" text-anchor="middle">{c:,}</text>')
        out.append(f'<text x="{cx}" y="{base + 30}" font-size="17" font-weight="700" fill="{t["text"]}" text-anchor="middle">{y}</text>')
        out.append(f'<text x="{cx}" y="{base + 56}" font-size="14" fill="{t["sub"]}" text-anchor="middle">{l1}</text>')
        out.append(f'<text x="{cx}" y="{base + 76}" font-size="14" fill="{t["sub"]}" text-anchor="middle">{l2}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ── 좁은 화면(모바일)용 세로 그림 ──────────────────────────
def pipeline_narrow(theme):
    t = THEMES[theme]
    W, x0, bh, gap = 420, 16, 84, 28
    y = 16
    body = [f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{ACCENT}"/></marker></defs>']
    for i, (name, what, tech) in enumerate(NODES):
        body.append(f'<rect x="{x0}" y="{y}" width="{W - 2 * x0}" height="{bh}" rx="12" fill="{t["box"]}" stroke="{t["line"]}"/>')
        body.append(f'<text x="{x0 + 18}" y="{y + 32}" font-size="18" font-weight="700" fill="{t["text"]}">{name}</text>')
        body.append(f'<text x="{x0 + 18}" y="{y + 58}" font-size="14" fill="{t["sub"]}">{what}</text>')
        body.append(f'<text x="{W - x0 - 18}" y="{y + 32}" font-size="13" fill="{ACCENT}" text-anchor="end">{tech}</text>')
        y += bh
        if i < len(NODES) - 1:
            body.append(f'<line x1="{W / 2}" y1="{y + 4}" x2="{W / 2}" y2="{y + gap - 6}" stroke="{ACCENT}" stroke-width="2" marker-end="url(#a)"/>')
            y += gap
    y += 20
    boxes = [("AI 자막·번역", ["음성 인식으로 자막을 만들고,", "LLM 으로 여러 언어로 옮깁니다."], True),
             ("운영", ["개발서버에서 먼저 시험하고 반영합니다.", "보안 점검, 서버 관제 봇,", "고객 문의 대응까지 맡습니다."], False)]
    for title, lines, ai in boxes:
        h = 48 + 22 * len(lines)
        style = f'fill="none" stroke="{ACCENT}" stroke-width="1.5"' if ai else f'fill="{t["box"]}" stroke="{t["line"]}"'
        body.append(f'<rect x="{x0}" y="{y}" width="{W - 2 * x0}" height="{h}" rx="12" {style}/>')
        body.append(f'<text x="{x0 + 18}" y="{y + 32}" font-size="16" font-weight="700" fill="{t["text"]}">{title}</text>')
        for j, ln in enumerate(lines):
            body.append(f'<text x="{x0 + 18}" y="{y + 58 + 22 * j}" font-size="14" fill="{t["sub"]}">{ln}</text>')
        y += h + 14
    H = y + 2
    return "\n".join([head(W, H, "강의실에서 학생 화면까지", "녹화 앱에서 모바일 앱까지 이어지는 교육 영상 플랫폼 흐름. 그 아래 AI 자막·번역과 운영."),
                      f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>', *body, "</svg>"])


def timeline_narrow(theme):
    t = THEMES[theme]
    W, row, bx, bmax = 420, 62, 84, 230
    peak = max(c for _, c, *_ in YEARS)
    H = 20 + row * len(YEARS) + 8
    out = [head(W, H, "연도별 깃허브 기여와 한 일", "2021년 302회에서 2026년 5,870회까지 해마다의 깃허브 기여 수와 그해 주로 만든 것."),
           f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>']
    for i, (y, c, l1, l2) in enumerate(YEARS):
        top = 20 + row * i
        last = i == len(YEARS) - 1
        w = max(6, bmax * c / peak)
        out.append(f'<text x="20" y="{top + 20}" font-size="17" font-weight="700" fill="{t["text"]}">{y}</text>')
        out.append(f'<rect x="{bx}" y="{top + 7}" width="{w}" height="16" rx="5" fill="{ACCENT if last else t["bar"]}"/>')
        out.append(f'<text x="{bx + w + 8}" y="{top + 20}" font-size="14" font-weight="600" fill="{t["text"] if last else t["sub"]}">{c:,}</text>')
        out.append(f'<text x="{bx}" y="{top + 44}" font-size="14" fill="{t["sub"]}">{l1} {l2}</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    here = Path(__file__).parent
    for th in THEMES:
        (here / f"flow-{th}.svg").write_text(pipeline(th), encoding="utf-8")
        (here / f"timeline-{th}.svg").write_text(timeline(th), encoding="utf-8")
        (here / f"flow-narrow-{th}.svg").write_text(pipeline_narrow(th), encoding="utf-8")
        (here / f"timeline-narrow-{th}.svg").write_text(timeline_narrow(th), encoding="utf-8")
    print("ok")
