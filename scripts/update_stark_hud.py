"""
J.A.R.V.I.S. / Mark LXXXV Stark HUD Profile Generator for @ansh1325.
Uses Python standard library only so GitHub Actions updates fast with zero PyPI flakiness.
"""

from __future__ import annotations

import copy
import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
STATE_PATH = ROOT / "data" / "profile_state.json"
README_PATH = ROOT / "README.md"

GITHUB_USER = os.environ.get("GITHUB_USERNAME", "ansh1325")
LEETCODE_USER = os.environ.get("LEETCODE_USERNAME", "ansh1325")
CODEFORCES_HANDLE = os.environ.get("CODEFORCES_HANDLE", "anshtiwarisocial")

EXCLUDED_LANGS = {"Jupyter Notebook", "TeX", "Rich Text Format", "Makefile"}
EXCLUDED_REPOS = {
    GITHUB_USER.lower(),
    "todo-list-app",
    "ansh-demo-product",
    "full-stack-project-1",
    "javascritpt-project-collection",
    "study-spark",
    "ai-interviewer",
    "rag-chatbot",
    "prime-trade-task",
    "orchestrate-hackerrank",
    "srmcem-internship-26",
}

STARK_LANG_COLORS = {
    "Python": "#00E5FF",
    "TypeScript": "#38BDF8",
    "JavaScript": "#D4AF37",
    "HTML": "#F97316",
    "CSS": "#A855F7",
    "C++": "#EF4444",
    "Java": "#F59E0B",
    "Shell": "#10B981",
    "Dockerfile": "#06B6D4",
    "Go": "#22D3EE",
}

CURATED_DESCRIPTIONS = {
    "OutboundOS": "Self-hosted autonomous multi-inbox cold outreach & deliverability OS (FastAPI, SQLite WAL, multi-LLM).",
    "athens": "24/7 Emergency Dispatch Portal built with Next.js App Router, Twilio HMAC missed-call webhooks & Resend/Telegram failover.",
    "Ai-interviewer-opensource": "Voice-to-voice AI interviewer streaming raw WebM audio to Gemini + PostgreSQL persistence.",
    "RAG-AI-AGENT": "Event-driven distributed RAG pipeline with FastAPI, Inngest async retries, and Qdrant vector DB.",
    "AI-AGENT-CLI-CODING": "Autonomous ReAct CLI coding agent with sandboxed file/execution tools and 10-model failover.",
    "stream": "Real-time WebRTC video calling & chat language-exchange platform (React 19, Express, MongoDB).",
    "ORCHESTRATOR": "Multi-agent orchestration platform (Meta Global AI Developer Hackathon build).",
    "Forward-Deployed-Engg": "Cold-chain logistics AI control tower powered by LangGraph, Pinecone, and read-only SQL views.",
    "Cloud-Harness-Project": "Cloud-native harness and automated orchestration framework in Python.",
    "AI-Signal-Fullstack": "CompIntel tech compensation intelligence platform (Next.js App Router, Prisma, PostgreSQL).",
    "devops1": "Hardened 4-stage CI/CD, non-root NGINX Alpine, HashiCorp Nomad, and Grafana Loki pipeline.",
}


def http_json(
    url: str,
    method: str = "GET",
    payload: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    timeout: int = 15,
) -> Any:
    req_headers = {
        "User-Agent": "StarkHUD-Profile-Sync/1.0 (+https://github.com/ansh1325)",
        "Accept": "application/json",
    }
    if headers:
        req_headers.update(headers)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_streaks(calendar_weeks: List[Dict[str, Any]]) -> Tuple[int, int]:
    days = []
    for week in calendar_weeks:
        for d in week.get("contributionDays", []):
            days.append((d["date"], int(d["contributionCount"])))
    if not days:
        return 0, 0
    days.sort(key=lambda x: x[0])

    longest = 0
    running = 0
    for _, cnt in days:
        if cnt > 0:
            running += 1
            longest = max(longest, running)
        else:
            running = 0

    current = 0
    idx = len(days) - 1
    # Allow today to still have 0 commits if yesterday had > 0
    if idx >= 0 and days[idx][1] == 0:
        idx -= 1
    while idx >= 0 and days[idx][1] > 0:
        current += 1
        idx -= 1
    return current, longest


