import reflex as rx
from app.states.upload_state import UploadState
from app.states.base_state import NavState

UPLOAD_ID = "receipt_upload"


def step_indicator() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "1",
                    class_name="w-6 h-6 flex items-center justify-center rounded-full bg-indigo-600 text-white text-xs font-bold",
                ),
                rx.el.span(
                    "Upload & Parse",
                    class_name="font-bold text-indigo-600 text-sm",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.div(class_name="h-px w-16 bg-gray-200"),
            rx.el.div(
                rx.el.span(
                    "2",
                    class_name="w-6 h-6 flex items-center justify-center rounded-full bg-gray-100 text-gray-400 text-xs font-bold",
                ),
                rx.el.span(
                    "Review & Validate",
                    class_name="font-medium text-gray-400 text-sm",
                ),
                class_name="flex items-center gap-2 opacity-60",
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="mb-8 p-4 bg-white border border-gray-200 rounded-xl shadow-sm inline-flex",
    )


def upload_interface() -> rx.Component:
    return rx.el.div(
        rx.cond(
            UploadState.uploaded_image == "",
            rx.upload.root(
                rx.el.div(
                    rx.icon(
                        "cloud_upload",
                        class_name="h-12 w-12 text-indigo-300 mb-4",
                    ),
                    rx.el.p(
                        "Drag and drop receipt image here",
                        class_name="text-gray-700 font-semibold mb-1",
                    ),
                    rx.el.p(
                        "PNG, JPG, JPEG up to 10MB",
                        class_name="text-gray-400 text-xs",
                    ),
                    class_name="flex flex-col items-center justify-center p-12 border-2 border-dashed border-indigo-200 bg-indigo-50/50 rounded-2xl cursor-pointer hover:bg-indigo-50 transition-colors",
                ),
                id=UPLOAD_ID,
                accept={
                    "image/png": [".png"],
                    "image/jpeg": [".jpg", ".jpeg"],
                    "image/webp": [".webp"],
                },
                max_files=1,
                on_drop=UploadState.handle_upload(
                    rx.upload_files(upload_id=UPLOAD_ID)
                ),
            ),
            rx.el.div(
                rx.image(
                    src=rx.get_upload_url(UploadState.uploaded_image),
                    class_name="max-h-64 object-contain rounded-xl mb-4",
                ),
                rx.el.button(
                    "Clear",
                    on_click=UploadState.clear_data,
                    class_name="text-sm text-red-500 hover:text-red-700 font-medium",
                ),
                class_name="flex flex-col items-center bg-white p-6 border border-gray-200 rounded-2xl",
            ),
        ),
        rx.cond(
            UploadState.error_message != "",
            rx.el.div(
                rx.icon("circle_alert", class_name="h-5 w-5 text-red-500"),
                rx.el.span(
                    UploadState.error_message,
                    class_name="text-red-600 text-sm font-medium",
                ),
                class_name="flex items-center gap-2 mt-4 p-3 bg-red-50 border border-red-100 rounded-lg",
            ),
        ),
        rx.cond(
            UploadState.uploaded_image != "",
            rx.el.button(
                rx.cond(
                    UploadState.is_parsing,
                    rx.icon("loader", class_name="h-5 w-5 animate-spin mr-2"),
                    None,
                ),
                rx.cond(
                    UploadState.is_parsing,
                    "Processing Receipt...",
                    "Process Receipt",
                ),
                on_click=UploadState.process_receipt,
                disabled=UploadState.is_parsing,
                class_name="w-full mt-6 py-3 bg-indigo-600 text-white rounded-xl font-bold hover:bg-indigo-700 transition-all shadow-md flex items-center justify-center disabled:opacity-50",
            ),
        ),
        class_name="max-w-xl",
    )


def results_display() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Extraction Results",
            class_name="text-lg font-bold text-gray-900 mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.tbody(
                    rx.foreach(
                        UploadState.parsed_results.entries(),
                        lambda item: rx.el.tr(
                            rx.el.td(
                                item[0],
                                class_name="py-2 px-4 text-sm font-semibold text-gray-600 border-b",
                            ),
                            rx.el.td(
                                item[1].to_string(),
                                class_name="py-2 px-4 text-sm text-gray-900 border-b",
                            ),
                            class_name="hover:bg-gray-50",
                        ),
                    )
                ),
                class_name="w-full text-left table-auto",
            ),
            class_name="bg-white border border-gray-200 rounded-xl overflow-hidden mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Raw JSON",
                    class_name="text-xs font-bold text-gray-500 uppercase tracking-widest",
                ),
                class_name="bg-gray-100 px-4 py-2 border-b border-gray-200 rounded-t-xl",
            ),
            rx.el.pre(
                rx.el.code(
                    UploadState.parsed_results.to_string(),
                    class_name="text-sm text-gray-800",
                ),
                class_name="p-4 bg-gray-50 overflow-x-auto rounded-b-xl max-h-64",
            ),
            class_name="border border-gray-200 rounded-xl mb-6",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("download", class_name="h-4 w-4 mr-2"),
                "Download JSON",
                on_click=rx.download(
                    url=rx.get_upload_url(UploadState.json_file_path),
                    filename="receipt_data.json",
                ),
                class_name="flex items-center px-4 py-2 bg-white border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-50",
            ),
            rx.el.button(
                rx.icon("download", class_name="h-4 w-4 mr-2"),
                "Download CSV",
                on_click=rx.download(
                    url=rx.get_upload_url(UploadState.csv_file_path),
                    filename="receipt_data.csv",
                ),
                class_name="flex items-center px-4 py-2 bg-white border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-50",
            ),
            class_name="flex gap-3 mb-8",
        ),
        rx.el.button(
            "Proceed to Validation →",
            on_click=lambda: NavState.set_page(
                "validate", "/business/validate"
            ),
            class_name="w-full py-3 bg-green-600 text-white rounded-xl font-bold hover:bg-green-700 transition-all shadow-md",
        ),
        class_name="flex-1 bg-white p-8 rounded-2xl border border-gray-200 shadow-sm",
    )


def upload_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1(
                "Upload & Parse Receipt",
                class_name="text-2xl font-bold text-gray-900 mb-2",
            ),
            rx.el.p(
                "Submit a receipt image to automatically extract data fields.",
                class_name="text-gray-500 text-sm mb-6",
            ),
            step_indicator(),
        ),
        rx.el.div(
            upload_interface(),
            rx.cond(
                UploadState.parsed_results.keys().length() > 0,
                results_display(),
                rx.el.div(
                    rx.icon(
                        "file-json-2", class_name="h-12 w-12 text-gray-200 mb-4"
                    ),
                    rx.el.p(
                        "Results will appear here",
                        class_name="text-gray-400 font-medium",
                    ),
                    class_name="flex-1 flex flex-col items-center justify-center p-12 border-2 border-dashed border-gray-200 rounded-2xl bg-gray-50",
                ),
            ),
            class_name="flex flex-col lg:flex-row gap-8",
        ),
    )