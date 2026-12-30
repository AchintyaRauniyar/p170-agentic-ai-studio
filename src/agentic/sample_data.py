"""Deterministic local knowledge base and CSV dataset seeder for P_170."""

from __future__ import annotations

import csv
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
KB_DIR = DATA_DIR / "knowledge_base"
DATASETS_DIR = DATA_DIR / "datasets"
DEFAULT_DB_PATH = DATA_DIR / "agent_memory.db"

KB_DOCUMENTS: dict[str, str] = {
    "hr_leave_policy.md": """# HR Leave & Hybrid Work Policy

## Annual & Sick Leave Entitlement
- Full-time employees receive **24 days of paid annual leave** per calendar year (accrued at 2 days/month).
- Employees receive **12 days of paid sick leave** per year. Medical certificates are required for absences exceeding 3 consecutive working days.
- Up to **10 unused annual leave days** may be carried forward to the next calendar year.

## Parental & Special Leave
- Maternity leave: **26 weeks** fully paid; Paternity leave: **15 working days** fully paid.
- Bereavement leave: **5 working days**; Marriage leave: **5 working days**.

## Hybrid Work & Core Hours
- Standard hybrid schedule: **3 days in-office** (Tue–Thu) and **2 days remote** (Mon, Fri).
- Core collaboration hours are **10:30 AM – 4:00 PM IST**.
- Approval flow: Leave requests up to 3 days require Line Manager approval; requests exceeding 5 days require Department Head sign-off at least 10 days in advance.
""",
    "it_incident_sop.md": """# IT Incident Response & Escalation SOP

## Severity Classification
- **SEV-1 (Critical):** Full service outage, data breach, or payment downtime. Initial response SLA: **15 minutes**. Resolution target: **2 hours**. Notify VP Engineering & Incident Commander immediately.
- **SEV-2 (High):** Major feature degraded affecting >20% of users or API error rate >5%. Initial response SLA: **30 minutes**. Resolution target: **4 hours**.
- **SEV-3 (Medium):** Non-critical bug or single-region latency spike. Response SLA: **2 hours**. Resolution target: **1 business day**.
- **SEV-4 (Low):** Cosmetic issues, minor documentation errors, or feature requests. Response SLA: **1 business day**.

## Standard Response Checklist
1. Acknowledge alert and assign an Incident Owner in the ticketing system.
2. Isolate impacted service, capture logs, and verify rollback readiness.
3. Publish status updates every 30 minutes for SEV-1/SEV-2 incidents.
4. Conduct a blameless post-mortem within 48 hours documenting Root Cause Analysis (RCA) and preventive action items.
""",
    "cloud_cost_guidelines.md": """# Cloud FinOps & Cost Optimization Guidelines

## Budget Thresholds & Alerts
- Monthly staging budget cap: **$5,000**. Production cap: **$45,000**.
- Automated anomaly alerts trigger when daily spend exceeds **125% of the 14-day rolling average**.
- Any unscheduled resource spike above **$500/day** requires a FinOps review ticket assigned to the Cloud Platform Team.

## Mandatory Optimization Practices
- Auto-shutdown non-production VMs and dev clusters outside **8:00 AM – 8:00 PM** on weekdays (estimated savings: 38%).
- Enforce **S3 / Blob lifecycle policies** archiving raw logs older than 90 days to cold storage.
- Right-size instances with average CPU utilization below **20%** over 14 consecutive days.
- Reserve baseline compute capacity for 1-year Savings Plans (28–42% discount over on-demand pricing).
""",
    "campus_placement_handbook.md": """# Campus Placement & Capstone Submission Handbook

## Eligibility Criteria
- Minimum CGPA: **6.5 / 10.0** with **no active backlogs** at the time of interview registration.
- Mandatory attendance of at least **75%** in pre-placement technical workshops and mock interviews.

## Capstone Project Evaluation Rubric (100 Marks)
- Problem Definition & Literature Survey: **15 marks**
- System Architecture & Technical Implementation: **35 marks**
- Experimental Validation, Testing & Benchmarking: **20 marks**
- Live Demo & Viva Voce Defense: **20 marks**
- Documentation, Report Quality & Ethical AI Discussion: **10 marks**

## Submission Checklist
- Submit source code repository, README with reproducible run instructions, automated test output, and PDF/DOCX project report at least 48 hours before final defense.
""",
    "product_sla_policy.md": """# Enterprise SaaS Product SLA & Support Policy

## Availability Commitments
- **Standard Tier:** 99.5% monthly uptime (max ~3.6 hours unplanned downtime/month).
- **Enterprise Tier:** 99.95% monthly uptime (max ~21.6 minutes unplanned downtime/month).

## Service Credit Remedies
- Uptime 99.0% – 99.94% (Enterprise): **10% monthly fee credit**.
- Uptime 98.0% – 98.99%: **20% monthly fee credit**.
- Uptime below 98.0%: **35% monthly fee credit** plus executive escalation call.

## Support Escalation Channels
- Tier-1 Helpdesk triages customer tickets within 1 hour.
- Tier-2 Engineering resolves API/integration bugs and opens engineering action tickets.
- Automated triage agents must flag any ticket labeled `Critical` or `Security` with High/Critical priority and link the relevant SLA tier.
""",
}


