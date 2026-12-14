from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL


class GeminiClient:
    def __init__(self, api_key: str | None = None, model: str = GEMINI_MODEL):
        self.model = model
        self.client = genai.Client(api_key=api_key or GEMINI_API_KEY)
        self.chat = None

        print("🔥 USING GEMINI MODEL:", self.model)  # debug safety

    def start_chat(self):
        """Start a chat session with history (for conversation mode)."""
        self.chat = self.client.chats.create(model=self.model)

    def send(
        self,
        prompt: str,
        image_path: str | None = None,
        prefer_chat: bool = False
    ):
        """Send prompt (and optionally image) to Gemini."""
        try:
            # ---- IMAGE + TEXT ----
            if image_path:
                with open(image_path, "rb") as f:
                    img = types.Part.from_bytes(data=f.read(), mime_type="image/jpeg")
                response = self.client.models.generate_content(
                    model=self.model, contents=[prompt, img]
                )

            # ---- TEXT ONLY ----
            else:
                if prefer_chat and self.chat:
                    response = self.chat.send_message(message=prompt)
                else:
                    response = self.client.models.generate_content(
                        model=self.model, contents=prompt
                    )

            return response.text if hasattr(response, "text") else str(response)

        except Exception as e:
            return f"[Gemini Error] {e}"
