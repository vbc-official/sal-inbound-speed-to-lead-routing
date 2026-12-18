#!/usr/bin/env python3
"""Python runner and input validator for sal-inbound-speed-to-lead-routing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "361",
  "slug": "sal-inbound-speed-to-lead-routing",
  "title": "Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification",
  "description": "Builds automated inbound lead routing, enrichment, instant calendar scheduling, and sub-5-minute SLA workflows to maximize conversion of high-intent demo requests.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Inbound Lead Sources",
      "detail": "Demo request forms, pricing inquiries, chat widgets, and event scans."
    },
    {
      "field": "Territory & Segment Rules",
      "detail": "Account ownership, employee-size bands, named-account lists, and round-robin pools."
    },
    {
      "field": "Enrichment & Scoring Tools",
      "detail": "Clearbit/ZoomInfo/Apollo APIs or CRM matching logic for instant firmographics."
    },
    {
      "field": "SLA & Escalation Targets",
      "detail": "Response time targets by tier (e.g., <5 min for Tier 1/2, automated nurture for Tier 3)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Minimize Form Friction and Enrich Automatically",
      "actions": [
        "Limit web forms to 3-4 essential fields (Work Email, Name, Company, optional Use Case) to maximize form completion.",
        "Trigger real-time domain enrichment to append headcount, industry, and location within seconds of submission."
      ]
    },
    {
      "stepTitle": "Execute Deterministic Lead-to-Account Matching",
      "actions": [
        "Check incoming domain against existing customers (route to CSM/AM), open opportunities (route to deal owner), and named accounts.",
        "Route net-new qualified leads into weighted round-robin pools by segment (Enterprise, Mid-Market, SMB)."
      ]
    },
    {
      "stepTitle": "Deploy Instant Calendar Booking on Thank-You Page",
      "actions": [
        "Display the assigned rep's live calendar immediately after form submission for qualified Tier 1 and Tier 2 leads.",
        "Send an automated confirmation email with a brief agenda and reschedule link."
      ]
    },
    {
      "stepTitle": "Enforce Sub-5-Minute Fallback Alerts and Reassignment",
      "actions": [
        "If a qualified lead does not book on the thank-you page, fire instant Slack/SMS/CRM alerts to the assigned rep.",
        "Auto-reassign unworked leads to a backup pool after 10 minutes so no high-intent lead goes cold."
      ]
    },
    {
      "stepTitle": "Audit Speed-to-Lead and Show Rates Weekly",
      "actions": [
        "Track median time-to-first-touch, thank-you-page booking rate, and meeting show rate by source.",
        "Run automated pre-meeting reminders (24h and 1h prior) to keep inbound show rates above 80%."
      ]
    }
  ],
  "rules": [
    "Tier 1 & 2 Inbound SLA: <= 5 minutes to first human touch (or instant calendar booking on submit).",
    "Auto-Reassignment Timer: Unclaimed high-intent leads reroute after 10 minutes during business hours.",
    "Target Inbound Form-to-Booked-Meeting Rate >= 50%; Target Meeting Show Rate >= 80%."
  ],
  "pitfalls": [
    "Routing leads via batch CSV uploads once a day, guaranteeing competitors reach the buyer first.",
    "Putting 12 mandatory fields on the demo form, killing conversion before routing even begins.",
    "Letting existing customer support inquiries or students enter the AE round-robin queue."
  ],
  "checklist": [
    "Inbound routing flowchart covering existing customers, open opps, named accounts, and round-robin.",
    "Minimalist form specification + real-time enrichment field mapping.",
    "Instant calendar booking and 5-minute/10-minute escalation alert configuration.",
    "Weekly inbound funnel dashboard (Submissions -> Booked -> Held -> Qualified)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
