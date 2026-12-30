# IT Incident Response & Escalation SOP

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
