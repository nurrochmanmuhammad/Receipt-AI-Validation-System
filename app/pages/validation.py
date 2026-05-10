import reflex as rx
from app.states.validation_state import ValidationState, RuleResult, CheckResult
from app.states.upload_state import UploadState


def check_item(check: CheckResult) -> rx.Component:
    return rx.el.div(
        rx.cond(
            check["passed"],
            rx.icon("circle_check", class_name="h-4 w-4 text-green-500 mt-0.5"),
            rx.icon(
                "message_circle_x", class_name="h-4 w-4 text-red-500 mt-0.5"
            ),
        ),
        rx.el.div(
            rx.el.p(
                check["name"], class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(check["explanation"], class_name="text-xs text-gray-500"),
            class_name="flex flex-col",
        ),
        class_name="flex gap-3 mb-3",
    )


def rule_card(result: RuleResult) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h4(result["rule_name"], class_name="font-bold text-gray-900"),
            rx.match(
                result["status"],
                (
                    "PASS",
                    rx.el.span(
                        "PASS",
                        class_name="px-2 py-1 text-[10px] font-bold rounded-full bg-green-100 text-green-700 uppercase",
                    ),
                ),
                (
                    "FAIL",
                    rx.el.span(
                        "FAIL",
                        class_name="px-2 py-1 text-[10px] font-bold rounded-full bg-red-100 text-red-700 uppercase",
                    ),
                ),
                rx.el.span(
                    "SKIPPED",
                    class_name="px-2 py-1 text-[10px] font-bold rounded-full bg-gray-100 text-gray-500 uppercase",
                ),
            ),
            class_name="flex items-center justify-between mb-4 border-b border-gray-100 pb-3",
        ),
        rx.cond(
            result["checks"].length() > 0,
            rx.el.div(rx.foreach(result["checks"], check_item)),
            rx.el.p(
                "Rule is paused or no checks applied.",
                class_name="text-xs text-gray-400 italic",
            ),
        ),
        class_name=rx.match(
            result["status"],
            (
                "PASS",
                "p-5 rounded-xl border border-green-200 bg-green-50 shadow-sm",
            ),
            (
                "FAIL",
                "p-5 rounded-xl border border-red-200 bg-red-50 shadow-sm",
            ),
            "p-5 rounded-xl border border-gray-200 bg-white shadow-sm",
        ),
    )


def validation_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1(
                "Review & Validate",
                class_name="text-2xl font-bold text-gray-900 mb-2",
            ),
            rx.el.p(
                "Review how the extracted receipt data performs against your validation rules.",
                class_name="text-gray-500 text-sm mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        rx.icon("check", class_name="w-4 h-4"),
                        class_name="w-6 h-6 flex items-center justify-center rounded-full bg-green-500 text-white font-bold",
                    ),
                    rx.el.span(
                        "Upload & Parse",
                        class_name="font-medium text-gray-500 text-sm",
                    ),
                    class_name="flex items-center gap-2",
                ),
                rx.el.div(class_name="h-px w-16 bg-gray-200"),
                rx.el.div(
                    rx.el.span(
                        "2",
                        class_name="w-6 h-6 flex items-center justify-center rounded-full bg-indigo-600 text-white text-xs font-bold",
                    ),
                    rx.el.span(
                        "Review & Validate",
                        class_name="font-bold text-indigo-600 text-sm",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="mb-8 p-4 bg-white border border-gray-200 rounded-xl shadow-sm inline-flex",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Validation Summary",
                        class_name="text-lg font-bold text-gray-900",
                    ),
                    rx.el.div(
                        rx.el.span(
                            f"{ValidationState.summary_passed} of {ValidationState.summary_total}",
                            class_name="text-2xl font-black text-gray-900",
                        ),
                        rx.el.span(
                            "Rules Passed",
                            class_name="text-xs font-bold text-gray-500 uppercase tracking-widest",
                        ),
                        class_name="flex flex-col items-end",
                    ),
                    class_name="flex items-center justify-between mb-6",
                ),
                rx.el.div(
                    rx.el.p(
                        f"Receipt Image: {UploadState.uploaded_image}",
                        class_name="text-sm text-gray-600",
                    ),
                    rx.el.p(
                        f"Extracted Fields: {UploadState.parsed_results.keys().length()}",
                        class_name="text-sm text-gray-600",
                    ),
                    class_name="p-4 bg-gray-50 rounded-lg border border-gray-200 mb-6 space-y-1",
                ),
                rx.el.button(
                    "Start New Receipt",
                    on_click=ValidationState.reset_workflow,
                    class_name="w-full py-3 bg-indigo-600 text-white rounded-xl font-bold hover:bg-indigo-700 transition-all shadow-md",
                ),
                class_name="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm h-fit",
            ),
            rx.el.div(
                rx.cond(
                    ValidationState.is_validating,
                    rx.el.div(
                        rx.icon(
                            "loader",
                            class_name="h-8 w-8 animate-spin text-indigo-500 mb-4",
                        ),
                        rx.el.p(
                            "Running validation checks...",
                            class_name="text-gray-500 font-medium",
                        ),
                        class_name="flex flex-col items-center justify-center py-24",
                    ),
                    rx.cond(
                        ValidationState.results.length() > 0,
                        rx.el.div(
                            rx.foreach(ValidationState.results, rule_card),
                            class_name="space-y-4",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No rules evaluated. Make sure rules are created and active.",
                                class_name="text-gray-500 text-sm py-12 text-center border-2 border-dashed border-gray-200 rounded-xl",
                            )
                        ),
                    ),
                ),
                class_name="flex-1",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-[350px_1fr] gap-8",
        ),
    )