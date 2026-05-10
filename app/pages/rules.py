import reflex as rx
from app.states.admin_state import AdminState, ValidationRule


def rule_row(rule: ValidationRule) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.p(
                    rule["rule_name"], class_name="font-medium text-gray-900"
                ),
                rx.el.p(
                    f"Min: ${rule['min_purchase']:.2f}",
                    class_name="text-xs text-gray-500",
                ),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.p(
                    f"From: {rule['start_date']}",
                    class_name="text-[10px] text-gray-400",
                ),
                rx.el.p(
                    f"To: {rule['end_date']}",
                    class_name="text-[10px] text-gray-400",
                ),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            rx.cond(
                rule["is_active"],
                rx.el.span(
                    "Active",
                    class_name="px-2 py-1 text-[10px] font-bold rounded-full bg-green-100 text-green-700 uppercase",
                ),
                rx.el.span(
                    "Paused",
                    class_name="px-2 py-1 text-[10px] font-bold rounded-full bg-gray-100 text-gray-500 uppercase",
                ),
            ),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("power", class_name="h-4 w-4"),
                    on_click=lambda: AdminState.toggle_rule_status(rule["id"]),
                    class_name="p-2 text-gray-400 hover:text-indigo-600",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: AdminState.delete_rule(rule["id"]),
                    class_name="p-2 text-gray-400 hover:text-red-500",
                ),
                class_name="flex gap-2",
            ),
            class_name="px-6 py-4 text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def rules_view() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Validation Rules",
            class_name="text-2xl font-bold text-gray-900 mb-2",
        ),
        rx.el.p(
            "Set conditions for campaign eligibility (dates, products, amounts).",
            class_name="text-gray-500 text-sm mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Create New Rule",
                    class_name="text-sm font-bold text-gray-700 uppercase tracking-wider mb-6",
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Rule Name",
                            class_name="block text-xs font-semibold text-gray-500 mb-1",
                        ),
                        rx.el.input(
                            name="rule_name",
                            placeholder="Summer Promo 2024",
                            class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Start Date",
                                class_name="block text-xs font-semibold text-gray-500 mb-1",
                            ),
                            rx.el.input(
                                type="date",
                                name="start_date",
                                class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                            ),
                            class_name="flex-1",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "End Date",
                                class_name="block text-xs font-semibold text-gray-500 mb-1",
                            ),
                            rx.el.input(
                                type="date",
                                name="end_date",
                                class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                            ),
                            class_name="flex-1",
                        ),
                        class_name="flex gap-4 mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Min Purchase Amount ($)",
                            class_name="block text-xs font-semibold text-gray-500 mb-1",
                        ),
                        rx.el.input(
                            type="number",
                            step="0.01",
                            name="min_purchase",
                            placeholder="0.00",
                            class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Required Products (Comma Separated)",
                            class_name="block text-xs font-semibold text-gray-500 mb-1",
                        ),
                        rx.el.input(
                            name="required_products",
                            placeholder="Coke, Pepsi, Sprite",
                            class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        rx.el.label(
                            rx.el.input(
                                type="checkbox",
                                name="is_active",
                                default_checked=True,
                                class_name="h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500",
                            ),
                            rx.el.span(
                                "Enable Rule Immediately",
                                class_name="ml-2 text-sm text-gray-700",
                            ),
                            class_name="flex items-center cursor-pointer",
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.button(
                        "Save Validation Rule",
                        type="submit",
                        class_name="w-full py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 font-bold shadow-md transition-all",
                    ),
                    on_submit=AdminState.add_rule,
                    reset_on_submit=True,
                ),
                class_name="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm h-fit",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Rule Details",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-400 uppercase tracking-widest",
                                ),
                                rx.el.th(
                                    "Period",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-400 uppercase tracking-widest",
                                ),
                                rx.el.th(
                                    "Status",
                                    class_name="px-6 py-3 text-left text-xs font-bold text-gray-400 uppercase tracking-widest",
                                ),
                                rx.el.th("", class_name="px-6 py-3"),
                            ),
                            class_name="bg-gray-50 border-b border-gray-200",
                        ),
                        rx.el.tbody(
                            rx.foreach(AdminState.rules, rule_row),
                            class_name="divide-y divide-gray-200",
                        ),
                        class_name="w-full table-auto",
                    ),
                    class_name="bg-white rounded-2xl border border-gray-200 shadow-sm overflow-hidden",
                ),
                rx.cond(
                    AdminState.rules.length() == 0,
                    rx.el.div(
                        rx.el.p(
                            "No validation rules configured.",
                            class_name="text-gray-400 text-sm italic py-8 text-center",
                        )
                    ),
                ),
                class_name="flex-1",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-[350px_1fr] gap-8",
        ),
    )