def fetch_github_graphql(token: str) -> Optional[Dict[str, Any]]:
    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositoriesContributedTo(first: 1, contributionTypes: [COMMIT, PULL_REQUEST]) { totalCount }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
          totalCount
          nodes {
            name
            description
            url
            homepageUrl
            stargazerCount
            forkCount
            pushedAt
            isPrivate
            isArchived
            primaryLanguage { name }
            latestRelease { tagName }
            languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
      }
    }
    """
    try:
        res = http_json(
            "https://api.github.com/graphql",
            method="POST",
            payload={"query": query, "variables": {"login": GITHUB_USER}},
            headers={"Authorization": f"Bearer {token}"},
        )
        return res.get("data", {}).get("user")
    except Exception as exc:
        print(f"[warn] GitHub GraphQL failed: {exc}")
        return None


def fetch_github_rest(token: Optional[str]) -> Optional[Dict[str, Any]]:
    headers: Dict[str, str] = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        user_info = http_json(f"https://api.github.com/users/{GITHUB_USER}", headers=headers)
        repos = http_json(
            f"https://api.github.com/users/{GITHUB_USER}/repos?per_page=100&sort=pushed",
            headers=headers,
        )
        return {"user": user_info, "repos": repos}
    except Exception as exc:
        print(f"[warn] GitHub REST failed: {exc}")
        return None


def merge_github_data(state: Dict[str, Any]) -> Dict[str, Any]:
    token = os.environ.get("PROFILE_PAT") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    gh = copy.deepcopy(state["github"])

    gql = fetch_github_graphql(token) if token else None
    if gql:
        contrib = gql.get("contributionsCollection", {})
        cal = contrib.get("contributionCalendar", {})
        cur_streak, max_streak = compute_streaks(cal.get("weeks", []))

        repos_raw = gql.get("repositories", {}).get("nodes", [])
        public_repos = [r for r in repos_raw if not r.get("isPrivate") and not r.get("isArchived")]

        lang_totals: Dict[str, int] = {}
        lang_colors: Dict[str, str] = {}
        total_stars = 0
        recent_repos = []

        for r in public_repos:
            total_stars += int(r.get("stargazerCount") or 0)
            for edge in (r.get("languages") or {}).get("edges", []):
                lname = edge["node"]["name"]
                if lname in EXCLUDED_LANGS:
                    continue
                lang_totals[lname] = lang_totals.get(lname, 0) + int(edge["size"])
                lang_colors[lname] = STARK_LANG_COLORS.get(lname, edge["node"].get("color") or "#38BDF8")

            name = r["name"]
            if name.lower() in EXCLUDED_REPOS:
                continue
            desc = (r.get("description") or "").strip()
            if not desc or desc.lower().startswith("in this i ") or desc.lower().startswith("this is a "):
                desc = CURATED_DESCRIPTIONS.get(name, desc or "Software engineering build by Ansh Tiwari.")
            recent_repos.append(
                {
                    "name": name,
                    "url": r["url"],
                    "homepage": (r.get("homepageUrl") or "").strip(),
                    "description": desc,
                    "language": (r.get("primaryLanguage") or {}).get("name") or "Code",
                    "stars": int(r.get("stargazerCount") or 0),
                    "pushed_at": (r.get("pushedAt") or "")[:10],
                    "release": ((r.get("latestRelease") or {}).get("tagName") or ""),
                }
            )

        total_bytes = sum(lang_totals.values()) or 1
        top_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:6]
        gh["languages"] = [
            {
                "name": k,
                "bytes": v,
                "pct": round(v * 100.0 / total_bytes, 1),
                "color": STARK_LANG_COLORS.get(k, lang_colors.get(k, "#00E5FF")),
            }
            for k, v in top_langs
        ]
        gh["contributions_1y"] = int(cal.get("totalContributions") or gh["contributions_1y"])
        gh["total_commits_1y"] = int(contrib.get("totalCommitContributions") or gh["total_commits_1y"])
        gh["total_prs"] = int(contrib.get("totalPullRequestContributions") or gh["total_prs"])
        gh["total_issues"] = int(contrib.get("totalIssueContributions") or gh["total_issues"])
        gh["total_stars"] = total_stars
        gh["followers"] = int((gql.get("followers") or {}).get("totalCount") or 0)
        gh["public_repos"] = len(public_repos)
        gh["current_streak"] = cur_streak
        gh["longest_streak"] = max(max_streak, int(gh.get("longest_streak") or 0))
        if recent_repos:
            gh["recent_repos"] = recent_repos[:6]
        return gh

    rest = fetch_github_rest(token)
    if rest:
        user_info = rest["user"]
        repos = [r for r in rest["repos"] if not r.get("fork") and not r.get("archived")]
        gh["public_repos"] = int(user_info.get("public_repos") or len(repos))
        gh["followers"] = int(user_info.get("followers") or 0)
        gh["total_stars"] = sum(int(r.get("stargazers_count") or 0) for r in repos)
        recent = []
        for r in repos:
            name = r["name"]
            if name.lower() in EXCLUDED_REPOS:
                continue
            desc = (r.get("description") or "").strip()
            if not desc or desc.lower().startswith("in this i ") or desc.lower().startswith("this is a "):
                desc = CURATED_DESCRIPTIONS.get(name, desc or "Software engineering build by Ansh Tiwari.")
            recent.append(
                {
                    "name": name,
                    "url": r["html_url"],
                    "homepage": (r.get("homepage") or "").strip(),
                    "description": desc,
                    "language": r.get("language") or "Code",
                    "stars": int(r.get("stargazers_count") or 0),
                    "pushed_at": (r.get("pushed_at") or "")[:10],
                    "release": "",
                }
            )
        if recent:
            gh["recent_repos"] = recent[:6]
    return gh


def fetch_leetcode(state: Dict[str, Any]) -> Dict[str, Any]:
    lc = copy.deepcopy(state["leetcode"])
    query = """
    query($username: String!) {
      allQuestionsCount { difficulty count }
      matchedUser(username: $username) {
        profile { ranking }
        submitStats {
          acSubmissionNum { difficulty count submissions }
          totalSubmissionNum { difficulty count submissions }
        }
        badges { displayName }
        userCalendar {
          streak
          totalActiveDays
        }
      }
      userContestRanking(username: $username) {
        attendedContestsCount
        rating
        badge { name }
      }
    }
    """
    try:
        res = http_json(
            "https://leetcode.com/graphql",
            method="POST",
            payload={"query": query, "variables": {"username": LEETCODE_USER}},
            headers={"Referer": f"https://leetcode.com/u/{LEETCODE_USER}/"},
        )
        data = res.get("data", {})
        mu = data.get("matchedUser")
        if not mu:
            return lc
        ac_map = {x["difficulty"]: x for x in mu["submitStats"]["acSubmissionNum"]}
        tot_map = {x["difficulty"]: x for x in mu["submitStats"]["totalSubmissionNum"]}
        q_map = {x["difficulty"]: x["count"] for x in data.get("allQuestionsCount", [])}

        lc["solved_total"] = int(ac_map.get("All", {}).get("count", lc["solved_total"]))
        lc["easy"] = int(ac_map.get("Easy", {}).get("count", lc["easy"]))
        lc["medium"] = int(ac_map.get("Medium", {}).get("count", lc["medium"]))
        lc["hard"] = int(ac_map.get("Hard", {}).get("count", lc["hard"]))
        lc["easy_total"] = int(q_map.get("Easy", lc["easy_total"]))
        lc["medium_total"] = int(q_map.get("Medium", lc["medium_total"]))
        lc["hard_total"] = int(q_map.get("Hard", lc["hard_total"]))

        ac_subs = int(ac_map.get("All", {}).get("submissions", 0))
        all_subs = int(tot_map.get("All", {}).get("submissions", 0))
        if all_subs > 0:
            lc["acceptance_rate"] = round(ac_subs * 100.0 / all_subs, 2)

        lc["ranking"] = int(mu.get("profile", {}).get("ranking") or lc["ranking"])
        cal = mu.get("userCalendar") or {}
        lc["active_days"] = int(cal.get("totalActiveDays") or lc["active_days"])
        lc["max_streak"] = max(int(cal.get("streak") or 0), int(lc["max_streak"]))

        ucr = data.get("userContestRanking")
        if ucr and int(ucr.get("attendedContestsCount") or 0) > 0:
            lc["contests_attended"] = int(ucr["attendedContestsCount"])
            lc["contest_rating"] = int(round(float(ucr.get("rating") or 0)))
            lc["badge_name"] = ((ucr.get("badge") or {}).get("name") or "").strip()
    except Exception as exc:
        print(f"[warn] LeetCode GraphQL skipped (using cached state): {exc}")
    return lc


def fetch_codeforces(state: Dict[str, Any]) -> Dict[str, Any]:
    cf = copy.deepcopy(state["codeforces"])
    try:
        res = http_json(f"https://codeforces.com/api/user.info?handles={CODEFORCES_HANDLE}")
        if res.get("status") == "OK" and res.get("result"):
            u = res["result"][0]
            cf["rating"] = int(u.get("rating") or 0)
            cf["max_rating"] = int(u.get("maxRating") or 0)
            cf["rank"] = u.get("rank") or "unrated"
    except Exception as exc:
        print(f"[warn] Codeforces API skipped (using cached state): {exc}")
    return cf


def compute_stark_grade(gh: Dict[str, Any]) -> Tuple[str, float]:
    score = (
        min(gh["contributions_1y"], 1200) * 0.045
        + min(gh["total_stars"], 100) * 0.5
        + min(gh["total_prs"], 50) * 0.6
        + min(gh["followers"], 100) * 0.25
        + min(gh["public_repos"], 50) * 0.35
    )
    if score >= 85:
        return "S+", 0.96
    if score >= 70:
        return "S", 0.90
    if score >= 52:
        return "A+", 0.82
    if score >= 38:
        return "A", 0.72
    return "B+", 0.58


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def render_hero_svg(state: Dict[str, Any]) -> str:
    gh = state["github"]
    lc = state["leetcode"]
    sync_str = esc(state["last_updated_utc"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="100%" role="img" aria-label="Ansh Tiwari - Mark LXXXV Stark HUD">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B13"/>
      <stop offset="55%" stop-color="#0B1220"/>
      <stop offset="100%" stop-color="#150910"/>
    </linearGradient>
    <radialGradient id="arcGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00E5FF" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#00A3FF" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#00E5FF" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FDE68A"/>
      <stop offset="50%" stop-color="#D4AF37"/>
      <stop offset="100%" stop-color="#B45309"/>
    </linearGradient>
    <linearGradient id="armorGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#B91C1C"/>
      <stop offset="100%" stop-color="#580808"/>
    </linearGradient>
    <pattern id="hudGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#00E5FF" stroke-width="0.4" stroke-opacity="0.09"/>
    </pattern>
    <style>
      .mono {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, "SFMono-Regular", monospace; }}
      .sans {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; }}
      .rot-cw {{ transform-origin: 150px 150px; animation: spinCW 22s linear infinite; }}
      .rot-ccw {{ transform-origin: 150px 150px; animation: spinCCW 16s linear infinite; }}
      .pulse {{ animation: reactorPulse 2.8s ease-in-out infinite; }}
      .blink {{ animation: statusBlink 1.8s ease-in-out infinite; }}
      .scan {{ animation: scanSweep 5.5s ease-in-out infinite; }}
      @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes reactorPulse {{ 0%,100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
      @keyframes statusBlink {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes scanSweep {{ 0%,100% {{ opacity: 0.12; }} 50% {{ opacity: 0.38; }} }}
    </style>
  </defs>

  <!-- Chassis Background -->
  <rect x="2" y="2" width="996" height="296" rx="16" fill="url(#bgGrad)" stroke="#1E293B" stroke-width="2"/>
  <rect x="10" y="10" width="980" height="280" rx="12" fill="url(#hudGrid)"/>

  <!-- Mark LXXXV Armor Corner Accents -->
  <path d="M 16 42 L 16 16 L 56 16" fill="none" stroke="#D4AF37" stroke-width="2.5"/>
  <path d="M 944 16 L 984 16 L 984 42" fill="none" stroke="#D4AF37" stroke-width="2.5"/>
  <path d="M 16 258 L 16 284 L 56 284" fill="none" stroke="#AA0505" stroke-width="2.5"/>
  <path d="M 944 284 L 984 284 L 984 258" fill="none" stroke="#AA0505" stroke-width="2.5"/>
  <line x1="295" y1="30" x2="295" y2="270" stroke="#00E5FF" stroke-opacity="0.18" stroke-width="1" stroke-dasharray="4 6"/>

  <!-- Left Wing: Iconic Iron Man Mark LXXXV Helmet + Pulsing Chest Arc Reactor -->
  <circle cx="150" cy="150" r="126" fill="url(#arcGlow)" class="pulse"/>

  <!-- Outer Rotating Holographic Targeting Rings -->
  <g class="rot-cw">
    <circle cx="150" cy="150" r="108" fill="none" stroke="#00E5FF" stroke-width="1.3" stroke-opacity="0.48" stroke-dasharray="32 10 6 10"/>
    <circle cx="150" cy="150" r="97" fill="none" stroke="#D4AF37" stroke-width="1.1" stroke-opacity="0.62" stroke-dasharray="14 22"/>
  </g>
  <g class="rot-ccw">
    <circle cx="150" cy="150" r="85" fill="none" stroke="#00E5FF" stroke-width="1.8" stroke-opacity="0.35" stroke-dasharray="18 14"/>
  </g>

  <!-- Stylized Mark LXXXV Crimson & Gold Helmet Bust -->
  <!-- Armor Collar / Shoulders -->
  <path d="M 88 228 L 112 192 L 188 192 L 212 228 L 194 244 L 106 244 Z"
        fill="url(#armorGrad)" fill-opacity="0.55" stroke="#D4AF37" stroke-opacity="0.65" stroke-width="1.4"/>
  <!-- Outer Helmet Crimson Shell -->
  <path d="M 110 72 L 128 54 L 172 54 L 190 72 L 196 122 L 182 174 L 166 190 L 134 190 L 118 174 L 104 122 Z"
        fill="url(#armorGrad)" stroke="#FDE68A" stroke-opacity="0.82" stroke-width="1.6"/>
  <!-- Signature Gold Faceplate Mask -->
  <path d="M 125 68 L 138 68 L 142 84 L 158 84 L 162 68 L 175 68 L 182 114 L 174 146 L 164 150 L 161 178 L 139 178 L 136 150 L 126 146 L 118 114 Z"
        fill="url(#goldGrad)" fill-opacity="0.9" stroke="#451A03" stroke-width="1.2"/>
  <!-- Jaw Chin / Mouth Vent Detail -->
  <line x1="142" y1="162" x2="158" y2="162" stroke="#451A03" stroke-width="2" stroke-linecap="round"/>
  <!-- Glowing Arc-Cyan Optical Eyes -->
  <polygon points="122,107 145,114 141,121 124,115" fill="#0B1324" stroke="#00E5FF" stroke-width="1"/>
  <polygon points="124,109 143,114.5 140,119.5 125,114" fill="#00E5FF" class="pulse"/>
  <polygon points="178,107 155,114 159,121 176,115" fill="#0B1324" stroke="#00E5FF" stroke-width="1"/>
  <polygon points="176,109 157,114.5 160,119.5 175,114" fill="#00E5FF" class="pulse"/>

  <!-- Mini Chest Arc Reactor Emblem at Collar (Cleanly Framed, Zero Overlap with Eyes) -->
  <circle cx="150" cy="216" r="21" fill="#061220" stroke="#D4AF37" stroke-width="1.8"/>
  <polygon points="150,201 163,225 137,225" fill="#07192D" stroke="#00E5FF" stroke-width="2.2" class="pulse"/>
  <circle cx="150" cy="217" r="4.5" fill="#E0F7FA" class="pulse"/>

  <!-- Right Wing: J.A.R.V.I.S. Telemetry Header & Name -->
  <rect x="322" y="28" width="335" height="24" rx="5" fill="#00E5FF" fill-opacity="0.09" stroke="#00E5FF" stroke-opacity="0.4"/>
  <circle cx="337" cy="40" r="4" fill="#00E5FF" class="blink"/>
  <text x="348" y="44" class="mono" font-size="11.5" font-weight="700" fill="#7DD3FC" letter-spacing="1.2">J.A.R.V.I.S. HUD // SYSTEM ONLINE</text>

  <text x="965" y="44" text-anchor="end" class="mono" font-size="10.5" fill="#94A3B8">AUTO-SYNC: {sync_str}</text>

  <text x="322" y="106" class="sans" font-size="44" font-weight="800" fill="url(#goldGrad)" letter-spacing="2">ANSH TIWARI</text>
  <rect x="322" y="118" width="643" height="2" fill="#00E5FF" fill-opacity="0.35" class="scan"/>

  <text x="322" y="144" class="mono" font-size="14.5" font-weight="700" fill="#00E5FF" letter-spacing="1.1">AI SYSTEMS &amp; FULL-STACK ENGINEER  //  MARK LXXXV BUILD</text>
  <text x="322" y="168" class="sans" font-size="14" fill="#CBD5E1">Autonomous AI Agents · Event-Driven RAG · Scalable TypeScript &amp; Python MVPs · B.Tech CSE '28</text>
  <text x="322" y="189" class="sans" font-size="12.5" fill="#94A3B8">Oracle Certified in Agentic AI  |  100xDevs Web Dev + DevOps  |  Open to Client Sprints &amp; '28 Internships</text>

  <!-- Bottom 4 HUD KPI Cards -->
  <g transform="translate(322, 210)">
    <rect x="0" y="0" width="150" height="60" rx="8" fill="#0B1324" stroke="#00E5FF" stroke-opacity="0.38"/>
    <text x="14" y="21" class="mono" font-size="10" fill="#7DD3FC" letter-spacing="0.8">1Y CONTRIBUTIONS</text>
    <text x="14" y="47" class="mono" font-size="22" font-weight="800" fill="#F8FAFC">{gh["contributions_1y"]}</text>

    <rect x="164" y="0" width="150" height="60" rx="8" fill="#0B1324" stroke="#D4AF37" stroke-opacity="0.45"/>
    <text x="178" y="21" class="mono" font-size="10" fill="#FDE68A" letter-spacing="0.8">PUBLIC SYSTEMS</text>
    <text x="178" y="47" class="mono" font-size="22" font-weight="800" fill="#F8FAFC">{gh["public_repos"]}</text>

    <rect x="328" y="0" width="150" height="60" rx="8" fill="#0B1324" stroke="#00E5FF" stroke-opacity="0.38"/>
    <text x="342" y="21" class="mono" font-size="10" fill="#7DD3FC" letter-spacing="0.8">LEETCODE SOLVED</text>
    <text x="342" y="47" class="mono" font-size="22" font-weight="800" fill="#F8FAFC">{lc["solved_total"]}</text>

    <rect x="492" y="0" width="151" height="60" rx="8" fill="#1A0B12" stroke="#EF4444" stroke-opacity="0.5"/>
    <text x="506" y="21" class="mono" font-size="10" fill="#FCA5A5" letter-spacing="0.8">MISSION STATUS</text>
    <text x="506" y="44" class="sans" font-size="13.5" font-weight="700" fill="#FDE68A">HIREABLE NOW</text>
  </g>
</svg>
"""


