"""
Generates theme-aware self-contained SMIL-animated hero SVGs (`dark.svg` & `light.svg`)
featuring Ansh Tiwari's real photograph converted into an SVG ASCII/character portrait
framed inside a Mark LXXXV Stark HUD — zero JavaScript, zero CSS keyframes, zero embedded raster photo.
"""

from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image
from scipy.ndimage import (
    binary_closing,
    binary_fill_holes,
    binary_opening,
    gaussian_filter,
    sobel,
)

ROOT = Path(__file__).resolve().parent
PHOTO_PATH = Path(r"C:\Users\NK321WS\Downloads\Telegram Desktop\photo_2026-12-21_00-29-34.jpg")
AVATAR_OUT = Path(r"D:\ansh-resume-studio\profile_avatar_clean.jpg")

STACK_ROWS: List[List[Tuple[str, str]]] = [
    [
        ("Python", "cyan"),
        ("TypeScript", "blue"),
        ("JavaScript", "gold"),
        ("C++", "red"),
        ("Java", "amber"),
        ("SQL", "emerald"),
    ],
    [
        ("React 19", "cyan"),
        ("Next.js", "slate"),
        ("Node.js", "emerald"),
        ("Express", "slate"),
        ("FastAPI", "cyan"),
        ("Bun", "amber"),
    ],
    [
        ("PostgreSQL", "blue"),
        ("Qdrant", "red"),
        ("MongoDB", "emerald"),
        ("SQLite", "cyan"),
        ("Prisma ORM", "slate"),
        ("Inngest", "amber"),
    ],
    [
        ("LangGraph", "gold"),
        ("MCP", "cyan"),
        ("WebRTC", "emerald"),
        ("Docker", "blue"),
        ("Kubernetes", "blue"),
        ("GitHub CI/CD", "slate"),
    ],
]

PROJECTS = [
    ("OutboundOS", "Self-hosted multi-inbox outreach & deliverability OS"),
    ("Voice AI Interviewer", "Real-time WebM audio technical interviewer + Prisma"),
    ("Event-Driven RAG", "Async Inngest + Qdrant vector indexing pipeline"),
    ("Cloud AI Harness", "Concurrent coding-agent sandbox orchestrator"),
]

ROLES = [
    "AI & Agentic Systems Engineer",
    "Full-Stack Software Engineer",
    "Backend & Cloud Systems Builder",
]

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg0": "#030712",
        "bg1": "#07111F",
        "bg2": "#0F0A14",
        "shellFill": "#070D19",
        "topbarFill": "#0B1324",
        "panelFill": "#0F172A",
        "panelOpacity": "0.52",
        "panelStroke": "#22D3EE",
        "panelStrokeOp": "0.28",
        "rightStroke": "#38BDF8",
        "gridColor": "#22D3EE",
        "gridOp": "0.06",
        "asciiBright": "#E0F2FE",
        "asciiMid": "#38BDF8",
        "asciiEdge": "#FBBF24",
        "scanColor": "#22D3EE",
        "scanOp": "0.20",
        "titleColor": "#F8FAFC",
        "textMain": "#F1F5F9",
        "textSub": "#CBD5E1",
        "textMuted": "#94A3B8",
        "accentCyan": "#22D3EE",
        "accentBlue": "#60A5FA",
        "accentGold": "#FBBF24",
        "accentRed": "#DC2626",
        "accentEmerald": "#10B981",
        "pillBg": "#0B1220",
        "pillBgOp": "0.78",
        "pillStrokeOp": "0.38",
        "pillText": "#E2E8F0",
        "divider": "#1E293B",
        "reactorBg": "#061322",
        "arcGlow": "#22D3EE",
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F4F8FF",
        "bg2": "#EEF4FF",
        "shellFill": "#FFFFFF",
        "topbarFill": "#F1F5F9",
        "panelFill": "#FFFFFF",
        "panelOpacity": "0.80",
        "panelStroke": "#2563EB",
        "panelStrokeOp": "0.24",
        "rightStroke": "#0EA5E9",
        "gridColor": "#2563EB",
        "gridOp": "0.05",
        "asciiBright": "#0F172A",
        "asciiMid": "#1D4ED8",
        "asciiEdge": "#B45309",
        "scanColor": "#0284C7",
        "scanOp": "0.14",
        "titleColor": "#0F172A",
        "textMain": "#0F172A",
        "textSub": "#334155",
        "textMuted": "#475569",
        "accentCyan": "#0284C7",
        "accentBlue": "#2563EB",
        "accentGold": "#D97706",
        "accentRed": "#B91C1C",
        "accentEmerald": "#059669",
        "pillBg": "#F8FAFC",
        "pillBgOp": "0.94",
        "pillStrokeOp": "0.34",
        "pillText": "#1E293B",
        "divider": "#E2E8F0",
        "reactorBg": "#082032",
        "arcGlow": "#0284C7",
    },
}


