"""
Generates theme-aware Mark LXXXV Iron Man Stark HUD SVGs (`dark` & `light` variants)
using pure self-contained SMIL + SVG geometry (no JS, no external fonts, no embedded raster bitmaps).
"""

from __future__ import annotations

import html
import math
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

ROLES = [
    "AI & AGENTIC SYSTEMS ENGINEER",
    "FULL-STACK SOFTWARE ENGINEER",
    "CLOUD & DEVOPS SYSTEMS BUILDER",
]

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg0": "#050914",
        "bg1": "#0B1324",
        "bg2": "#18090F",
        "cardBg": "#0A1222",
        "cardStroke": "#1E293B",
        "gridColor": "#00E5FF",
        "gridOp": "0.08",
        "cyan": "#00E5FF",
        "cyanSoft": "#7DD3FC",
        "blue": "#38BDF8",
        "gold": "#D4AF37",
        "goldBright": "#FDE68A",
        "goldDeep": "#92400E",
        "crimson": "#DC2626",
        "crimsonDark": "#450A0A",
        "emerald": "#10B981",
        "titleMain": "#F8FAFC",
        "textBody": "#E2E8F0",
        "textMuted": "#94A3B8",
        "divider": "#1E293B",
        "reactorBg": "#04101E",
        "coreWhite": "#E0F7FA",
        "eyeDark": "#081224",
        "statusFill": "#07182B",
    },
    "light": {
        "bg0": "#F8FAFC",
        "bg1": "#EFF6FF",
        "bg2": "#FEF2F2",
        "cardBg": "#FFFFFF",
        "cardStroke": "#CBD5E1",
        "gridColor": "#2563EB",
        "gridOp": "0.06",
        "cyan": "#0284C7",
        "cyanSoft": "#0369A1",
        "blue": "#1D4ED8",
        "gold": "#D97706",
        "goldBright": "#F59E0B",
        "goldDeep": "#78350F",
        "crimson": "#B91C1C",
        "crimsonDark": "#7F1D1D",
        "emerald": "#059669",
        "titleMain": "#0F172A",
        "textBody": "#1E293B",
        "textMuted": "#475569",
        "divider": "#CBD5E1",
        "reactorBg": "#0A1E34",
        "coreWhite": "#E0F7FA",
        "eyeDark": "#0B162C",
        "statusFill": "#E0F2FE",
    },
}


def build_reactor_blades(cx: float, cy: float, r_in: float, r_out: float, color: str) -> str:
    blades: List[str] = []
    for k in range(10):
        ang = math.radians(k * 36)
        x1 = round(cx + math.cos(ang) * r_in, 2)
        y1 = round(cy + math.sin(ang) * r_in, 2)
        x2 = round(cx + math.cos(ang) * r_out, 2)
        y2 = round(cy + math.sin(ang) * r_out, 2)
        blades.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.1" stroke-linecap="round"/>'
        )
    return "\n        ".join(blades)


def build_roles_smil(t: Dict[str, str]) -> str:
    items = []
    dur_total = 9
    timelines = [
        ("0;0.30;0.333;0.967;1", "1;1;0;0;1", "1"),
        ("0;0.30;0.333;0.633;0.667;1", "0;0;1;1;0;0", "0"),
        ("0;0.633;0.667;0.967;1", "0;0;1;1;0", "0"),
    ]
    for idx, role in enumerate(ROLES):
        kt, vals, init_op = timelines[idx]
        items.append(
            f'<text x="352" y="152" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="14.5" font-weight="700" fill="{t["cyan"]}" letter-spacing="1.2" opacity="{init_op}">'
            f'{html.escape(role)}'
            f'<animate attributeName="opacity" keyTimes="{kt}" values="{vals}" dur="{dur_total}s" repeatCount="indefinite"/>'
            f'</text>'
        )
    return "\n    ".join(items)


