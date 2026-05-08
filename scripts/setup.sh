#!/usr/bin/env bash
# scripts/setup.sh
#
# One-command setup for data-ai-linkedin-skills.
# Idempotent: safe to run multiple times.
#
# What this does:
#   1. Verifies Python 3.11+, Node 20+, FFmpeg
#   2. Installs Python deps (requirements.txt) into .venv
#   3. Installs Node deps (package.json)
#   4. Creates .env from .env.example if missing
#   5. Creates outputs/ subdirectories
#   6. Prints a checklist of remaining manual steps

set -euo pipefail

# ── Pretty output ─────────────────────────────────────────────────────
GREEN="\033[0;32m"
YELLOW="\033[0;33m"
RED="\033[0;31m"
BOLD="\033[1m"
RESET="\033[0m"

ok()    { printf "${GREEN}✓${RESET} %s\n" "$*"; }
warn()  { printf "${YELLOW}!${RESET} %s\n" "$*"; }
fail()  { printf "${RED}✗${RESET} %s\n" "$*" >&2; }
step()  { printf "\n${BOLD}%s${RESET}\n" "$*"; }

# ── Paths ─────────────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${REPO_ROOT}"

# ── 1. Tool checks ────────────────────────────────────────────────────
step "1/5  Checking required tools"

check_python() {
  if ! command -v python3 >/dev/null 2>&1; then
    fail "python3 not found — install Python 3.11+ (https://www.python.org/downloads/)"
    return 1
  fi
  local version
  version="$(python3 -c 'import sys; print("{}.{}".format(sys.version_info[0], sys.version_info[1]))')"
  local major minor
  major="${version%%.*}"
  minor="${version##*.}"
  if [[ "${major}" -lt 3 ]] || { [[ "${major}" -eq 3 ]] && [[ "${minor}" -lt 11 ]]; }; then
    fail "Python 3.11+ required (found ${version})"
    return 1
  fi
  ok "Python ${version}"
}

check_node() {
  if ! command -v node >/dev/null 2>&1; then
    fail "node not found — install Node 20+ (https://nodejs.org/)"
    return 1
  fi
  local version major
  version="$(node -v)"            # e.g. v22.4.0
  major="${version#v}"
  major="${major%%.*}"
  if [[ "${major}" -lt 20 ]]; then
    fail "Node 20+ required (found ${version})"
    return 1
  fi
  ok "Node ${version}"
}

check_ffmpeg() {
  if command -v ffmpeg >/dev/null 2>&1; then
    ok "ffmpeg $(ffmpeg -version | head -n1 | awk '{print $3}')"
  else
    warn "ffmpeg not found on PATH — animated post generation will use the bundled @ffmpeg-installer/ffmpeg binary instead. Install via: brew install ffmpeg"
  fi
}

check_python
check_node
check_ffmpeg

# ── 2. Python deps ────────────────────────────────────────────────────
step "2/5  Installing Python dependencies"

if [[ ! -d ".venv" ]]; then
  python3 -m venv .venv
  ok "Created .venv"
else
  ok ".venv already exists"
fi

# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip --quiet
python -m pip install -r requirements.txt --quiet
ok "Installed $(wc -l < requirements.txt | tr -d ' ') packages from requirements.txt"
deactivate

# ── 3. Node deps ──────────────────────────────────────────────────────
step "3/5  Installing Node dependencies"

if [[ -f "package-lock.json" ]]; then
  npm ci --silent
  ok "Ran npm ci"
else
  npm install --silent
  ok "Ran npm install"
fi

# ── 4. .env ───────────────────────────────────────────────────────────
step "4/5  Bootstrapping .env"

if [[ -f ".env" ]]; then
  ok ".env already exists — leaving untouched"
elif [[ -f ".env.example" ]]; then
  cp .env.example .env
  ok "Created .env from .env.example"
else
  warn ".env.example not found — skipping"
fi

# ── 5. outputs/ tree ──────────────────────────────────────────────────
step "5/5  Creating outputs/ tree"

mkdir -p \
  outputs/single-image \
  outputs/carousel \
  outputs/pdf \
  outputs/animated \
  outputs/comments \
  outputs/drafts
ok "Created outputs/ subdirectories (single-image, carousel, pdf, animated, comments, drafts)"

# ── Manual setup checklist ────────────────────────────────────────────
step "Setup complete — manual steps remaining"

cat <<'EOF'

  Open .env and fill in the keys you plan to use:

  Tier 1 (recommended):
    [ ] RECRAFT_API_TOKEN     → https://www.recraft.ai/   (image generation)
    [ ] PUBLORA_API_KEY       → https://publora.com/      (LinkedIn posting)
    [ ] EXA_API_KEY           → https://exa.ai/           (web search for hot takes)

  Tier 2 (optional, for animated posts and large assets):
    [ ] CLOUDFLARE_R2_ACCESS_KEY
    [ ] CLOUDFLARE_R2_SECRET_KEY
    [ ] CLOUDFLARE_R2_BUCKET
    [ ] CLOUDFLARE_R2_ENDPOINT
    [ ] CLOUDFLARE_R2_PUBLIC_URL  (custom domain or pub-*.r2.dev URL)

  Optional (raises GitHub rate limit from 60/hr to 5000/hr):
    [ ] GITHUB_TOKEN          → https://github.com/settings/tokens

  OAuth-based MCP servers (sign in once via Claude Code):
    [ ] Canva MCP             → /mcp connect canva
    [ ] Notion MCP            → /mcp connect notion

  Canva templates:
    [ ] Build the 7 templates in templates/canva-templates.md
    [ ] Paste each Canva design ID back into the table (§1)

  Re-run scripts/setup.sh anytime — it's idempotent.

EOF

ok "Done"
