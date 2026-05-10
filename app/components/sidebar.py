import reflex as rx
from app.states.base_state import NavState, NavItem


def sidebar_nav_item(item: NavItem) -> rx.Component:
    is_active = NavState.active_page == item["label"].lower().replace(" ", "_")
    return rx.el.button(
        rx.icon(item["icon"], class_name="h-4 w-4"),
        rx.el.span(item["label"], class_name="font-medium"),
        on_click=lambda: NavState.set_page(
            item["label"].lower().replace(" ", "_"), item["route"]
        ),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-3 px-3 py-2 rounded-lg bg-indigo-50 text-indigo-600 w-full transition-colors",
            "flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 hover:bg-gray-100 hover:text-gray-900 w-full transition-colors",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("scan-line", class_name="h-6 w-6 text-indigo-600"),
                    class_name="bg-indigo-100 p-2 rounded-lg",
                ),
                rx.el.span(
                    "ExtractAI",
                    class_name="text-xl font-bold tracking-tight text-gray-900",
                ),
                class_name="flex items-center gap-3 px-4 py-8 mb-4 border-b border-gray-100",
            ),
            rx.el.nav(
                rx.el.div(
                    rx.el.p(
                        "ADMINISTRATION",
                        class_name="px-4 text-[10px] font-bold text-gray-400 tracking-widest mb-2 uppercase",
                    ),
                    rx.el.div(
                        rx.foreach(NavState.admin_items, sidebar_nav_item),
                        class_name="space-y-1 px-2",
                    ),
                    class_name="mb-8",
                ),
                rx.el.div(
                    rx.el.p(
                        "OPERATIONS",
                        class_name="px-4 text-[10px] font-bold text-gray-400 tracking-widest mb-2 uppercase",
                    ),
                    rx.el.div(
                        rx.foreach(NavState.operations_items, sidebar_nav_item),
                        class_name="space-y-1 px-2",
                    ),
                ),
                class_name="flex-1",
            ),
            rx.el.div(
                rx.el.div(
                    rx.image(
                        src="https://api.dicebear.com/9.x/notionists/svg?seed=admin",
                        class_name="h-8 w-8 rounded-full bg-gray-100",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "System Admin",
                            class_name="text-xs font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            "admin@extract.ai",
                            class_name="text-[10px] text-gray-500",
                        ),
                        class_name="flex flex-col",
                    ),
                    class_name="flex items-center gap-3 p-4 bg-gray-50 rounded-xl border border-gray-100 mx-2",
                ),
                class_name="p-4 mt-auto",
            ),
            class_name="flex flex-col h-full bg-white border-r border-gray-200 w-64 fixed left-0 top-0 bottom-0",
        )
    )