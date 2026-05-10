import reflex as rx
from typing import TypedDict, Literal
from datetime import datetime
import uuid

FieldType = Literal["text", "number", "date", "list"]


class ExtractionAttribute(TypedDict):
    id: str
    name: str
    description: str
    field_type: FieldType
    is_required: bool
    created_at: str


class ValidationRule(TypedDict):
    id: str
    rule_name: str
    start_date: str
    end_date: str
    required_products: str
    min_purchase: float
    is_active: bool
    created_at: str


class AdminState(rx.State):
    attributes: list[ExtractionAttribute] = [
        {
            "id": "1",
            "name": "Merchant Name",
            "description": "The name of the store",
            "field_type": "text",
            "is_required": True,
            "created_at": "2024-05-20",
        },
        {
            "id": "2",
            "name": "Total Amount",
            "description": "Final price paid",
            "field_type": "number",
            "is_required": True,
            "created_at": "2024-05-20",
        },
    ]
    rules: list[ValidationRule] = []
    gemini_api_key: str = ""
    is_key_configured: bool = False
    show_attr_modal: bool = False
    editing_attr_id: str = ""

    @rx.event
    def save_api_key(self, form_data: dict):
        key = form_data.get("api_key", "")
        if key:
            self.gemini_api_key = key
            self.is_key_configured = True
            yield rx.toast("API Key saved successfully")
        else:
            yield rx.toast("API Key cannot be empty")

    @rx.event
    def toggle_attr_modal(self):
        self.show_attr_modal = not self.show_attr_modal
        if not self.show_attr_modal:
            self.editing_attr_id = ""

    @rx.event
    def add_attribute(self, form_data: dict):
        new_attr: ExtractionAttribute = {
            "id": str(uuid.uuid4()),
            "name": form_data.get("name", "New Attribute"),
            "description": form_data.get("description", ""),
            "field_type": form_data.get("field_type", "text"),
            "is_required": form_data.get("is_required") == "on",
            "created_at": datetime.now().strftime("%Y-%m-%d"),
        }
        self.attributes.append(new_attr)
        self.show_attr_modal = False
        yield rx.toast(f"Attribute '{new_attr['name']}' added")

    @rx.event
    def delete_attribute(self, attr_id: str):
        self.attributes = [a for a in self.attributes if a["id"] != attr_id]
        yield rx.toast("Attribute deleted")

    @rx.event
    def add_rule(self, form_data: dict):
        new_rule: ValidationRule = {
            "id": str(uuid.uuid4()),
            "rule_name": form_data.get("rule_name", "Campaign Rule"),
            "start_date": form_data.get("start_date", ""),
            "end_date": form_data.get("end_date", ""),
            "required_products": form_data.get("required_products", ""),
            "min_purchase": float(form_data.get("min_purchase", 0.0)),
            "is_active": form_data.get("is_active") == "on",
            "created_at": datetime.now().strftime("%Y-%m-%d"),
        }
        self.rules.append(new_rule)
        yield rx.toast(f"Rule '{new_rule['rule_name']}' created")

    @rx.event
    def toggle_rule_status(self, rule_id: str):
        for rule in self.rules:
            if rule["id"] == rule_id:
                rule["is_active"] = not rule["is_active"]
        self.rules = list(self.rules)

    @rx.event
    def delete_rule(self, rule_id: str):
        self.rules = [r for r in self.rules if r["id"] != rule_id]