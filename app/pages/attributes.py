import reflex as rx
from app.states.admin_state import AdminState, ExtractionAttribute


def attribute_card(attr: ExtractionAttribute) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    attr["name"], class_name="font-semibold text-gray-900"
                ),
                rx.el.span(
                    attr["field_type"].upper(),
                    class_name="text-[10px] px-2 py-0.5 rounded-full bg-gray-100 text-gray-600 font-bold",
                ),
                class_name="flex items-center gap-2 mb-1",
            ),
            rx.el.p(
                attr["description"],
                class_name="text-sm text-gray-500 line-clamp-2",
            ),
            class_name="flex-1",
        ),
        rx.el.div(
            rx.cond(
                attr["is_required"],
                rx.el.span(
                    "Required",
                    class_name="text-xs text-orange-600 bg-orange-50 px-2 py-1 rounded border border-orange-100",
                ),
                rx.el.span(
                    "Optional",
                    class_name="text-xs text-gray-400 px-2 py-1 rounded",
                ),
            ),
            rx.el.button(
                rx.icon(
                    "trash-2",
                    class_name="h-4 w-4 text-gray-400 hover:text-red-500",
                ),
                on_click=lambda: AdminState.delete_attribute(attr["id"]),
                class_name="p-2 transition-colors",
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="flex items-center justify-between p-4 bg-white border border-gray-200 rounded-xl shadow-sm hover:border-indigo-200 transition-all",
    )


def attributes_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Extraction Attributes",
                    class_name="text-2xl font-bold text-gray-900",
                ),
                rx.el.p(
                    "Define the data points the AI should identify on receipts.",
                    class_name="text-gray-500 text-sm mt-1",
                ),
                class_name="mb-6",
            ),
            rx.el.button(
                rx.icon("plus", class_name="h-4 w-4"),
                "Add Attribute",
                on_click=AdminState.toggle_attr_modal,
                class_name="flex items-center gap-2 px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 font-medium transition-all",
            ),
            class_name="flex items-end justify-between mb-8",
        ),
        rx.cond(
            AdminState.attributes.length() > 0,
            rx.el.div(
                rx.foreach(AdminState.attributes, attribute_card),
                class_name="grid grid-cols-1 gap-4",
            ),
            rx.el.div(
                rx.icon("list-x", class_name="h-12 w-12 text-gray-300 mb-4"),
                rx.el.p(
                    "No attributes defined yet.",
                    class_name="text-gray-400 font-medium",
                ),
                rx.el.p(
                    "Start by adding fields like 'Total', 'Date', or 'Items'.",
                    class_name="text-gray-400 text-sm",
                ),
                class_name="flex flex-col items-center justify-center py-24 border-2 border-dashed border-gray-200 rounded-2xl bg-white",
            ),
        ),
        rx.cond(
            AdminState.show_attr_modal,
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "New Attribute",
                            class_name="text-lg font-bold text-gray-900 mb-6",
                        ),
                        rx.el.form(
                            rx.el.div(
                                rx.el.label(
                                    "Field Name",
                                    class_name="block text-sm font-semibold text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="name",
                                    placeholder="e.g. Total Amount",
                                    class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Description",
                                    class_name="block text-sm font-semibold text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="description",
                                    placeholder="Help the AI understand context",
                                    class_name="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 bg-white",
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Type",
                                    class_name="block text-sm font-semibold text-gray-700 mb-1",
                                ),
                                rx.el.div(
                                    rx.el.select(
                                        rx.el.option("Text", value="text"),
                                        rx.el.option("Number", value="number"),
                                        rx.el.option("Date", value="date"),
                                        rx.el.option("List", value="list"),
                                        name="field_type",
                                        class_name="w-full px-3 py-2 border rounded-lg appearance-none bg-white focus:ring-2 focus:ring-indigo-500 cursor-pointer",
                                    ),
                                    rx.icon(
                                        "chevron-down",
                                        class_name="absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400 pointer-events-none",
                                    ),
                                    class_name="relative",
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    rx.el.input(
                                        type="checkbox",
                                        name="is_required",
                                        class_name="h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500",
                                    ),
                                    rx.el.span(
                                        "Required Field",
                                        class_name="ml-2 text-sm text-gray-700",
                                    ),
                                    class_name="flex items-center cursor-pointer",
                                ),
                                class_name="mb-8",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    type="button",
                                    on_click=AdminState.toggle_attr_modal,
                                    class_name="px-4 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50",
                                ),
                                rx.el.button(
                                    "Create Attribute",
                                    type="submit",
                                    class_name="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 font-medium",
                                ),
                                class_name="flex justify-end gap-3",
                            ),
                            on_submit=AdminState.add_attribute,
                            reset_on_submit=True,
                        ),
                        class_name="bg-white p-8 rounded-2xl shadow-2xl border border-gray-100 w-full max-w-md",
                    ),
                    class_name="fixed inset-0 z-50 flex items-center justify-center bg-gray-900/40 backdrop-blur-sm",
                )
            ),
        ),
    )