# Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification (Phân luồng và phản hồi Lead Inbound dưới 5 phút tối ưu tỷ lệ chốt)

> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-inbound-speed-to-lead-routing` | **License:** MIT

- **EN:** Builds automated inbound lead routing, enrichment, instant calendar scheduling, and sub-5-minute SLA workflows to maximize conversion of high-intent demo requests.
- **VI:** **Phân luồng và phản hồi Lead Inbound dưới 5 phút tối ưu tỷ lệ chốt** - Thiết lập quy trình tự động làm giàu dữ liệu, phân tuyến lead inbound, đặt lịch họp tức thì và cam kết SLA dưới 5 phút để tối đa hóa chuyển đổi từ yêu cầu demo ý định cao.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification** (**Phân luồng và phản hồi Lead Inbound dưới 5 phút tối ưu tỷ lệ chốt**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Fixing low demo-request-to-held-meeting conversion rates caused by slow manual lead assignment.
- Designing inbound routing logic across territories, company sizes, and existing customer/account ownership.
- Implementing instant web-form qualification and direct AE calendar booking.

**Sample Prompts (EN / VI):**
- *"Use `sal-inbound-speed-to-lead-routing` to execute Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification for my current project."*
- *"Áp dụng skill `sal-inbound-speed-to-lead-routing` (Phân luồng và phản hồi Lead Inbound dưới 5 phút tối ưu tỷ lệ chốt) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lead intent decays exponentially after 5 minutes; speed-to-lead is the highest-leverage inbound conversion driver.
- Never force high-intent buyers through multi-day email ping-pong when instant calendar booking is possible.
- Enrich in the background rather than adding 10 friction-heavy fields to the demo request form.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Inbound Lead Sources** | Demo request forms, pricing inquiries, chat widgets, and event scans. |
| **Territory & Segment Rules** | Account ownership, employee-size bands, named-account lists, and round-robin pools. |
| **Enrichment & Scoring Tools** | Clearbit/ZoomInfo/Apollo APIs or CRM matching logic for instant firmographics. |
| **SLA & Escalation Targets** | Response time targets by tier (e.g., <5 min for Tier 1/2, automated nurture for Tier 3). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Inbound Lead Sources": "<Demo request forms, pricing inquiries, chat widg>",
  "Territory & Segment Rules": "<Account ownership, employee-size bands, named-ac>",
  "Enrichment & Scoring Tools": "<Clearbit/ZoomInfo/Apollo APIs or CRM matching lo>",
  "SLA & Escalation Targets": "<Response time targets by tier (e.g., <5 min for >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Minimize Form Friction and Enrich Automatically
  - Limit web forms to 3-4 essential fields (Work Email, Name, Company, optional Use Case) to maximize form completion.
  - Trigger real-time domain enrichment to append headcount, industry, and location within seconds of submission.

### Step 2: Execute Deterministic Lead-to-Account Matching
  - Check incoming domain against existing customers (route to CSM/AM), open opportunities (route to deal owner), and named accounts.
  - Route net-new qualified leads into weighted round-robin pools by segment (Enterprise, Mid-Market, SMB).

### Step 3: Deploy Instant Calendar Booking on Thank-You Page
  - Display the assigned rep's live calendar immediately after form submission for qualified Tier 1 and Tier 2 leads.
  - Send an automated confirmation email with a brief agenda and reschedule link.

### Step 4: Enforce Sub-5-Minute Fallback Alerts and Reassignment
  - If a qualified lead does not book on the thank-you page, fire instant Slack/SMS/CRM alerts to the assigned rep.
  - Auto-reassign unworked leads to a backup pool after 10 minutes so no high-intent lead goes cold.

### Step 5: Audit Speed-to-Lead and Show Rates Weekly
  - Track median time-to-first-touch, thank-you-page booking rate, and meeting show rate by source.
  - Run automated pre-meeting reminders (24h and 1h prior) to keep inbound show rates above 80%.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Tier 1 & 2 Inbound SLA: <= 5 minutes to first human touch (or instant calendar booking on submit).
- Auto-Reassignment Timer: Unclaimed high-intent leads reroute after 10 minutes during business hours.
- Target Inbound Form-to-Booked-Meeting Rate >= 50%; Target Meeting Show Rate >= 80%.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Routing leads via batch CSV uploads once a day, guaranteeing competitors reach the buyer first.
- [!] Putting 12 mandatory fields on the demo form, killing conversion before routing even begins.
- [!] Letting existing customer support inquiries or students enter the AE round-robin queue.

### Verification Checklist
- [ ] Inbound routing flowchart covering existing customers, open opps, named accounts, and round-robin.
- [ ] Minimalist form specification + real-time enrichment field mapping.
- [ ] Instant calendar booking and 5-minute/10-minute escalation alert configuration.
- [ ] Weekly inbound funnel dashboard (Submissions -> Booked -> Held -> Qualified).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sal-inbound-speed-to-lead-routing.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sal-inbound-speed-to-lead-routing` (Windows) or `~/.gemini/config/plugins/sal-inbound-speed-to-lead-routing` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sal-inbound-speed-to-lead-routing/` into `.agents/skills/sal-inbound-speed-to-lead-routing` or `.claude/skills/sal-inbound-speed-to-lead-routing`.

### Repository Layout / Cấu trúc tệp
```text
sal-inbound-speed-to-lead-routing/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sal-inbound-speed-to-lead-routing/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
