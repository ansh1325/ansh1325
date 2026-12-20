"""
Generates theme-aware self-contained SMIL-animated hero SVGs (`dark.svg` & `light.svg`)
for @ansh1325 — zero external assets, zero CSS keyframes, zero JavaScript.
"""

from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent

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
        "shellStroke": "#1E293B",
        "topbarFill": "#0B1324",
        "panelFill": "#0F172A",
        "panelOpacity": "0.52",
        "panelStroke": "#22D3EE",
        "panelStrokeOp": "0.26",
        "rightStroke": "#38BDF8",
        "gridColor": "#22D3EE",
        "gridOp": "0.065",
        "asciiColor": "#38BDF8",
        "asciiOp": "0.20",
        "scanColor": "#22D3EE",
        "scanOp": "0.22",
        "titleColor": "#F8FAFC",
        "textMain": "#F1F5F9",
        "textSub": "#CBD5E1",
        "textMuted": "#94A3B8",
        "accentCyan": "#22D3EE",
        "accentBlue": "#60A5FA",
        "accentGold": "#FBBF24",
        "accentGoldDeep": "#B45309",
        "accentRed": "#DC2626",
        "accentRedDark": "#7F1D1D",
        "accentEmerald": "#10B981",
        "pillBg": "#0B1220",
        "pillBgOp": "0.78",
        "pillStrokeOp": "0.38",
        "pillText": "#E2E8F0",
        "divider": "#1E293B",
        "helmStroke": "#FDE68A",
        "visorGlow": "#22D3EE",
        "reactorBg": "#061322",
        "arcGlow": "#22D3EE",
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F4F8FF",
        "bg2": "#EEF4FF",
        "shellFill": "#FFFFFF",
        "shellStroke": "#CBD5E1",
        "topbarFill": "#F1F5F9",
        "panelFill": "#FFFFFF",
        "panelOpacity": "0.78",
        "panelStroke": "#2563EB",
        "panelStrokeOp": "0.24",
        "rightStroke": "#0EA5E9",
        "gridColor": "#2563EB",
        "gridOp": "0.055",
        "asciiColor": "#0284C7",
        "asciiOp": "0.18",
        "scanColor": "#0284C7",
        "scanOp": "0.14",
        "titleColor": "#0F172A",
        "textMain": "#0F172A",
        "textSub": "#334155",
        "textMuted": "#475569",
        "accentCyan": "#0284C7",
        "accentBlue": "#2563EB",
        "accentGold": "#D97706",
        "accentGoldDeep": "#92400E",
        "accentRed": "#B91C1C",
        "accentRedDark": "#7F1D1D",
        "accentEmerald": "#059669",
        "pillBg": "#F8FAFC",
        "pillBgOp": "0.92",
        "pillStrokeOp": "0.34",
        "pillText": "#1E293B",
        "divider": "#E2E8F0",
        "helmStroke": "#B45309",
        "visorGlow": "#06B6D4",
        "reactorBg": "#082032",
        "arcGlow": "#0284C7",
    },
}