def render_telemetry_svg(state: Dict[str, Any]) -> str:
    gh = state["github"]
    grade, pct = compute_stark_grade(gh)
    radius = 42
    circ = 2 * 3.14159 * radius
    dash_filled = round(circ * pct, 1)

    langs = gh.get("languages", [])[:6]
    lang_rows = []
    for idx, item in enumerate(langs):
        y = 74 + idx * 29
        bar_w = max(10, int(round(435 * min(float(item["pct"]), 100.0) / 100.0)))
        lname = esc(item["name"])
        lpct = f'{item["pct"]:.1f}%'
        col = esc(item["color"])
        lang_rows.append(
            f"""
    <text x="530" y="{y}" class="sans" font-size="12.5" font-weight="600" fill="#E2E8F0">{lname}</text>
    <text x="965" y="{y}" text-anchor="end" class="mono" font-size="11.5" fill="#94A3B8">{lpct}</text>
    <rect x="530" y="{y + 6}" width="435" height="7" rx="3.5" fill="#172033"/>
    <rect x="530" y="{y + 6}" width="{bar_w}" height="7" rx="3.5" fill="{col}"/>
            """.strip()
        )
    langs_svg = "\n    ".join(lang_rows)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 265" width="100%" role="img" aria-label="GitHub Stark Telemetry">
  <defs>
    <linearGradient id="panelBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080D17"/>
      <stop offset="100%" stop-color="#0D1422"/>
    </linearGradient>
    <style>
      .mono {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, "SFMono-Regular", monospace; }}
      .sans {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; }}
    </style>
  </defs>

  <!-- Left Panel: GitHub Combat Diagnostics -->
  <rect x="2" y="2" width="486" height="261" rx="14" fill="url(#panelBg)" stroke="#00E5FF" stroke-opacity="0.35" stroke-width="1.6"/>
  <path d="M 16 32 L 16 14 L 40 14" fill="none" stroke="#D4AF37" stroke-width="2"/>
  <text x="24" y="34" class="mono" font-size="12" font-weight="700" fill="#00E5FF" letter-spacing="1.2">STARK DIAGNOSTICS // GITHUB METRICS</text>
  <line x1="24" y1="46" x2="464" y2="46" stroke="#1E293B" stroke-width="1"/>

  <g transform="translate(26, 68)">
    <text x="0" y="16" class="sans" font-size="13" fill="#94A3B8">Contributions (Past Year)</text>
    <text x="285" y="16" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="#F8FAFC">{gh["contributions_1y"]}</text>

    <text x="0" y="45" class="sans" font-size="13" fill="#94A3B8">Commits Logged (Past Year)</text>
    <text x="285" y="45" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="#F8FAFC">{gh["total_commits_1y"]}</text>

    <text x="0" y="74" class="sans" font-size="13" fill="#94A3B8">Longest Contribution Streak</text>
    <text x="285" y="74" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="#00E5FF">{gh["longest_streak"]} days</text>

    <text x="0" y="103" class="sans" font-size="13" fill="#94A3B8">Total Stars &amp; PRs</text>
    <text x="285" y="103" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="#FDE68A">{gh["total_stars"]} stars / {gh["total_prs"]} PRs</text>

    <text x="0" y="132" class="sans" font-size="13" fill="#94A3B8">Public Source Repositories</text>
    <text x="285" y="132" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="#F8FAFC">{gh["public_repos"]}</text>

    <text x="0" y="164" class="mono" font-size="10.5" fill="#64748B">SOURCE: GITHUB GRAPHQL API (NO CACHE DECAY)</text>
  </g>

  <!-- Stark Power Gauge -->
  <g transform="translate(402, 146)">
    <circle cx="0" cy="0" r="{radius}" fill="none" stroke="#1E293B" stroke-width="8"/>
    <circle cx="0" cy="0" r="{radius}" fill="none" stroke="#D4AF37" stroke-width="8" stroke-linecap="round"
            stroke-dasharray="{dash_filled} {round(circ, 1)}" transform="rotate(-90)"/>
    <text x="0" y="8" text-anchor="middle" class="mono" font-size="25" font-weight="800" fill="#F8FAFC">{esc(grade)}</text>
    <text x="0" y="64" text-anchor="middle" class="mono" font-size="9.5" fill="#D4AF37" letter-spacing="0.8">ARMOR RATING</text>
  </g>

  <!-- Right Panel: Clean Language Matrix -->
  <rect x="506" y="2" width="492" height="261" rx="14" fill="url(#panelBg)" stroke="#D4AF37" stroke-opacity="0.38" stroke-width="1.6"/>
  <path d="M 960 14 L 984 14 L 984 32" fill="none" stroke="#00E5FF" stroke-width="2"/>
  <text x="530" y="34" class="mono" font-size="12" font-weight="700" fill="#FDE68A" letter-spacing="1.2">WEAPON MATRIX // CORE CODE LANGUAGES</text>
  <line x1="530" y1="46" x2="965" y2="46" stroke="#1E293B" stroke-width="1"/>
  {langs_svg}
  <text x="530" y="247" class="mono" font-size="10" fill="#64748B">FILTERED: NON-NOTEBOOK PRODUCTION SOURCE ONLY</text>