def extract_ascii_portrait_rows(cols: int = 66, rows_count: int = 36, dark_ink_mode: bool = False) -> List[str]:
    im = Image.open(PHOTO_PATH).convert("RGB")
    avatar = im.crop((205, 255, 815, 865)).resize((800, 800), Image.Resampling.LANCZOS)
    avatar.save(AVATAR_OUT, quality=95)

    p_im = im.crop((225, 290, 775, 855)).resize((220, 220), Image.Resampling.LANCZOS)
    arr = np.asarray(p_im, dtype=np.float32)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b

    yy, xx = np.mgrid[0:220, 0:220]
    scale = 220.0 / 180.0
    ang = np.deg2rad(-12)
    dx = xx - 77.0 * scale
    dy = yy - 72.0 * scale
    rx_rot = dx * np.cos(ang) + dy * np.sin(ang)
    ry_rot = -dx * np.sin(ang) + dy * np.cos(ang)
    head_ell = (rx_rot / (40.0 * scale)) ** 2 + (ry_rot / (49.0 * scale)) ** 2 <= 1.0

    left_edge = np.interp(yy / scale, [104, 134, 179], [57, 47, 16]) * scale
    right_edge = np.interp(yy / scale, [104, 128, 179], [114, 144, 175]) * scale
    neck_torso = (yy >= 98 * scale) & (xx >= left_edge) & (xx <= right_edge)
    is_neck = (yy >= 96 * scale) & (yy <= 136 * scale) & (xx >= 58 * scale) & (xx <= 112 * scale)
    is_polo = neck_torso & (lum > 144) & (r > b + 12)
    torso_core = (yy >= 122 * scale) & (xx >= left_edge + 6 * scale) & (xx <= right_edge - 6 * scale) & (lum > 95)

    fg = head_ell | is_neck | is_polo | torso_core
    fg[(xx > 115 * scale) & (yy < 108 * scale)] = False
    fg[(xx < 36 * scale) & (yy < 134 * scale)] = False

    fg = binary_opening(fg, iterations=1)
    fg = binary_closing(fg, iterations=4)
    fg = binary_fill_holes(fg)
    alpha = gaussian_filter(fg.astype(np.float32), sigma=2.0)
    fade_start = int(158 * scale)
    alpha[fade_start:220, :] *= np.linspace(1.0, 0.0, 220 - fade_start)[:, None]

    # Local contrast enhancement (unsharp luminance) so eyes, brows, smile & nose stay crystal sharp!
    blurred = gaussian_filter(lum, sigma=6.0)
    lum_sharp = np.clip(lum + 1.15 * (lum - blurred), 0, 255)

    # Edge detection ONLY for silhouette rim & collar seam clarity
    alpha_edge = np.hypot(sobel(alpha, axis=1), sobel(alpha, axis=0))

    lum_grid = np.asarray(
        Image.fromarray(lum_sharp.astype(np.uint8)).resize((cols, rows_count), Image.Resampling.BILINEAR),
        dtype=np.float32,
    )
    alpha_grid = np.asarray(
        Image.fromarray(np.clip(alpha * 255.0, 0, 255).astype(np.uint8)).resize((cols, rows_count), Image.Resampling.BILINEAR),
        dtype=np.float32,
    ) / 255.0
    rim_grid = np.asarray(
        Image.fromarray(np.clip(alpha_edge * 180.0, 0, 255).astype(np.uint8)).resize((cols, rows_count), Image.Resampling.BILINEAR),
        dtype=np.float32,
    )

    # Normalize luminance across foreground only (2nd -> 98th percentile contrast stretch)
    fg_vals = lum_grid[alpha_grid > 0.55]
    p_low = float(np.percentile(fg_vals, 4)) if fg_vals.size else 20.0
    p_high = float(np.percentile(fg_vals, 96)) if fg_vals.size else 235.0
    span = max(20.0, p_high - p_low)

    # Classic Terminal Portrait Mapping (Bright pixels = bright @#%*, Dark features = subtle .: )
    # -> Preserves eyes, brows, mustache, and hair naturally as expressive dark contrast inside glowing face!
    ramp = " .·:+*#%@"
    ascii_lines: List[str] = []
    for r_idx in range(rows_count):
        chars = []
        for c_idx in range(cols):
            a = alpha_grid[r_idx, c_idx]
            if a < 0.28:
                chars.append(" ")
                continue
            norm_l = np.clip((lum_grid[r_idx, c_idx] - p_low) / span, 0.0, 1.0)
            if dark_ink_mode:
                norm_l = 1.0 - norm_l
            rim_boost = min(0.35, rim_grid[r_idx, c_idx] / 255.0)
            tone = np.clip(norm_l * 0.92 + rim_boost, 0.08, 1.0) * min(1.0, a * 1.15)
            idx = min(len(ramp) - 1, max(1, int(round(tone * (len(ramp) - 1)))))
            chars.append(ramp[idx])
        ascii_lines.append("".join(chars))
    return ascii_lines