def build_ascii_matrix(t: Dict[str, str]) -> str:
    # Structured Iron Man contour ASCII backdrop strictly using SVG <text> (zero raster photos)
    rows = [
        "          ..::++**####**++::..          ",
        "        .:+*#%@@##****##@@%#*+:.        ",
        "      .:+#%@#*+:::....:::+*#%@#+:.      ",
        "     .:+%@#+::  ..:++:..  ::+#@%+:      ",
        "    .:+%@#:.  :+%@@@@@@%+:  .:#@%+:     ",
        "    :+%@#:.  :#@@@@@@@@@@#:  .:#@%+:    ",
        "   .:*%@+:   *@@#::..::#@@*   :+@%*:    ",
        "   .:*%@+:  .%@#:======:#@%.  :+@%*:    ",
        "   .:*%@+:  .%@#========#@%.  :+@%*:    ",
        "    :+%@#:.  +%@%######%@%+  .:#@%+:    ",
        "    .:+%@*:.  .:+#%@@%#+:.  .:*@%+:     ",
        "     .:+%@#+:.   .::::.   .:+#@%+:      ",
        "      ..:*%@%#+:..    ..:+#%@%*:..      ",
        "        ..:+*%@%#++**++#%@%*+:..        ",
        "     .:+**+=::+*#%@@@@%#*+::=+**+:.     ",
        "   .:+%@%#+:.   .+*%%*+.   .:+#%@%+:    ",
        "  .:*%@#*:.   :+%@%**%@%+:   .:*#@%*:   ",
        " .:+%@#+:.   .#@@+::::+@@#.   .:+#@%+:  ",
        " .:*%@*:.    :+@@#%@@%#@@+:    .:*@%*:  ",
    ]
    out = []
    for idx, line in enumerate(rows):
        y = 132 + idx * 14.0
        delay = round(0.08 + idx * 0.04, 2)
        pulse_op = round(float(t["asciiOp"]) * (1.2 if idx % 3 == 0 else 0.85), 3)
        esc_line = html.escape(line)
        out.append(
            f'<text x="243" y="{y}" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="11.2" letter-spacing="1.1" fill="{t["asciiColor"]}" fill-opacity="{pulse_op}" xml:space="preserve">'
            f'{esc_line}<animate attributeName="opacity" values="0;1" dur="0.35s" begin="{delay}s" fill="freeze"/>'
            f"</text>"
        )
    return "\n    ".join(out)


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
        <animate attributeName="opacity" values="0.6;1;0.6" dur="3.4s" repeatCount="indefinite"/>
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
    # Crisp 9s sequential keyTimes: stays 100% bright for 2.7s each, fast 0.3s fade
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


