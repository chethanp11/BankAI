# BankAI

BankAI explores how to organize AI tools around banking workflows. The most developed example is fraud investigation, where an analyst needs to understand why a transaction was flagged and what happens next.

## Follow a transaction

| Stage | What to inspect |
| --- | --- |
| Explore the proposed interface | The [investigator interface](interfaces/vertical_ui/fraud_investigator_ui/) contains placeholders for case review and dashboards. |
| Assess risk | The [detection tool](bank_verticals/fraud_mcp/tools/detect_fraud.py) combines rules, pattern matching and behavior scoring. |
| Decide whether to escalate | The [detection flow](bank_verticals/fraud_mcp/flows/detect_and_escalate_flow.py) connects the assessment to case escalation. |
| Resolve the alert | The [resolution flow](bank_verticals/fraud_mcp/flows/resolve_alert_flow.py) covers log retrieval, resolution and notification. |

## Project scope

Start with the [fraud module](bank_verticals/fraud_mcp/) and trace a synthetic transaction through the code. The other [banking verticals](bank_verticals/) and [shared functions](bank_horizontals/) include placeholders for future services.
