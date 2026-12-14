# Screen-Mate

Screen-Mate is a desktop AI assistant that analyzes the current screen using OCR, YOLO UI detection, and Gemini. It can answer questions about the screen and optionally provide voice input/output.

## Run locally

1. Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

2. Set the values in `.env`:

```env
GEMINI_API_KEY=your_gemini_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

3. Start the application:

```powershell
python overlay.py
```

## Main features

- Screen capture with preview
- OCR text extraction
- YOLO UI-element detection
- Gemini screen questions and summaries
- GPU acceleration with CPU fallback
- Optional microphone input and voice replies

## Important files

- `overlay.py` — desktop interface
- `screen_capture.py` — capture, OCR, YOLO, and context logging
- `gemini_client.py` — Gemini API integration
- `ocr_yolo.py` — standalone frame analysis
- `config.py` — shared `.env` configuration
- `ui_dataset/` — YOLO training dataset

Never share `.env` or commit the API key.