</svg>
"""


def render_cp_svg(state: Dict[str, Any]) -> str:
    lc = state["leetcode"]
    cf = state["codeforces"]
    solved = max(1, int(lc["solved_total"]))
    easy_pct = min(100, int(round(lc["easy"] * 100 / max(1, lc["easy_total"]))))
    med_pct = min(100, int(round(lc["medium"] * 100 / max(1, lc["medium_total"]))))
    hard_pct = min(100, int(round(lc["hard"] * 100 / max(1, lc["hard_total"]))))

    contest_str = (
        f'{lc["contest_rating"]} ({lc["contests_attended"]} contests)'
        if lc.get("contests_attended", 0) > 0
        else "Targeting Knight (1,850+)"
    )
    cf_str = (
        f'{cf["rating"]} ({cf["rank"]})'
        if int(cf.get("rating") or 0) > 0
        else "Active Profile (anshtiwarisocial)"
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 205" width="100%" role="img" aria-label="LeetCode and Codeforces Readiness HUD">
  <defs>
    <linearGradient id="cpBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080D17"/>
      <stop offset="100%" stop-color="#0E1525"/>
    </linearGradient>
    <style>
      .mono {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, "SFMono-Regular", monospace; }}
      .sans {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; }}
    </style>
  </defs>

  <!-- Left Panel: LeetCode Live Sync -->
  <rect x="2" y="2" width="590" height="201" rx="14" fill="url(#cpBg)" stroke="#D4AF37" stroke-opacity="0.38" stroke-width="1.6"/>
  <text x="24" y="32" class="mono" font-size="12" font-weight="700" fill="#FDE68A" letter-spacing="1.2">LEETCODE // ALGORITHMIC COMBAT LOG (@{esc(LEETCODE_USER)})</text>
  <line x1="24" y1="44" x2="568" y2="44" stroke="#1E293B" stroke-width="1"/>

  <!-- Big Solved Ring -->
  <circle cx="92" cy="122" r="46" fill="#0B1324" stroke="#00E5FF" stroke-opacity="0.35" stroke-width="6"/>
  <text x="92" y="124" text-anchor="middle" class="mono" font-size="28" font-weight="800" fill="#F8FAFC">{lc["solved_total"]}</text>
  <text x="92" y="143" text-anchor="middle" class="mono" font-size="10" fill="#7DD3FC">SOLVED</text>
  <text x="92" y="185" text-anchor="middle" class="mono" font-size="10" fill="#94A3B8">{lc["acceptance_rate"]}% AC RATE</text>

  <!-- Easy / Med / Hard Bars -->
  <g transform="translate(168, 66)">
    <text x="0" y="14" class="sans" font-size="12.5" font-weight="600" fill="#34D399">Easy</text>
    <text x="210" y="14" text-anchor="end" class="mono" font-size="12" fill="#E2E8F0">{lc["easy"]} / {lc["easy_total"]}</text>
    <rect x="0" y="21" width="210" height="7" rx="3.5" fill="#172033"/>
    <rect x="0" y="21" width="{max(6, int(210 * easy_pct / 100))}" height="7" rx="3.5" fill="#10B981"/>

    <text x="0" y="54" class="sans" font-size="12.5" font-weight="600" fill="#FBBF24">Medium</text>
    <text x="210" y="54" text-anchor="end" class="mono" font-size="12" fill="#E2E8F0">{lc["medium"]} / {lc["medium_total"]}</text>
    <rect x="0" y="61" width="210" height="7" rx="3.5" fill="#172033"/>
    <rect x="0" y="61" width="{max(4, int(210 * med_pct / 100))}" height="7" rx="3.5" fill="#F59E0B"/>

    <text x="0" y="94" class="sans" font-size="12.5" font-weight="600" fill="#F87171">Hard</text>
    <text x="210" y="94" text-anchor="end" class="mono" font-size="12" fill="#E2E8F0">{lc["hard"]} / {lc["hard_total"]}</text>
    <rect x="0" y="101" width="210" height="7" rx="3.5" fill="#172033"/>
    <rect x="0" y="101" width="{int(210 * hard_pct / 100)}" height="7" rx="3.5" fill="#EF4444"/>
  </g>

  <!-- Right Column inside LeetCode Panel -->
  <g transform="translate(405, 70)">
    <text x="0" y="12" class="mono" font-size="10" fill="#94A3B8">{"GLOBAL RANK" if int(lc["ranking"] or 9999999) <= 250000 else "PRIMARY DSA STACK"}</text>
    <text x="0" y="30" class="mono" font-size="14" font-weight="700" fill="#F8FAFC">{f'#{lc["ranking"]:,}' if int(lc["ranking"] or 9999999) <= 250000 else "C++ &amp; Python3"}</text>

    <text x="0" y="60" class="mono" font-size="10" fill="#94A3B8">ACTIVE DAYS / STREAK</text>
    <text x="0" y="78" class="mono" font-size="14" font-weight="700" fill="#00E5FF">{lc["active_days"]}d / {lc["max_streak"]}d max</text>

    <text x="0" y="108" class="mono" font-size="10" fill="#94A3B8">CONTEST STATUS</text>
    <text x="0" y="124" class="sans" font-size="12" font-weight="700" fill="#FDE68A">{esc(contest_str)}</text>
  </g>

  <!-- Right Panel: Verified Credentials & Codeforces -->
  <rect x="610" y="2" width="388" height="201" rx="14" fill="url(#cpBg)" stroke="#AA0505" stroke-opacity="0.55" stroke-width="1.6"/>
  <text x="632" y="32" class="mono" font-size="12" font-weight="700" fill="#FCA5A5" letter-spacing="1.2">CLEARANCE &amp; VERIFIED CREDENTIALS</text>
  <line x1="632" y1="44" x2="974" y2="44" stroke="#1E293B" stroke-width="1"/>

  <g transform="translate(632, 68)">
    <circle cx="6" cy="-4" r="4" fill="#D4AF37"/>
    <text x="18" y="0" class="sans" font-size="13" font-weight="700" fill="#F8FAFC">Oracle Certified — Agentic AI</text>
    <text x="18" y="17" class="mono" font-size="10.5" fill="#94A3B8">Dec 2026 - Dec 2028 | MCP, LangChain, OCI</text>

    <circle cx="6" cy="40" r="4" fill="#00E5FF"/>
    <text x="18" y="44" class="sans" font-size="13" font-weight="700" fill="#F8FAFC">100xDevs — Full-Stack + DevOps</text>
    <text x="18" y="61" class="mono" font-size="10.5" fill="#94A3B8">React, Next.js, Node, Docker, K8s, Terraform</text>

    <circle cx="6" cy="84" r="4" fill="#EF4444"/>
    <text x="18" y="88" class="sans" font-size="13" font-weight="700" fill="#F8FAFC">Codeforces Competitive Profile</text>
    <text x="18" y="105" class="mono" font-size="10.5" fill="#94A3B8">{esc(cf_str)}</text>
  </g>
</svg>
"""


