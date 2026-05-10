import reflex as rx
from app.components.layout import layout
from app.pages.attributes import attributes_view
from app.pages.rules import rules_view
from app.pages.settings import settings_view
from app.states.base_state import NavState
from app.pages.upload import upload_view
from app.pages.validation import validation_view


def index() -> rx.Component:
    content = rx.match(
        NavState.active_page,
        ("attributes", attributes_view()),
        ("validation_rules", rules_view()),
        ("api_settings", settings_view()),
        ("upload_&_parse", upload_view()),
        ("validate", validation_view()),
        rx.el.div("404 Page Not Found"),
    )
    return layout(content)


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
from app.states.validation_state import ValidationState

app.add_page(
    index, route="/business/validate", on_load=ValidationState.run_validation
)