def _generate_sales_csv(path: Path) -> None:
    regions = ["North", "South", "East", "West"]
    products = ["CloudSuite", "DataPulse", "EdgeSensor", "AgentHub"]
    rows: list[list[object]] = [
        ["order_id", "quarter", "region", "product", "units", "revenue_usd", "cost_usd", "margin_pct"]
    ]
    idx = 1
    base_price = {"CloudSuite": 1200, "DataPulse": 950, "EdgeSensor": 600, "AgentHub": 1500}
    cost_ratio = {"CloudSuite": 0.42, "DataPulse": 0.48, "EdgeSensor": 0.61, "AgentHub": 0.36}
    region_mult = {"North": 1.15, "South": 1.32, "East": 0.88, "West": 1.05}

    for q_idx, quarter in enumerate(["Q1", "Q2", "Q3", "Q4"], start=1):
        for r_idx, region in enumerate(regions):
            for p_idx, product in enumerate(products):
                units = int(round((18 + q_idx * 4 + p_idx * 3 + r_idx * 2) * region_mult[region]))
                # Deliberate Q4 South AgentHub surge (interesting anomaly/insight)
                if quarter == "Q4" and region == "South" and product == "AgentHub":
                    units = 115
                revenue = round(units * base_price[product] * (1.0 + 0.03 * (q_idx - 1)), 2)
                cost = round(revenue * cost_ratio[product], 2)
                margin_pct = round(((revenue - cost) / revenue) * 100.0, 2)
                rows.append([f"ORD-{idx:03d}", quarter, region, product, units, revenue, cost, margin_pct])
                idx += 1

    with path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def _generate_support_tickets_csv(path: Path) -> None:
    categories = ["Billing", "API_Error", "Authentication", "Performance", "Feature_Request"]
    priorities = ["Low", "Medium", "High", "Critical"]
    statuses = ["Open", "In Progress", "Resolved", "Escalated"]
    rows: list[list[object]] = [
        ["ticket_id", "category", "priority", "status", "response_mins", "resolution_hrs", "customer_tier"]
    ]
    for i in range(1, 51):
        cat = categories[(i * 3) % len(categories)]
        if cat == "API_Error" and i % 4 == 0:
            prio = "Critical"
            status = "Escalated"
            resp = 42 + (i % 25)
            res_hrs = 6.5 + (i % 5)
            tier = "Enterprise"
        elif cat == "Authentication" and i % 5 == 0:
            prio = "High"
            status = "Open"
            resp = 28 + (i % 15)
            res_hrs = 4.2 + (i % 4)
            tier = "Enterprise"
        else:
            prio = priorities[(i + 1) % 3]
            status = statuses[i % len(statuses)]
            resp = 12 + (i * 7) % 35
            res_hrs = round(1.2 + ((i * 1.3) % 8.0), 1)
            tier = "Enterprise" if i % 2 == 0 else "Standard"
        rows.append([f"SUP-{1000 + i}", cat, prio, status, resp, round(res_hrs, 1), tier])

    with path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def _generate_energy_csv(path: Path) -> None:
    zones = ["Assembly_A", "HVAC_Main", "Server_Room", "Packaging_B"]
    rows: list[list[object]] = [
        ["reading_id", "day", "zone", "energy_kwh", "peak_kw", "temp_c", "occupancy"]
    ]
    idx = 1
    for day in range(1, 13):
        for z_idx, zone in enumerate(zones):
            base_kwh = {"Assembly_A": 420.0, "HVAC_Main": 310.0, "Server_Room": 540.0, "Packaging_B": 260.0}[zone]
            wave = 22.0 * math.sin(day * 0.65 + z_idx)
            kwh = round(base_kwh + wave + (z_idx * 4.5), 1)
            temp_c = round(23.0 + z_idx * 1.2 + 1.8 * math.cos(day * 0.5), 1)
            occ = 12 + ((day * 5 + z_idx * 7) % 32)
            # Inject 3 clear anomalies for outlier detection
            if (day == 6 and zone == "Assembly_A") or (day == 10 and zone == "HVAC_Main"):
                kwh = round(kwh * 2.15, 1)
                temp_c = round(temp_c + 9.5, 1)
            if day == 9 and zone == "Server_Room":
                kwh = round(kwh * 1.88, 1)
                temp_c = round(temp_c + 8.0, 1)
            peak_kw = round(kwh / 10.5, 1)
            rows.append([f"ENR-{idx:03d}", f"Day-{day:02d}", zone, kwh, peak_kw, temp_c, occ])
            idx += 1

    with path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def ensure_sample_data(force: bool = False) -> tuple[list[Path], list[Path]]:
    """Create sample knowledge base docs and CSV datasets if missing."""
    KB_DIR.mkdir(parents=True, exist_ok=True)
    DATASETS_DIR.mkdir(parents=True, exist_ok=True)

    kb_paths: list[Path] = []
    for filename, content in KB_DOCUMENTS.items():
        p = KB_DIR / filename
        if force or not p.exists():
            p.write_text(content.strip() + "\n", encoding="utf-8")
        kb_paths.append(p)

    ds_builders = {
        "quarterly_sales.csv": _generate_sales_csv,
        "support_tickets.csv": _generate_support_tickets_csv,
        "smart_factory_energy.csv": _generate_energy_csv,
    }
    ds_paths: list[Path] = []
    for filename, builder in ds_builders.items():
        p = DATASETS_DIR / filename
        if force or not p.exists():
            builder(p)
        ds_paths.append(p)

    return kb_paths, ds_paths


if __name__ == "__main__":
    kbs, dss = ensure_sample_data(force=True)
    print(f"Seeded {len(kbs)} KB documents in {KB_DIR}")
    print(f"Seeded {len(dss)} CSV datasets in {DATASETS_DIR}")