def render_svg(mode: str) -> str:
    t = THEMES[mode]
    ascii_svg = build_ascii_matrix(t)
    pills_svg = build_stack_pills(t)
    roles_svg = build_roles_smil(t)
    proj_svg = build_projects_rows(t)

    gold_grad_a = "#FEF08A" if mode == "dark" else "#F59E0B"
    gold_grad_b = "#D97706" if mode == "dark" else "#92400E"
    armor_top = "#DC2626" if mode == "dark" else "#B91C1C"
    armor_bot = "#580808" if mode == "dark" else "#7F1D1D"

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
      <stop offset="0%" stop-color="{t['arcGlow']}" stop-opacity="0.36"/>
      <stop offset="55%" stop-color="{t['accentBlue']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{t['arcGlow']}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="armorGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{armor_top}"/>
      <stop offset="100%" stop-color="{armor_bot}"/>
    </linearGradient>

    <linearGradient id="goldMaskGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{gold_grad_a}"/>
      <stop offset="100%" stop-color="{gold_grad_b}"/>
    </linearGradient>

    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['scanColor']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['scanColor']}" stop-opacity="{t['scanOp']}"/>
      <stop offset="100%" stop-color="{t['scanColor']}" stop-opacity="0"/>
    </linearGradient>

    <pattern id="techGrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <path d="M 26 0 L 0 0 0 26" fill="none" stroke="{t['gridColor']}" stroke-width="0.6" stroke-opacity="{t['gridOp']}"/>
    </pattern>

    <clipPath id="leftClip">
      <rect x="30" y="72" width="428" height="508" rx="16"/>
    </clipPath>
  </defs>

  <!-- Outer Canvas & Glass Terminal Window -->
  <rect x="2" y="2" width="1176" height="606" rx="22" fill="url(#canvasBg)"/>
  <rect x="10" y="10" width="1160" height="590" rx="20" fill="{t['shellFill']}" fill-opacity="0.72" stroke="url(#borderShimmer)" stroke-width="1.6"/>
  <rect x="10" y="10" width="1160" height="590" rx="20" fill="url(#techGrid)"/>

  <!-- Drifting Ambient Reactor Dust (Subtle SMIL depth) -->
  <circle cx="140" cy="180" r="1.8" fill="{t['accentCyan']}" fill-opacity="0.45">
    <animate attributeName="cy" values="180;155;180" dur="7s" repeatCount="indefinite"/>
  </circle>
  <circle cx="380" cy="340" r="1.5" fill="{t['accentGold']}" fill-opacity="0.45">
    <animate attributeName="cy" values="340;365;340" dur="8.5s" repeatCount="indefinite"/>
  </circle>
  <circle cx="1080" cy="120" r="1.8" fill="{t['accentCyan']}" fill-opacity="0.35">
    <animate attributeName="cy" values="120;142;120" dur="9s" repeatCount="indefinite"/>
  </circle>

  <!-- Terminal Header Chrome -->
  <path d="M 10 30 Q 10 10 30 10 L 1150 10 Q 1170 10 1170 30 L 1170 54 L 10 54 Z" fill="{t['topbarFill']}" fill-opacity="0.88"/>
  <line x1="10" y1="54" x2="1170" y2="54" stroke="{t['divider']}" stroke-width="1"/>

  <!-- Traffic Lights -->
  <circle cx="34" cy="32" r="6" fill="#FF5F56"/>
  <circle cx="54" cy="32" r="6" fill="#FFBD2E"/>
  <circle cx="74" cy="32" r="6" fill="#27C93F"/>

  <text x="104" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12.5" font-weight="600" fill="{t['textMuted']}">ansh1325@stark-os:~/profile</text>

  <!-- Right Editor Bar Tabs (decorative chrome) -->
  <text x="748" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['textMuted']}">Code  ·  Systems  ·  Stack  ·  Builds</text>
  <rect x="1072" y="21" width="78" height="22" rx="6" fill="{t['accentEmerald']}" fill-opacity="0.14" stroke="{t['accentEmerald']}" stroke-opacity="0.45"/>
  <circle cx="1086" cy="32" r="3.5" fill="{t['accentEmerald']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="1096" y="36" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentEmerald']}">ONLINE</text>

  <!-- LEFT PANEL: VISUAL.MAP (38% width) -->
  <rect x="30" y="72" width="428" height="508" rx="16" fill="{t['panelFill']}" fill-opacity="{t['panelOpacity']}" stroke="{t['panelStroke']}" stroke-opacity="{t['panelStrokeOp']}" stroke-width="1.3"/>
  <text x="50" y="98" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">VISUAL.MAP // MARK-LXXXV</text>
  <line x1="50" y1="108" x2="438" y2="108" stroke="{t['divider']}" stroke-width="1"/>

  <!-- Clipped Visual Portrait Zone -->
  <g clip-path="url(#leftClip)">
    <!-- Staggered ASCII Stark Mask Texture -->
    {ascii_svg}

    <!-- Sweeping Glass Scanline -->
    <rect x="30" y="110" width="428" height="36" fill="url(#scanGrad)">
      <animate attributeName="y" values="105;405;105" dur="7s" repeatCount="indefinite"/>
    </rect>

    <!-- Pulsing Reactor Radial Aura -->
    <circle cx="243" cy="248" r="165" fill="url(#reactorHalo)">
      <animate attributeName="r" values="154;172;154" dur="3.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.72;1;0.72" dur="3.6s" repeatCount="indefinite"/>
    </circle>

    <!-- Counter-Rotating Holographic HUD Targeting Reticles (SMIL only) -->
    <g>
      <circle cx="243" cy="248" r="144" fill="none" stroke="{t['accentCyan']}" stroke-opacity="0.44" stroke-width="1.4" stroke-dasharray="36 12 6 12"/>
      <animateTransform attributeName="transform" type="rotate" from="0 243 248" to="360 243 248" dur="34s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="243" cy="248" r="126" fill="none" stroke="{t['accentGold']}" stroke-opacity="0.58" stroke-width="1.2" stroke-dasharray="16 20"/>
      <circle cx="243" cy="248" r="110" fill="none" stroke="{t['accentCyan']}" stroke-opacity="0.28" stroke-width="1" stroke-dasharray="4 8"/>
      <animateTransform attributeName="transform" type="rotate" from="360 243 248" to="0 243 248" dur="22s" repeatCount="indefinite"/>
    </g>

    <!-- Orbiting Arc Energy Nodes -->
    <g>
      <circle cx="243" cy="104" r="3" fill="{t['accentCyan']}"/>
      <circle cx="387" cy="248" r="2.6" fill="{t['accentGold']}"/>
      <circle cx="99" cy="248" r="2.6" fill="{t['accentCyan']}"/>
      <animateTransform attributeName="transform" type="rotate" from="0 243 248" to="360 243 248" dur="14s" repeatCount="indefinite"/>
    </g>

    <!-- Levitating Sculpted Iron Man Mark LXXXV Helmet + Pulsing Chest Arc Reactor -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,-4;0,4;0,-4" dur="5.2s" repeatCount="indefinite"/>
      <g transform="translate(243, 248) scale(1.22) translate(-150, -148)">
        <!-- Armor Collar / Chestplate -->
        <path d="M 86 230 L 112 192 L 188 192 L 214 230 L 194 246 L 106 246 Z"
              fill="url(#armorGrad)" fill-opacity="0.92" stroke="{t['helmStroke']}" stroke-opacity="0.72" stroke-width="1.4"/>
        <!-- Shoulder Highlights -->
        <path d="M 96 226 L 116 198 L 128 198 L 114 232 Z" fill="url(#goldMaskGrad)" fill-opacity="0.28"/>
        <path d="M 204 226 L 184 198 L 172 198 L 186 232 Z" fill="url(#goldMaskGrad)" fill-opacity="0.28"/>

        <!-- Outer Crimson Helmet Shell -->
        <path d="M 108 72 L 128 52 L 172 52 L 192 72 L 198 122 L 184 176 L 166 192 L 134 192 L 116 176 L 102 122 Z"
              fill="url(#armorGrad)" stroke="{t['helmStroke']}" stroke-opacity="0.88" stroke-width="1.6"/>
        <!-- Signature Gold Faceplate -->
        <path d="M 124 67 L 138 67 L 142 84 L 158 84 L 162 67 L 176 67 L 183 114 L 175 147 L 164 152 L 161 179 L 139 179 L 136 152 L 125 147 L 117 114 Z"
              fill="url(#goldMaskGrad)" stroke="#451A03" stroke-width="1.2"/>
        <!-- Chin Vent & Brow Lines -->
        <line x1="142" y1="163" x2="158" y2="163" stroke="#451A03" stroke-width="2" stroke-linecap="round"/>
        <line x1="132" y1="95" x2="168" y2="95" stroke="#451A03" stroke-opacity="0.35" stroke-width="1"/>

        <!-- Glowing Optical Visor Slits -->
        <polygon points="121,107 145,114 141,121 123,115" fill="#07111F" stroke="{t['visorGlow']}" stroke-width="1"/>
        <polygon points="123,109 143,114.5 140,119.5 124,114" fill="{t['visorGlow']}">
          <animate attributeName="opacity" values="0.78;1;0.84;1;0.78" dur="2.6s" repeatCount="indefinite"/>
        </polygon>
        <polygon points="179,107 155,114 159,121 177,115" fill="#07111F" stroke="{t['visorGlow']}" stroke-width="1"/>
        <polygon points="177,109 157,114.5 160,119.5 176,114" fill="{t['visorGlow']}">
          <animate attributeName="opacity" values="0.78;1;0.84;1;0.78" dur="2.6s" repeatCount="indefinite"/>
        </polygon>

        <!-- Chest Arc Reactor with Animated Energy Pulse -->
        <circle cx="150" cy="218" r="22" fill="{t['reactorBg']}" stroke="{t['helmStroke']}" stroke-width="1.8"/>
        <circle cx="150" cy="218" r="16" fill="none" stroke="{t['visorGlow']}" stroke-width="1" stroke-opacity="0.5">
          <animate attributeName="r" values="14;20;14" dur="2.4s" repeatCount="indefinite"/>
          <animate attributeName="stroke-opacity" values="0.75;0.1;0.75" dur="2.4s" repeatCount="indefinite"/>
        </circle>
        <polygon points="150,203 163,227 137,227" fill="#07192D" stroke="{t['visorGlow']}" stroke-width="2.2">
          <animate attributeName="opacity" values="0.8;1;0.8" dur="2.4s" repeatCount="indefinite"/>
        </polygon>
        <circle cx="150" cy="219" r="4.5" fill="#E0F7FA">
          <animate attributeName="r" values="4;5.5;4" dur="2.4s" repeatCount="indefinite"/>
        </circle>
      </g>
    </g>
  </g>

  <!-- Left Identity Caption & Animated CLI Prompt -->
  <line x1="50" y1="436" x2="438" y2="436" stroke="{t['divider']}" stroke-width="1"/>
  <text x="244" y="464" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentGold']}" letter-spacing="1.2">[ B.TECH CSE '28 // ENGINEERING ]</text>
  <text x="244" y="492" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="14" font-weight="700" fill="{t['textMain']}">AI Systems &amp; Full-Stack Builder</text>
  <text x="244" y="514" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" fill="{t['textMuted']}">Agents · Distributed RAG · Production Web</text>

  <rect x="58" y="532" width="372" height="30" rx="7" fill="{t['pillBg']}" fill-opacity="{t['pillBgOp']}" stroke="{t['divider']}" stroke-width="1"/>
  <text x="74" y="551" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['accentEmerald']}">~/ansh1325 $</text>
  <text x="164" y="551" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" fill="{t['textMain']}">build --ship --production</text>
  <rect x="352" y="540" width="7" height="14" fill="{t['accentCyan']}">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>

  <!-- RIGHT PANEL: SYSTEM.INFO (60% width) -->
  <rect x="478" y="72" width="672" height="508" rx="16" fill="{t['panelFill']}" fill-opacity="{t['panelOpacity']}" stroke="{t['rightStroke']}" stroke-opacity="{t['panelStrokeOp']}" stroke-width="1.3"/>
  <text x="502" y="98" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">SYSTEM.INFO</text>
  <text x="1126" y="98" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11.5" fill="{t['textMuted']}">ansh@github:~$ ./profile.sh</text>
  <line x1="502" y1="108" x2="1126" y2="108" stroke="{t['divider']}" stroke-width="1"/>

  <!-- Aligned Key-Value Profile Block (Labels Right-Aligned x=596, Values Left-Aligned x=612) -->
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

  <!-- Tech Stack Section (Clean Pill Grid Covering ALL Core Technologies — Zero % Bars) -->
  <line x1="502" y1="266" x2="1126" y2="266" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="284" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">ENGINEERING STACK</text>
  {pills_svg}

  <!-- Selected Builds Section -->
  <line x1="502" y1="432" x2="1126" y2="432" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="446" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="700" fill="{t['accentCyan']}" letter-spacing="1.2">SELECTED BUILDS</text>
  <g transform="translate(0, 14)">
    {proj_svg}
  </g>

  <!-- Footer Links Row -->
  <line x1="502" y1="544" x2="1126" y2="544" stroke="{t['divider']}" stroke-width="1"/>
  <text x="502" y="564" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" fill="{t['textMuted']}">github.com/ansh1325   ·   linkedin.com/in/anshprogrammer   ·   x.com/anshprogrammer</text>
</svg>
"""


def main() -> None:
    for mode in ("dark", "light"):
        svg_text = render_svg(mode)
        ET.fromstring(svg_text)  # Strict XML well-formedness check
        out = ROOT / f"{mode}.svg"
        out.write_text(svg_text, encoding="utf-8")
        print(f"Generated & validated XML: {out} ({len(svg_text)} bytes)")


if __name__ == "__main__":
    main()
