# IAM notes (tighten progressively)
- Distinct Service Accounts: CI (build/push), TRAIN (Vertex jobs), SERVE (endpoints)
- Replace broad roles with custom roles per least privilege
- Consider Org Policies: enforce CMEK, restrict public egress, disable external IPs
- Prefer Workload Identity Federation for CI (no JSON keys)