def build_ascii_svg(lines: List[str], t: Dict[str, str]) -> str:
    out = []
    start_y = 126
    step_y = 8.1
    for idx, line in enumerate(lines):
        if not line.strip():
            continue
        y = round(start_y + idx * step_y, 1)
        delay = round(0.03 + idx * 0.02, 3)
        col = t["asciiBright"] if idx <= 24 else t["asciiMid"]
        esc_line = html.escape(line)
        out.append(
            f'<text x="244" y="{y}" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="7.6" letter-spacing="0.25" fill="{col}" xml:space="preserve">'
            f'{esc_line}<animate attributeName="opacity" values="0;0.96" dur="0.20s" begin="{delay}s" fill="freeze"/>'
            f"</text>"
        )
    return "\n      ".join(out)


def build_stack_pills(t: Dict[str, str]) -> str:
    dot_colors = {
        "cyan": t["accentCyan"],
        "blue": t["accentBlue"],
        "gold": t["accentGold"],
        "amber": "#F59E0B",
        "red": t["accentRed"],
        "emerald": t["accentEmerald"],
        "slate": t["textMuted"],
    }
    pills = []
    start_x = 502
    max_right = 1130
    y = 294
    for row in STACK_ROWS:
        x = start_x
        for label, col_key in row:
            w = max(56, len(label) * 7.8 + 26)
            if x + w > max_right:
                break
            col = dot_colors[col_key]
            esc_lbl = html.escape(label)
            pills.append(
                f"""
    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="{w:.0f}" height="25" rx="6" fill="{t['pillBg']}" fill-opacity="{t['pillBgOp']}" stroke="{col}" stroke-opacity="{t['pillStrokeOp']}" stroke-width="1"/>
      <circle cx="11" cy="12.5" r="3" fill="{col}">
        <animate attributeName="opacity" values="0.65;1;0.65" dur="3.4s" repeatCount="indefinite"/>
      </circle>
      <text x="20" y="16.5" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="600" fill="{t['pillText']}">{esc_lbl}</text>
    </g>""".strip()
            )
            x += w + 8
        y += 33
    return "\n    ".join(pills)


def build_roles_smil(t: Dict[str, str]) -> str:
    items = []
    dur_total = 9
    timelines = [
        ("0;0.30;0.333;0.967;1", "1;1;0;0;1", "1"),
        ("0;0.30;0.333;0.633;0.667;1", "0;0;1;1;0;0", "0"),
        ("0;0.633;0.667;0.967;1", "0;0;1;1;0", "0"),
    ]
    for idx, role in enumerate(ROLES):
        esc_role = html.escape(role)
        kt, vals, init_op = timelines[idx]
        items.append(
            f'<text x="612" y="172" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="14" font-weight="700" fill="{t["accentCyan"]}" opacity="{init_op}">'
            f'{esc_role}<animate attributeName="opacity" keyTimes="{kt}" values="{vals}" dur="{dur_total}s" repeatCount="indefinite"/>'
            f"</text>"
        )
    return "\n    ".join(items)


