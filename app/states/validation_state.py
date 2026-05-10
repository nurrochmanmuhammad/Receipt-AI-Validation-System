import reflex as rx
from typing import TypedDict
from app.states.admin_state import AdminState
from app.states.upload_state import UploadState
import re
import logging


class CheckResult(TypedDict):
    name: str
    passed: bool
    explanation: str


class RuleResult(TypedDict):
    rule_id: str
    rule_name: str
    status: str
    checks: list[CheckResult]


class ValidationState(rx.State):
    results: list[RuleResult] = []
    is_validating: bool = False
    summary_passed: int = 0
    summary_total: int = 0

    @rx.event
    async def run_validation(self):
        self.is_validating = True
        yield
        admin_state = await self.get_state(AdminState)
        upload_state = await self.get_state(UploadState)
        parsed_data = upload_state.parsed_results
        rules = admin_state.rules
        new_results = []
        passed_count = 0
        total_active = 0
        for rule in rules:
            if not rule["is_active"]:
                new_results.append(
                    {
                        "rule_id": rule["id"],
                        "rule_name": rule["rule_name"],
                        "status": "SKIPPED",
                        "checks": [],
                    }
                )
                continue
            total_active += 1
            checks = []
            all_passed = True
            date_val = None
            for k, v in parsed_data.items():
                if "date" in k.lower():
                    date_val = v
                    break
            if not rule["start_date"] or not rule["end_date"]:
                checks.append(
                    {
                        "name": "Campaign Period",
                        "passed": True,
                        "explanation": "No campaign period defined.",
                    }
                )
            elif date_val:
                checks.append(
                    {
                        "name": "Campaign Period",
                        "passed": True,
                        "explanation": f"Receipt date found: {date_val}",
                    }
                )
            else:
                checks.append(
                    {
                        "name": "Campaign Period",
                        "passed": False,
                        "explanation": "No date found in receipt to verify campaign period.",
                    }
                )
                all_passed = False
            req_prods = (
                [p.strip() for p in rule["required_products"].split(",")]
                if rule["required_products"]
                else []
            )
            if not req_prods:
                checks.append(
                    {
                        "name": "Required Products",
                        "passed": True,
                        "explanation": "No specific products required.",
                    }
                )
            else:
                all_vals = " ".join(
                    (str(v).lower() for v in parsed_data.values())
                )
                missing = [p for p in req_prods if p.lower() not in all_vals]
                if missing:
                    checks.append(
                        {
                            "name": "Required Products",
                            "passed": False,
                            "explanation": f"Missing required items: {', '.join(missing)}",
                        }
                    )
                    all_passed = False
                else:
                    checks.append(
                        {
                            "name": "Required Products",
                            "passed": True,
                            "explanation": "All required products found in receipt.",
                        }
                    )
            min_amount = rule["min_purchase"]
            if min_amount <= 0:
                checks.append(
                    {
                        "name": "Minimum Purchase",
                        "passed": True,
                        "explanation": "No minimum purchase required.",
                    }
                )
            else:
                total_val = 0.0
                for k, v in parsed_data.items():
                    if "total" in k.lower() or "amount" in k.lower():
                        try:
                            match = re.search("\\d+\\.\\d+", v)
                            if match:
                                total_val = float(match.group())
                                break
                        except Exception:
                            logging.exception("Unexpected error")
                if total_val >= min_amount:
                    checks.append(
                        {
                            "name": "Minimum Purchase",
                            "passed": True,
                            "explanation": f"Total {total_val:.2f} meets minimum of {min_amount:.2f}.",
                        }
                    )
                else:
                    checks.append(
                        {
                            "name": "Minimum Purchase",
                            "passed": False,
                            "explanation": f"Total {total_val:.2f} is less than required {min_amount:.2f}.",
                        }
                    )
                    all_passed = False
            status = "PASS" if all_passed else "FAIL"
            if all_passed:
                passed_count += 1
            new_results.append(
                {
                    "rule_id": rule["id"],
                    "rule_name": rule["rule_name"],
                    "status": status,
                    "checks": checks,
                }
            )
        self.results = new_results
        self.summary_passed = passed_count
        self.summary_total = total_active
        self.is_validating = False

    @rx.event
    async def reset_workflow(self):
        upload_state = await self.get_state(UploadState)
        upload_state.clear_data()
        return rx.redirect("/business/upload")