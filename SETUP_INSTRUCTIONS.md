# How to Launch Your Iron Man (`ansh1325/ansh1325`) GitHub Profile

## Step 1: Flip `ansh1325/ansh1325` from Private to Public
Currently on GitHub, `https://github.com/ansh1325/ansh1325` is **Private** (with 3 old Aug 2025 commits), so nothing appears on your profile page!
1. Open `https://github.com/ansh1325/ansh1325/settings` -> scroll to **Danger Zone** -> **Change repository visibility** -> **Make Public**.

## Step 2: Push This Iron Man Profile Repo
From PowerShell inside `D:\ansh-resume-studio\repos\ansh1325`:
```powershell
cd D:\ansh-resume-studio\repos\ansh1325
git remote add origin https://github.com/ansh1325/ansh1325.git
# Pull existing history safely if needed, or replace the old 2025 draft intentionally:
git push -u origin main --force-with-lease
```
*(Note: Wait — only use `--force-with-lease` if you are okay replacing the old 3-commit Aug 2025 draft shown in our audit! Since all 3 old commits were just your broken 2025 `README.md`, replacing them cleanly is completely safe.)*

## Step 3: Trigger Both Workflows Once (Auto-Sync Forever After)
1. Go to `https://github.com/ansh1325/ansh1325/actions`.
2. Enable workflows if prompted.
3. Click **`J.A.R.V.I.S. // Stark HUD Auto-Sync`** -> **`Run workflow`**.
4. Click **`Stark Contribution Snake`** -> **`Run workflow`** (this turns `assets/stark-snake.svg` into your glowing cyan/gold contribution snake!).
5. *(Optional for private commits + instant webhook updates)*:
   - Go to **Repo Settings -> Secrets and variables -> Actions -> New repository secret** -> add **`PROFILE_PAT`** (a GitHub Personal Access Token with `read:user` and `repo` scopes) so private repository commit counts also count in your telemetry!

## Step 4: Fix the 3 Quick Things on `github.com/ansh1325` UI
1. **Left Sidebar (`Edit profile`):**
   - **Photo:** Upload a clean studio portrait (matching LinkedIn & LeetCode).
   - **Name:** `Ansh Tiwari`
   - **Bio:** `Building Autonomous AI Agents, RAG Pipelines & Production MVPs (Python · TypeScript · FastAPI · Next.js) | Oracle Certified | Available for Builds & SWE '28 Roles`
   - **Location:** `India` | **Email:** `anshtiwarisocial@gmail.com` | **Socials:** LinkedIn, LeetCode (`https://leetcode.com/u/ansh1325/`), Codeforces, X.
2. **Re-curate Your 6 Pinned Cards (`Customize your pins`):**
   - Pin: `OutboundOS`, `Ai-interviewer-opensource`, `athens`, `RAG-AI-AGENT`, `AI-AGENT-CLI-CODING`, `ORCHESTRATOR` (or `stream`).
   - Add concise 1-line Descriptions, Live Demo URLs, and 5–8 Topics to each of those 6 repos!
3. **Fix `Ai-interviewer-opensource`:** Fix the failing Vercel Production check on commit `2b7263a` and the broken Mermaid diagram inside its README.
