import reflex as rx
import json
import pathlib
import csv
import io
import uuid
from app.states.admin_state import AdminState
import logging


class UploadState(rx.State):
    is_uploading: bool = False
    is_parsing: bool = False
    uploaded_image: str = ""
    parsed_results: dict[str, str] = {}
    error_message: str = ""
    json_file_path: str = ""
    csv_file_path: str = ""

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        self.is_uploading = True
        self.error_message = ""
        try:
            for file in files:
                data = await file.read()
                upload_dir = rx.get_upload_dir()
                upload_dir.mkdir(parents=True, exist_ok=True)
                unique_name = f"{uuid.uuid4().hex[:8]}_{file.name}"
                path = upload_dir / unique_name
                with path.open("wb") as f:
                    f.write(data)
                self.uploaded_image = unique_name
        except Exception as e:
            logging.exception("Unexpected error")
            self.error_message = f"Upload failed: {str(e)}"
        finally:
            self.is_uploading = False

    @rx.event
    async def process_receipt(self):
        if not self.uploaded_image:
            self.error_message = "Please upload an image first."
            return
        self.is_parsing = True
        self.error_message = ""
        self.parsed_results = {}
        yield
        try:
            admin_state = await self.get_state(AdminState)
            if (
                not admin_state.is_key_configured
                or not admin_state.gemini_api_key
            ):
                self.error_message = (
                    "Gemini API key is not configured in Admin Settings."
                )
                self.is_parsing = False
                return
            attributes = admin_state.attributes
            fields_list = ", ".join(
                [f"{a['name']} ({a['field_type']})" for a in attributes]
            )
            import google.generativeai as genai

            genai.configure(api_key=admin_state.gemini_api_key)
            upload_dir = rx.get_upload_dir()
            img_path = upload_dir / self.uploaded_image
            try:
                import PIL.Image

                img = PIL.Image.open(img_path)
                model = genai.GenerativeModel("gemini-pro-vision")
                prompt = f"Extract the following fields from this receipt and return ONLY a valid JSON object: {fields_list}"
                response = model.generate_content([prompt, img])
                text = response.text
                if "" in text:
                    text = text.split("")[1].split("")[0]
                elif "" in text:
                    text = text.split("")[1].split("")[0]
                self.parsed_results = json.loads(text.strip())
            except Exception as model_err:
                logging.exception("Unexpected error")
                self.error_message = (
                    f"Gemini API error (Check your key): {str(model_err)}"
                )
                self.parsed_results = {
                    a["name"]: f"Sample {a['name']}" for a in attributes
                }
            self._prepare_downloads()
        except ImportError:
            self.error_message = "google-generativeai package is not installed."
            admin_state = await self.get_state(AdminState)
            self.parsed_results = {
                a["name"]: f"Sample {a['name']}" for a in admin_state.attributes
            }
            self._prepare_downloads()
        except Exception as e:
            logging.exception("Unexpected error")
            self.error_message = f"Parsing failed: {str(e)}"
        finally:
            self.is_parsing = False

    def _prepare_downloads(self):
        upload_dir = rx.get_upload_dir()
        json_name = f"result_{uuid.uuid4().hex[:8]}.json"
        json_path = upload_dir / json_name
        with json_path.open("w") as f:
            json.dump(self.parsed_results, f, indent=2)
        self.json_file_path = json_name
        csv_name = f"result_{uuid.uuid4().hex[:8]}.csv"
        csv_path = upload_dir / csv_name
        with csv_path.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(self.parsed_results.keys())
            writer.writerow(self.parsed_results.values())
        self.csv_file_path = csv_name

    @rx.event
    def clear_data(self):
        self.uploaded_image = ""
        self.parsed_results = {}
        self.error_message = ""
        self.json_file_path = ""
        self.csv_file_path = ""
        return rx.clear_selected_files("receipt_upload")