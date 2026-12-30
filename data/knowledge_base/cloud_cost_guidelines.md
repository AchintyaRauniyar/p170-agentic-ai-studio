# Cloud FinOps & Cost Optimization Guidelines

## Budget Thresholds & Alerts
- Monthly staging budget cap: **$5,000**. Production cap: **$45,000**.
- Automated anomaly alerts trigger when daily spend exceeds **125% of the 14-day rolling average**.
- Any unscheduled resource spike above **$500/day** requires a FinOps review ticket assigned to the Cloud Platform Team.

## Mandatory Optimization Practices
- Auto-shutdown non-production VMs and dev clusters outside **8:00 AM – 8:00 PM** on weekdays (estimated savings: 38%).
- Enforce **S3 / Blob lifecycle policies** archiving raw logs older than 90 days to cold storage.
- Right-size instances with average CPU utilization below **20%** over 14 consecutive days.
- Reserve baseline compute capacity for 1-year Savings Plans (28–42% discount over on-demand pricing).
