import reflex as rx
from typing import TypedDict, Optional
from datetime import datetime


class NavItem(TypedDict):
    label: str
    icon: str
    route: str
    section: str


class NavState(rx.State):
    active_page: str = "attributes"
    sidebar_items: list[NavItem] = [
        {
            "label": "Attributes",
            "icon": "list",
            "route": "/admin/attributes",
            "section": "Admin",
            "id": "attributes",
        },
        {
            "label": "Validation Rules",
            "icon": "shield-check",
            "route": "/admin/rules",
            "section": "Admin",
            "id": "validation_rules",
        },
        {
            "label": "API Settings",
            "icon": "settings",
            "route": "/admin/settings",
            "section": "Admin",
            "id": "api_settings",
        },
        {
            "label": "Upload & Parse",
            "icon": "upload-cloud",
            "route": "/business/upload",
            "section": "Business User",
            "id": "upload_&_parse",
        },
        {
            "label": "Validate",
            "icon": "check-circle",
            "route": "/business/validate",
            "section": "Business User",
            "id": "validate",
        },
    ]

    @rx.var
    def admin_items(self) -> list[NavItem]:
        return [
            item for item in self.sidebar_items if item["section"] == "Admin"
        ]

    @rx.var
    def operations_items(self) -> list[NavItem]:
        return [
            item
            for item in self.sidebar_items
            if item["section"] == "Business User"
        ]

    @rx.event
    def set_page(self, page_name: str, route: str):
        self.active_page = page_name
        return rx.redirect(route)