def render_footer_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 92" width="100%" role="img" aria-label="Stark Industries Footer">
  <defs>
    <linearGradient id="footBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#070B13"/>
      <stop offset="50%" stop-color="#111827"/>
      <stop offset="100%" stop-color="#18080D"/>
    </linearGradient>
    <style>
      .mono { font-family: "JetBrains Mono", "Cascadia Code", Consolas, "SFMono-Regular", monospace; }
      .sans { font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; }
    </style>
  </defs>
  <rect x="2" y="2" width="996" height="88" rx="12" fill="url(#footBg)" stroke="#1E293B" stroke-width="1.5"/>
  <line x1="28" y1="22" x2="972" y2="22" stroke="#00E5FF" stroke-opacity="0.3" stroke-width="1"/>
  <text x="500" y="50" text-anchor="middle" class="sans" font-size="14.5" font-weight="700" fill="#FDE68A" letter-spacing="0.6">
    "SOMETIMES YOU GOTTA RUN BEFORE YOU CAN WALK." — LET'S SHIP YOUR NEXT SYSTEM.
  </text>
  <text x="500" y="72" text-anchor="middle" class="mono" font-size="11" fill="#7DD3FC">
    STARK HUD AUTO-SYNC POWERED BY GITHUB ACTIONS · ZERO BROKEN THIRD-PARTY WIDGETS · ANSH TIWARI
  </text>