def build_projects_rows(t: Dict[str, str]) -> str:
    rows = []
    y = 456
    for idx, (name, desc) in enumerate(PROJECTS):
        esc_n = html.escape(name)
        esc_d = html.escape(desc)
        delay = round(0.05 + idx * 0.06, 2)
        rows.append(
            f"""
    <g opacity="1">
      <animate attributeName="opacity" values="0;1" dur="0.2s" begin="{delay}s" fill="freeze"/>
      <circle cx="507" cy="{y - 4}" r="2.6" fill="{t['accentCyan']}"/>
      <text x="518" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" font-weight="700" fill="{t['textMain']}">{esc_n}</text>
      <text x="676" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" fill="{t['textMuted']}">{esc_d}</text>
    </g>""".strip()
        )
        y += 22
    return "\n    ".join(rows)


def render_svg(mode: str, ascii_lines: List[str]) -> str:
    t = THEMES[mode]
    ascii_svg = build_ascii_svg(ascii_lines, t)
    pills_svg = build_stack_pills(t)
    roles_svg = build_roles_smil(t)
    proj_svg = build_projects_rows(t)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="610" viewBox="0 0 1180 610" role="img" aria-label="Ansh Tiwari - AI Systems and Full-Stack Engineer GitHub Profile">
  <defs>
    <linearGradient id="canvasBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="55%" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>

    <linearGradient id="borderShimmer" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accentCyan']}" stop-opacity="0.48"/>
      <stop offset="50%" stop-color="{t['accentGold']}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{t['accentRed']}" stop-opacity="0.48"/>
      <animateTransform attributeName="gradientTransform" type="rotate" from="0 0.5 0.5" to="360 0.5 0.5" dur="18s" repeatCount="indefinite"/>
    </linearGradient>

    <radialGradient id="reactorHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['arcGlow']}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{t['accentBlue']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{t['arcGlow']}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['scanColor']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['scanColor']}" stop-opacity="{t['scanOp']}"/>
      <stop offset="100%" stop-color="{t['scanColor']}" stop-opacity="0"/>
    </linearGradient>

    <pattern id="techGrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <path d="M 26 0 L 0 0 0 26" fill="none" stroke="{t['gridColor']}" stroke-width="0.6" stroke-opacity="{t['gridOp']}"/>
    </pattern>

    <clipPath id="portraitClip">
      <rect x="44" y="116" width="400" height="310" rx="12"/>
    </clipPath>
  </defs>

  <!-- Outer Canvas & Glass Terminal Window -->
  <rect x="2" y="2" width="1176" height="606" rx="22" fill="url(#canvasBg)"/>
  <rect x="10" y="10" width="1160" height="590" rx="20" fill="{t['shellFill']}" fill-opacity="0.72" stroke="url(#borderShimmer)" stroke-width="1.6"/>
  <rect x="10" y="10" width="1160" height="590" rx="20" fill="url(#techGrid)"/>

  <!-- Terminal Header Chrome -->
  <path d="M 10 30 Q 10 10 30 10 L 1150 10 Q 1170 10 1170 30 L 1170 54 L 10 54 Z" fill="{t['topbarFill']}" fill-opacity="0.88"/>
  <line x1="10" y1="54" x2="1170" y2="54" stroke="{t['divider']}" stroke-width="1"/>
  <circle cx="34" cy="32" r="6" fill="#FF5F56"/>
  <circle cx="54" cy="32" r="6" fill="#FFBD2E"/>
  <circle cx="74" cy="32" r="6" fill="#27C93F"/>
  <text x="104" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12.5" font-weight="600" fill="{t['textMuted']}">ansh1325@stark-os:~/profile</text>

  <text x="748" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['textMuted']}">Code  ·  Systems  ·  Stack  ·  Builds</text>
  <rect x="1072" y="21" width="78" height="22" rx="6" fill="{t['accentEmerald']}" fill-opacity="0.14" stroke="{t['accentEmerald']}" stroke-opacity="0.45"/>
  <circle cx="1086" cy="32" r="3.5" fill="{t['accentEmerald']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="1096" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentEmerald']}">ONLINE</text>

  <!-- LEFT PANEL: VISUAL.MAP (38% width — Real ASCII Portrait + Iron Man Stark HUD Targeting) -->
  <rect x="30" y="72" width="428" height="508" rx="16" fill="{t['panelFill']}" fill-opacity="{t['panelOpacity']}" stroke="{t['panelStroke']}" stroke-opacity="{t['panelStrokeOp']}" stroke-width="1.3"/>
  <text x="50" y="98" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">VISUAL.MAP // MARK-LXXXV HUD</text>
  <line x1="50" y1="108" x2="438" y2="108" stroke="{t['divider']}" stroke-width="1"/>

  <g clip-path="url(#portraitClip)">
    <!-- Soft Stark Reactor Glow behind Ansh's ASCII Portrait -->
    <circle cx="244" cy="272" r="165" fill="url(#reactorHalo)">
      <animate attributeName="r" values="154;172;154" dur="3.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.72;1;0.72" dur="3.8s" repeatCount="indefinite"/>
    </circle>

    <!-- Counter-Rotating Holographic Iron Man Targeting Reticles Framing Portrait -->
    <g>
      <circle cx="244" cy="268" r="154" fill="none" stroke="{t['accentCyan']}" stroke-opacity="0.34" stroke-width="1.2" stroke-dasharray="38 14 6 14"/>
      <animateTransform attributeName="transform" type="rotate" from="0 244 268" to="360 244 268" dur="38s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="244" cy="268" r="138" fill="none" stroke="{t['accentGold']}" stroke-opacity="0.40" stroke-width="1.1" stroke-dasharray="16 24"/>
      <animateTransform attributeName="transform" type="rotate" from="360 244 268" to="0 244 268" dur="26s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="244" cy="114" r="2.8" fill="{t['accentCyan']}"/>
      <circle cx="398" cy="268" r="2.4" fill="{t['accentGold']}"/>
      <circle cx="90" cy="268" r="2.4" fill="{t['accentCyan']}"/>
      <animateTransform attributeName="transform" type="rotate" from="0 244 268" to="360 244 268" dur="14s" repeatCount="indefinite"/>
    </g>

    <!-- Real Photograph Converted Into SVG Character Portrait (SMIL float + staggered reveal) -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,-2;0,2;0,-2" dur="6s" repeatCount="indefinite"/>
      {ascii_svg}
    </g>

    <!-- Stark J.A.R.V.I.S. Visor Reticle Corner Brackets Framing Portrait -->
    <path d="M 56 150 L 56 126 L 80 126" fill="none" stroke="{t['accentGold']}" stroke-opacity="0.72" stroke-width="1.6"/>
    <path d="M 408 126 L 432 126 L 432 150" fill="none" stroke="{t['accentGold']}" stroke-opacity="0.72" stroke-width="1.6"/>
    <path d="M 56 392 L 56 416 L 80 416" fill="none" stroke="{t['accentRed']}" stroke-opacity="0.72" stroke-width="1.6"/>
    <path d="M 408 416 L 432 416 L 432 392" fill="none" stroke="{t['accentRed']}" stroke-opacity="0.72" stroke-width="1.6"/>

    <!-- Live Horizontal Scanline Sweep -->
    <rect x="44" y="120" width="400" height="28" fill="url(#scanGrad)">
      <animate attributeName="y" values="116;396;116" dur="6.8s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Animated Miniature Chest Arc Reactor Emblem Above Identity Divider -->
  <g transform="translate(244, 434)">
    <circle cx="0" cy="0" r="15" fill="{t['reactorBg']}" stroke="{t['accentGold']}" stroke-width="1.4"/>
    <circle cx="0" cy="0" r="11" fill="none" stroke="{t['accentCyan']}" stroke-width="1" stroke-opacity="0.5">
      <animate attributeName="r" values="9;14;9" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="stroke-opacity" values="0.85;0.1;0.85" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <polygon points="0,-8 8,6 -8,6" fill="{t['reactorBg']}" stroke="{t['accentCyan']}" stroke-width="1.8">
      <animate attributeName="opacity" values="0.78;1;0.78" dur="2.4s" repeatCount="indefinite"/>
    </polygon>
    <circle cx="0" cy="1" r="2.6" fill="#E0F7FA"/>
  </g>

  <!-- Left Identity Caption & Animated CLI Prompt -->
  <line x1="50" y1="434" x2="222" y2="434" stroke="{t['divider']}" stroke-width="1"/>
  <line x1="266" y1="434" x2="438" y2="434" stroke="{t['divider']}" stroke-width="1"/>
  <text x="244" y="466" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentGold']}" letter-spacing="1.2">[ B.TECH CSE '28 // ENGINEERING ]</text>
  <text x="244" y="494" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="14" font-weight="700" fill="{t['textMain']}">AI Systems &amp; Full-Stack Builder</text>
  <text x="244" y="516" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" fill="{t['textMuted']}">Agents · Distributed RAG · Production Web</text>

  <rect x="58" y="534" width="372" height="30" rx="7" fill="{t['pillBg']}" fill-opacity="{t['pillBgOp']}" stroke="{t['divider']}" stroke-width="1"/>
  <text x="74" y="553" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['accentEmerald']}">~/ansh1325 $</text>
  <text x="164" y="553" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['textMain']}">build --ship --production</text>
  <rect x="352" y="542" width="7" height="14" fill="{t['accentCyan']}">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>

  <!-- RIGHT PANEL: SYSTEM.INFO (60% width) -->
  <rect x="478" y="72" width="672" height="508" rx="16" fill="{t['panelFill']}" fill-opacity="{t['panelOpacity']}" stroke="{t['rightStroke']}" stroke-opacity="{t['panelStrokeOp']}" stroke-width="1.3"/>
  <text x="502" y="98" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">SYSTEM.INFO</text>
  <text x="1126" y="98" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" fill="{t['textMuted']}">ansh@github:~$ ./profile.sh</text>
  <line x1="502" y1="108" x2="1126" y2="108" stroke="{t['divider']}" stroke-width="1"/>

  <text x="596" y="140" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['textMuted']}">&gt; NAME</text>
  <text x="612" y="142" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="23" font-weight="800" fill="{t['titleColor']}" letter-spacing="0.4">Ansh Tiwari</text>

  <text x="596" y="172" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['textMuted']}">&gt; ROLE</text>
  {roles_svg}

  <text x="596" y="198" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['textMuted']}">&gt; DEGREE</text>
  <text x="612" y="198" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12.5" fill="{t['textSub']}">B.Tech Computer Science Engineering (IoT) · 2028</text>

  <text x="596" y="222" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['textMuted']}">&gt; LOCATION</text>
  <text x="612" y="222" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12.5" fill="{t['textSub']}">Lucknow, India</text>

  <text x="596" y="246" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['textMuted']}">&gt; VERIFIED</text>
  <text x="612" y="246" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['accentGold']}">Oracle Agentic AI Certified · 100xDevs Web Dev + DevOps</text>

  <line x1="502" y1="266" x2="1126" y2="266" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="284" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">ENGINEERING STACK</text>
  {pills_svg}

  <line x1="502" y1="432" x2="1126" y2="432" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="446" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">SELECTED BUILDS</text>
  <g transform="translate(0, 14)">
    {proj_svg}
  </g>

  <line x1="502" y1="544" x2="1126" y2="544" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="564" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" fill="{t['textMuted']}">github.com/ansh1325   ·   linkedin.com/in/anshprogrammer   ·   x.com/anshprogrammer</text>
</svg>
"""


def main() -> None:
    dark_lines = extract_ascii_portrait_rows(dark_ink_mode=False)
    light_lines = extract_ascii_portrait_rows(dark_ink_mode=True)
    for mode, lines in (("dark", dark_lines), ("light", light_lines)):
        svg_text = render_svg(mode, lines)
        ET.fromstring(svg_text)
        out = ROOT / f"{mode}.svg"
        out.write_text(svg_text, encoding="utf-8")
        print(f"Generated & validated XML: {out} ({len(svg_text)} bytes)")


if __name__ == "__main__":
    main()
