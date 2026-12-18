#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="361"
SKILL_SLUG="sal-inbound-speed-to-lead-routing"
REPO_URL="https://github.com/vbc-official/sal-inbound-speed-to-lead-routing.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Inbound Lead Sources" "Demo request forms, pricing inquiries, chat widgets, and event scans."
  printf '  - %s: %s\n' "Territory & Segment Rules" "Account ownership, employee-size bands, named-account lists, and round-robin pools."
  printf '  - %s: %s\n' "Enrichment & Scoring Tools" "Clearbit/ZoomInfo/Apollo APIs or CRM matching logic for instant firmographics."
  printf '  - %s: %s\n' "SLA & Escalation Targets" "Response time targets by tier (e.g., <5 min for Tier 1/2, automated nurture for Tier 3)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Inbound routing flowchart covering existing customers, open opps, named accounts, and round-robin."
  printf '%s\n' "2. [ ] Minimalist form specification + real-time enrichment field mapping."
  printf '%s\n' "3. [ ] Instant calendar booking and 5-minute/10-minute escalation alert configuration."
  printf '%s\n' "4. [ ] Weekly inbound funnel dashboard (Submissions -> Booked -> Held -> Qualified)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