</svg>
"""


def update_readme_missions(state: Dict[str, Any]) -> None:
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    start_marker = "<!-- STARK_MISSIONS:START -->"
    end_marker = "<!-- STARK_MISSIONS:END -->"
    if start_marker not in content or end_marker not in content:
        return

    rows = [
        "| Repository | Stack | Live / Release | Mission Brief | Updated |",
        "| :--- | :--- | :--- | :--- | :---: |",
    ]
    for r in state["github"].get("recent_repos", [])[:6]:
        name_link = f'[**`{r["name"]}`**]({r["url"]})'
        lang = f'`{r["language"]}`'
        badges = []
        if r.get("homepage"):
            badges.append(f'[Live Demo]({r["homepage"]})')
        if r.get("release"):
            badges.append(f'`{r["release"]}`')
        if int(r.get("stars") or 0) > 0:
            badges.append(f'★ {r["stars"]}')
        live_col = " · ".join(badges) if badges else "Source Ready"
        desc = r["description"].replace("|", "/")
        if len(desc) > 95:
            desc = desc[:92].rstrip() + "..."
        rows.append(f"| {name_link} | {lang} | {live_col} | {desc} | `{r['pushed_at']}` |")

    block = f"{start_marker}\n" + "\n".join(rows) + f"\n{end_marker}"
    new_content = re.sub(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        block,
        content,
        flags=re.S,
    )
    README_PATH.write_text(new_content, encoding="utf-8")


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))

    state["github"] = merge_github_data(state)
    state["leetcode"] = fetch_leetcode(state)
    state["codeforces"] = fetch_codeforces(state)
    state["last_updated_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    (ASSETS_DIR / "stark-hero.svg").write_text(render_hero_svg(state), encoding="utf-8")
    (ASSETS_DIR / "stark-telemetry.svg").write_text(render_telemetry_svg(state), encoding="utf-8")
    (ASSETS_DIR / "stark-cp-hud.svg").write_text(render_cp_svg(state), encoding="utf-8")
    (ASSETS_DIR / "stark-footer.svg").write_text(render_footer_svg(), encoding="utf-8")
    update_readme_missions(state)
    print(f"Stark HUD synchronized at {state['last_updated_utc']}")


if __name__ == "__main__":
    main()
