import reflex as rx
from app.states.admin_state import AdminState


def settings_view() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "API Configuration",
            class_name="text-2xl font-bold text-gray-900 mb-2",
        ),
        rx.el.p(
            "Connect your AI models to enable receipt processing.",
            class_name="text-gray-500 text-sm mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h3(
                            "Google Gemini Pro Vision",
                            class_name="text-lg font-bold text-gray-900",
                        ),
                        rx.cond(
                            AdminState.is_key_configured,
                            rx.el.span(
                                "Connected",
                                class_name="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-green-50 text-green-600 text-xs font-bold",
                            ),
                            rx.el.span(
                                "Not Configured",
                                class_name="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-orange-50 text-orange-600 text-xs font-bold",
                            ),
                        ),
                        class_name="flex items-center justify-between mb-2",
                    ),
                    rx.el.p(
                        "Used for visual extraction of line items and merchant data.",
                        class_name="text-sm text-gray-500 mb-8",
                    ),
                    rx.el.form(
                        rx.el.div(
                            rx.el.label(
                                "API Key",
                                class_name="block text-xs font-bold text-gray-400 uppercase tracking-widest mb-2",
                            ),
                            rx.el.input(
                                type="password",
                                name="api_key",
                                placeholder="sk-gemini-...",
                                class_name="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-indigo-500 transition-all font-mono text-sm",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.button(
                            "Update Connection",
                            type="submit",
                            class_name="px-6 py-2.5 bg-indigo-600 text-white rounded-xl font-bold hover:bg-indigo-700 transition-all shadow-sm",
                        ),
                        on_submit=AdminState.save_api_key,
                        reset_on_submit=True,
                    ),
                    class_name="bg-white p-8 rounded-2xl border border-gray-200 shadow-sm max-w-2xl",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "shield-check", class_name="h-5 w-5 text-indigo-600"
                        ),
                        rx.el.p(
                            "Your API keys are stored securely in state and never exposed in the browser console or network requests.",
                            class_name="text-sm text-indigo-900",
                        ),
                        class_name="flex gap-3",
                    ),
                    class_name="mt-8 p-4 bg-indigo-50 border border-indigo-100 rounded-xl max-w-2xl",
                ),
            )
        ),
    )