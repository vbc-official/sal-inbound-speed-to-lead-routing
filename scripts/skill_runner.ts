import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
