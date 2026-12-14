# Screen-Mate

### A context-aware AI assistant for your screen

Screen-Mate is a Windows desktop assistant that observes the current screen and answers questions about what is visible. It combines real-time screen capture, OCR, custom YOLO UI detection, and Gemini vision reasoning inside a lightweight floating overlay.

> Ask about your screen. Understand your workflow. Get help without leaving the application you are using.

## Why Screen-Mate?

Most assistants wait for a detailed prompt. Screen-Mate can first understand the visual context of your screen and then help you interpret it, summarize it, or decide what to do next.

## Key features

- **Multimodal screen understanding** — combines screenshot context, OCR text, detected UI elements, and Gemini reasoning.
- **Real-time screen assistant** — captures the screen and lets you ask questions about the current view.
- **Automatic prompt generation** — creates a useful prompt from detected text and UI elements.
- **Custom UI detection** — the trained `ui_best.pt` model detects interface elements such as buttons, fields, cards, menus, icons, and text views.
- **GPU acceleration with CPU fallback** — uses CUDA when available and falls back to CPU automatically.
- **Floating overlay interface** — interact with the assistant without leaving your current application.
- **Voice interaction** — optional microphone input and spoken AI responses.
- **Context logging** — records OCR, UI detections, timestamps, and active-window metadata for context analysis.

## How it works

```text
Screen capture
      ↓
OCR + custom YOLO detection
      ↓
Prompt generation + screenshot context
      ↓
Gemini vision model
      ↓
Answer in the floating overlay
```

## Requirements

- Windows 10 or later
- Python 3.11+
- Gemini API key
- Microphone support is optional
- NVIDIA GPU is optional; CUDA acceleration is used when available

## Installation

Clone the repository and enter the project directory:

```powershell
git clone https://github.com/Pranav0402/Screen-Mate-A-Context-Aware-Intelligent-Screen-Assistant.git
cd Screen-Mate-A-Context-Aware-Intelligent-Screen-Assistant
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Configuration

Create a local `.env` file in the project root. Never commit this file or share the key.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

## Run

```powershell
python overlay.py
```

### Basic workflow

1. Start the application.
2. Click **Start Capture**.
3. Ask a question such as `What is this?` or `What am I doing?`.
4. Enable **Auto prompt** when you want the application to generate prompts from the screen.
5. Enable **Mic** or **Voice reply** if you want voice interaction.

The interface displays whether the application is using GPU/CUDA or CPU fallback and whether Gemini is configured.

## Project structure

| File | Purpose |
| --- | --- |
| `overlay.py` | PyQt5 floating desktop interface |
| `screen_capture.py` | Screen capture, OCR, YOLO inference, previews, and context records |
| `gemini_client.py` | Gemini API client using the current `google.genai` SDK |
| `config.py` | Shared `.env` configuration |
| `ocr_yolo.py` | Standalone OCR and YOLO frame analysis |
| `task_predictor.py` | Activity classification from screen context |
| `ui_best.pt` | Custom trained YOLO model used by the application |
| `ui_dataset/` | YOLO training and validation dataset |
| `requirements.txt` | Python dependencies |

## Privacy and security

Screen frames may be sent to Gemini when you ask a question. Do not use the assistant on sensitive screens unless you are comfortable sharing that screen content with the configured Gemini service. Keep your API key in `.env`; the file is excluded through `.gitignore`.

## Limitations

- The current application is designed for Windows.
- OCR and UI detection quality depends on screen resolution, text clarity, and model confidence.
- Gemini responses are AI-generated and should be verified for important decisions.
- Continuous capture and API requests can use GPU, CPU, memory, and network resources.

## Future improvements

- Local-only privacy mode
- Better response formatting and conversation history
- Configurable capture frequency and retention limits
- More robust task prediction
- Packaged Windows executable
- Additional accessibility and multilingual features

## License

Add the project license here before publishing for broader reuse.
