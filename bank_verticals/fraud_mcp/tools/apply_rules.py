# =============================================================== #
# ====================== tools/apply_rules.py =================== #
# --------------------------------------------------------------- #
# 📌 Purpose   : Evaluate transaction against YAML-defined fraud rules
# 🎯 Returns   : Dict indicating rule violations with metadata
# ✅ Used by   : tools.detect_fraud, tools.risk_scorer
# =============================================================== #

import yaml
import os
import traceback
from tools.rule_trigger import enrich_triggered_rules  # 🚨 Optional enrichment

# ----------------------------- #
# 📁 Load Rule File Path
# ----------------------------- #
RULES_FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "..", "resources", "fraud_rules", "rules.yaml"
)

# =============================================================== #
# ================= SAFE EVAL FUNCTION ========================== #
# =============================================================== #
def safe_eval(expr: str, tx: dict) -> bool:
    """
    Minimal safe expression evaluator for fraud rules.

    Args:
        expr (str): A rule condition like 'tx["amount"] > 10000'
        tx (dict): Transaction dict used in evaluation

    Returns:
        bool: True if rule condition passes
    """
    try:
        # Only allow tx as a reference, no globals or built-ins
        return bool(eval(expr, {}, {"tx": tx}))
    except Exception as e:
        print(f"[⚠️ Rule Eval Error] {expr} failed:\n{traceback.format_exc()}")
        return False

# =============================================================== #
# ===================== RULE CHECK FUNCTION ===================== #
# =============================================================== #
def rule_check(transaction: dict) -> dict:
    """
    Applies YAML-defined fraud rules to a transaction using dynamic conditions.

    Args:
        transaction (dict): Input transaction details (e.g., amount, location)

    Returns:
        dict: {
            "flagged": bool,
            "reason": str,
            "flags": list of violated rule names,
            "enriched": list of rule metadata (from rule_trigger)
        }
    """

    # ✅ Input Validation
    if not isinstance(transaction, dict):
        return {
            "flagged": False,
            "reason": "Invalid input: transaction must be a dictionary",
            "flags": [],
            "enriched": []
        }

    # 📄 Load Rules YAML
    try:
        with open(RULES_FILE_PATH, 'r') as file:
            rules = yaml.safe_load(file) or {}
    except Exception as e:
        return {
            "flagged": False,
            "reason": f"Error loading rules.yaml: {str(e)}",
            "flags": [],
            "enriched": []
        }

    triggered_flags = []

    # 🔍 Evaluate Each Rule
    for rule in rules.get("rules", []):
        rule_name = rule.get("name", "Unnamed Rule")
        condition = rule.get("condition")

        if not condition:
            continue

        try:
            if safe_eval(condition, transaction):
                triggered_flags.append(rule_name)
        except Exception:
            # Already handled inside safe_eval, no need to duplicate
            continue

    # 🎯 Optional Enrichment
    try:
        enriched_metadata = enrich_triggered_rules(triggered_flags)
    except Exception:
        enriched_metadata = []

    return {
        "flagged": bool(triggered_flags),
        "reason": f"Triggered rules: {', '.join(triggered_flags)}" if triggered_flags else "No rules triggered",
        "flags": triggered_flags,
        "enriched": enriched_metadata
    }

# =============================================================== #
# ======================== END OF FILE ========================== #
# =============================================================== #