def render_hero(mode: str) -> str:
    t = THEMES[mode]
    cx, cy = 166, 170
    blades_svg = build_reactor_blades(cx, 250, 11.0, 17.5, t["cyan"])
    roles_svg = build_roles_smil(t)

    gold_title_fill = "url(#goldGrad)" if mode == "dark" else "url(#goldGradLight)"
    helmet_face_stroke = "#451A03" if mode == "dark" else "#78350F"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 340" width="100%" role="img" aria-label="Ansh Tiwari - Mark LXXXV Stark HUD">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="56%" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>

    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="{t['gold']}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{t['crimson']}" stop-opacity="0.65"/>
      <animateTransform attributeName="gradientTransform" type="rotate" from="0 0.5 0.5" to="360 0.5 0.5" dur="16s" repeatCount="indefinite"/>
    </linearGradient>

    <radialGradient id="arcGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.48"/>
      <stop offset="55%" stop-color="{t['blue']}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="chestCoreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FEF08A"/>
      <stop offset="45%" stop-color="#F59E0B"/>
      <stop offset="75%" stop-color="#D4AF37"/>
      <stop offset="100%" stop-color="#B45309"/>
    </linearGradient>

    <linearGradient id="goldGradLight" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#991B1B"/>
      <stop offset="55%" stop-color="#B45309"/>
      <stop offset="100%" stop-color="#1E3A8A"/>
    </linearGradient>

    <linearGradient id="armorGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#DC2626"/>
      <stop offset="55%" stop-color="#991B1B"/>
      <stop offset="100%" stop-color="#450A0A"/>
    </linearGradient>

    <linearGradient id="faceplateGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FEF08A"/>
      <stop offset="48%" stop-color="#EAB308"/>
      <stop offset="100%" stop-color="#A16207"/>
    </linearGradient>

    <linearGradient id="visorBeam" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </linearGradient>

    <pattern id="hudGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['gridColor']}" stroke-width="0.45" stroke-opacity="{t['gridOp']}"/>
    </pattern>

    <clipPath id="hudCircleClip">
      <circle cx="{cx}" cy="{cy}" r="142"/>
    </clipPath>
  </defs>

  <!-- Chassis Background -->
  <rect x="2" y="2" width="1076" height="336" rx="18" fill="url(#bgGrad)" stroke="url(#borderGrad)" stroke-width="2"/>
  <rect x="10" y="10" width="1060" height="320" rx="14" fill="url(#hudGrid)"/>

  <!-- Mark LXXXV Armor Corner Plates -->
  <path d="M 18 48 L 18 18 L 64 18" fill="none" stroke="{t['gold']}" stroke-width="2.6"/>
  <circle cx="18" cy="18" r="2.6" fill="{t['goldBright']}"/>
  <path d="M 1016 18 L 1062 18 L 1062 48" fill="none" stroke="{t['gold']}" stroke-width="2.6"/>
  <circle cx="1062" cy="18" r="2.6" fill="{t['goldBright']}"/>
  <path d="M 18 292 L 18 322 L 64 322" fill="none" stroke="{t['crimson']}" stroke-width="2.6"/>
  <path d="M 1016 322 L 1062 322 L 1062 292" fill="none" stroke="{t['crimson']}" stroke-width="2.6"/>

  <!-- Vertical Conduit Separator with Animated Energy Pulse -->
  <line x1="322" y1="28" x2="322" y2="312" stroke="{t['cyan']}" stroke-opacity="0.22" stroke-width="1.2" stroke-dasharray="5 6"/>
  <circle cx="322" cy="36" r="2.6" fill="{t['cyan']}">
    <animate attributeName="cy" values="36;304;36" dur="5.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.3;1;0.3" dur="5.2s" repeatCount="indefinite"/>
  </circle>

  <!-- LEFT WING: IRON MAN MARK LXXXV HELMET & CHEST ARC REACTOR -->
  <circle cx="{cx}" cy="{cy}" r="140" fill="url(#arcGlow)">
    <animate attributeName="r" values="128;146;128" dur="3.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.65;1;0.65" dur="3.4s" repeatCount="indefinite"/>
  </circle>

  <!-- Triple Counter-Rotating J.A.R.V.I.S. Holographic HUD Rings -->
  <g>
    <circle cx="{cx}" cy="{cy}" r="134" fill="none" stroke="{t['gold']}" stroke-width="1.2" stroke-opacity="0.62" stroke-dasharray="24 12 4 12"/>
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="32s" repeatCount="indefinite"/>
  </g>
  <g>
    <circle cx="{cx}" cy="{cy}" r="121" fill="none" stroke="{t['cyan']}" stroke-width="1.5" stroke-opacity="0.54" stroke-dasharray="42 14 10 14"/>
    <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="20s" repeatCount="indefinite"/>
  </g>
  <g>
    <circle cx="{cx}" cy="{cy}" r="108" fill="none" stroke="{t['crimson']}" stroke-width="1.2" stroke-opacity="0.46" stroke-dasharray="16 20">
      <animate attributeName="stroke-opacity" values="0.25;0.7;0.25" dur="3s" repeatCount="indefinite"/>
    </circle>
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="15s" repeatCount="indefinite"/>
  </g>
  <!-- Orbiting Stark Sensor Nodes -->
  <g>
    <circle cx="{cx}" cy="{cy - 134}" r="3.2" fill="{t['cyan']}"/>
    <circle cx="{cx + 121}" cy="{cy}" r="2.8" fill="{t['gold']}"/>
    <circle cx="{cx - 108}" cy="{cy}" r="2.8" fill="{t['crimson']}"/>
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="11s" repeatCount="indefinite"/>
  </g>

  <!-- Armor Pauldrons & Chestplate -->
  <path d="M 88 262 L 116 218 L 216 218 L 244 262 L 220 282 L 112 282 Z"
        fill="url(#armorGrad)" fill-opacity="0.78" stroke="{t['gold']}" stroke-opacity="0.82" stroke-width="1.5"/>
  <path d="M 102 254 L 124 226 L 208 226 L 230 254"
        fill="none" stroke="{t['goldBright']}" stroke-opacity="0.45" stroke-width="1"/>

  <!-- Sculpted Mark LXXXV Crimson Outer Helmet -->
  <path d="M 118 68 L 138 46 L 194 46 L 214 68 L 222 126 L 206 188 L 186 210 L 146 210 L 126 188 L 110 126 Z"
        fill="url(#armorGrad)" stroke="{t['goldBright']}" stroke-opacity="0.88" stroke-width="1.8"/>
  <!-- Temple Bevel Lines & Ear Sensor Pods -->
  <path d="M 114 114 L 106 122 L 106 154 L 115 162" fill="{t['crimsonDark']}" stroke="{t['gold']}" stroke-width="1.2"/>
  <path d="M 218 114 L 226 122 L 226 154 L 217 162" fill="{t['crimsonDark']}" stroke="{t['gold']}" stroke-width="1.2"/>
  <path d="M 122 80 L 136 62 M 210 80 L 196 62" stroke="{t['goldBright']}" stroke-opacity="0.45" stroke-width="1.4"/>

  <!-- Signature Metallic Gold Mark LXXXV Faceplate -->
  <path d="M 135 64 L 151 64 L 155 86 L 177 86 L 181 64 L 197 64 L 205 118 L 196 156 L 184 162 L 180 196 L 152 196 L 148 162 L 136 156 L 127 118 Z"
        fill="url(#faceplateGrad)" stroke="{helmet_face_stroke}" stroke-width="1.4"/>
  <!-- Cheekbone & Brow Sculpting Lines -->
  <path d="M 134 128 L 148 148 L 153 174 M 198 128 L 184 148 L 179 174"
        fill="none" stroke="{helmet_face_stroke}" stroke-opacity="0.55" stroke-width="1.1"/>
  <path d="M 155 178 L 177 178" stroke="{helmet_face_stroke}" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Animated Glowing Arc-Cyan Optical Lenses -->
  <polygon points="131,111 159,119 154,127 134,120" fill="{t['eyeDark']}" stroke="{t['cyan']}" stroke-width="1.1"/>
  <polygon points="133,113 157,119.5 153,125 135,119" fill="{t['cyan']}">
    <animate attributeName="opacity" values="0.72;1;0.72" dur="2.2s" repeatCount="indefinite"/>
  </polygon>
  <polygon points="201,111 173,119 178,127 198,120" fill="{t['eyeDark']}" stroke="{t['cyan']}" stroke-width="1.1"/>
  <polygon points="199,113 175,119.5 179,125 197,119" fill="{t['cyan']}">
    <animate attributeName="opacity" values="0.72;1;0.72" dur="2.2s" repeatCount="indefinite"/>
  </polygon>

  <!-- Sweeping Holographic Visor Scan Beam Over Suit -->
  <g clip-path="url(#hudCircleClip)">
    <rect x="24" y="40" width="284" height="22" fill="url(#visorBeam)">
      <animate attributeName="y" values="36;286;36" dur="5.8s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Animated Spinning-Turbine Mark LXXXV Chest Arc Reactor -->
  <circle cx="{cx}" cy="250" r="30" fill="url(#chestCoreGlow)">
    <animate attributeName="r" values="23;32;23" dur="2.1s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.55;0.95;0.55" dur="2.1s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{cx}" cy="250" r="24" fill="{t['reactorBg']}" stroke="{t['gold']}" stroke-width="2"/>
  <circle cx="{cx}" cy="250" r="20" fill="none" stroke="{t['cyan']}" stroke-width="1.1" stroke-opacity="0.55">
    <animate attributeName="r" values="16;27;16" dur="2.1s" repeatCount="indefinite"/>
    <animate attributeName="stroke-opacity" values="0.9;0.05;0.9" dur="2.1s" repeatCount="indefinite"/>
  </circle>
  <g>
    {blades_svg}
    <animateTransform attributeName="transform" type="rotate" from="0 {cx} 250" to="360 {cx} 250" dur="9s" repeatCount="indefinite"/>
  </g>
  <circle cx="{cx}" cy="250" r="12" fill="{t['reactorBg']}" stroke="{t['gold']}" stroke-width="1.2"/>
  <polygon points="{cx},241 {cx + 8.5},256 {cx - 8.5},256" fill="{t['reactorBg']}" stroke="{t['cyan']}" stroke-width="2.2">
    <animate attributeName="opacity" values="0.78;1;0.78" dur="2.1s" repeatCount="indefinite"/>
  </polygon>
  <circle cx="{cx}" cy="251.5" r="3.2" fill="{t['coreWhite']}"/>

  <!-- RIGHT WING: STARK COMMAND HEADER, TITLE & 4 SPEC CARDS -->
  <rect x="352" y="28" width="374" height="26" rx="6" fill="{t['statusFill']}" stroke="{t['cyan']}" stroke-opacity="0.45"/>
  <circle cx="368" cy="41" r="4" fill="{t['cyan']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.7s" repeatCount="indefinite"/>
  </circle>
  <text x="380" y="45" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.2" font-weight="700" fill="{t['cyanSoft']}" letter-spacing="1.1">STARK OS // MARK LXXXV · CSE '28</text>
  <text x="1044" y="45" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="600" fill="{t['textMuted']}">LUCKNOW, INDIA · ONLINE</text>

  <!-- Main Metallic Display Name -->
  <text x="352" y="110" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="48" font-weight="900" fill="{gold_title_fill}" letter-spacing="2.2">ANSH TIWARI</text>
  <rect x="352" y="122" width="692" height="2.2" fill="{t['cyan']}" fill-opacity="0.32"/>
  <rect x="352" y="122" width="130" height="2.2" fill="{t['cyan']}" fill-opacity="0.9">
    <animate attributeName="x" values="352;914;352" dur="4.8s" repeatCount="indefinite"/>
  </rect>

  <!-- Rotating Engineering Title -->
  {roles_svg}

  <!-- Engineering Mission & Quick Stack Summary -->
  <text x="352" y="177" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="14" font-weight="500" fill="{t['textBody']}">Autonomous AI Agents · Event-Driven RAG · Multimodal Voice AI · Full-Stack Web</text>
  <text x="352" y="199" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.8" fill="{t['textMuted']}">Python · TypeScript · C++ · React 19 · Next.js · FastAPI · PostgreSQL · Qdrant · Docker · K8s</text>

  <!-- Bottom 4 Stark Spec Modules (Zero Weak Metrics — 100% Real Engineering Firepower) -->
  <g transform="translate(352, 220)">
    <rect x="0" y="0" width="164" height="74" rx="10" fill="{t['cardBg']}" stroke="{t['cyan']}" stroke-opacity="0.45" stroke-width="1.2"/>
    <text x="14" y="21" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10" font-weight="700" fill="{t['cyanSoft']}" letter-spacing="0.8">AGENTIC AI &amp; RAG</text>
    <text x="14" y="45" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="15" font-weight="800" fill="{t['titleMain']}">ReAct · MCP</text>
    <text x="14" y="63" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10.2" fill="{t['textMuted']}">LangGraph · Qdrant</text>

    <rect x="176" y="0" width="164" height="74" rx="10" fill="{t['cardBg']}" stroke="{t['gold']}" stroke-opacity="0.52" stroke-width="1.2"/>
    <text x="190" y="21" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10" font-weight="700" fill="{t['gold']}" letter-spacing="0.8">FULL-STACK WEB</text>
    <text x="190" y="45" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="15" font-weight="800" fill="{t['titleMain']}">React 19 · API</text>
    <text x="190" y="63" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10.2" fill="{t['textMuted']}">Next.js · FastAPI</text>

    <rect x="352" y="0" width="164" height="74" rx="10" fill="{t['cardBg']}" stroke="{t['crimson']}" stroke-opacity="0.52" stroke-width="1.2"/>
    <text x="366" y="21" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10" font-weight="700" fill="{t['crimson']}" letter-spacing="0.8">CLOUD &amp; DEVOPS</text>
    <text x="366" y="45" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="15" font-weight="800" fill="{t['titleMain']}">Docker · K8s</text>
    <text x="366" y="63" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10.2" fill="{t['textMuted']}">Terraform · CI/CD</text>

    <rect x="528" y="0" width="164" height="74" rx="10" fill="{t['cardBg']}" stroke="{t['emerald']}" stroke-opacity="0.48" stroke-width="1.2"/>
    <text x="542" y="21" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10" font-weight="700" fill="{t['emerald']}" letter-spacing="0.8">CERTIFICATIONS</text>
    <text x="542" y="45" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="15" font-weight="800" fill="{t['titleMain']}">Oracle · 100x</text>
    <text x="542" y="63" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10.2" fill="{t['textMuted']}">Agentic AI · DevOps</text>
  </g>
