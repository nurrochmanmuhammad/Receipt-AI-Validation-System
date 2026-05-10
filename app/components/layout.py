import reflex as rx
from app.components.sidebar import sidebar


def layout(content: rx.Component) -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            rx.el.div(content, class_name="max-w-6xl mx-auto"),
            class_name="ml-64 p-8 min-h-screen bg-gray-50",
        ),
        class_name="min-h-screen font-['Inter']",
    )