</svg>
"""


def render_divider(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 34" width="100%" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{t['cyan']}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="{t['gold']}" stop-opacity="0.85"/>
      <stop offset="78%" stop-color="{t['crimson']}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{t['crimson']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="20" y="16" width="1040" height="2" fill="url(#divGrad)"/>
  <circle cx="540" cy="17" r="10" fill="{t['reactorBg']}" stroke="{t['gold']}" stroke-width="1.4"/>
  <polygon points="540,10.5 546,21 534,21" fill="{t['reactorBg']}" stroke="{t['cyan']}" stroke-width="1.6">
    <animate attributeName="opacity" values="0.7;1;0.7" dur="2.2s" repeatCount="indefinite"/>
  </polygon>
  <circle cx="120" cy="17" r="2.8" fill="{t['cyan']}">
    <animate attributeName="cx" values="60;525;60" dur="4.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;0" dur="4.2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="960" cy="17" r="2.8" fill="{t['gold']}">
    <animate attributeName="cx" values="1020;555;1020" dur="4.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;0" dur="4.2s" repeatCount="indefinite"/>
  </circle>
</svg>
"""


def render_footer(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 62" width="100%" role="img" aria-label="Ansh Tiwari - Mark LXXXV Footer">
  <defs>
    <linearGradient id="fGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="50%" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="1076" height="58" rx="14" fill="url(#fGrad)" stroke="{t['cardStroke']}" stroke-width="1.5"/>
  <path d="M 14 26 L 14 12 L 42 12" fill="none" stroke="{t['gold']}" stroke-width="2"/>
  <path d="M 1038 50 L 1066 50 L 1066 36" fill="none" stroke="{t['crimson']}" stroke-width="2"/>
  <circle cx="44" cy="31" r="4.5" fill="{t['cyan']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="1036" cy="31" r="4.5" fill="{t['gold']}">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="540" y="36" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" font-weight="700" fill="{t['cyanSoft']}" letter-spacing="1.6">MARK LXXXV  //  ANSH TIWARI (@ANSH1325)  ·  AI AGENTS  ·  FULL-STACK  ·  CLOUD &amp; DEVOPS</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        files = {
            f"stark-hero-{mode}.svg": render_hero(mode),
            f"stark-divider-{mode}.svg": render_divider(mode),
            f"stark-footer-{mode}.svg": render_footer(mode),
        }
        for name, svg in files.items():
            ET.fromstring(svg)
            out = ASSETS / name
            out.write_text(svg, encoding="utf-8")
            print(f"OK {out} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
