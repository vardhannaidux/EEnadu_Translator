# Eenadu 4C Lipika Web Translator

[![Python Version](https://img.shields.io/badge/python-3.8%20%7C%203.11%20%7C%203.14-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/fastapi-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com)
[![License](https://img.shields.io/badge/license-MIT-red.svg)](LICENSE)

A high-fidelity, production-grade web application and REST API suite designed to convert modern **Telugu Unicode** text to and from legacy **Eenadu 4C Lipika** font encoding (CP1252/CP1251 based visual byte sequences).

Developed by: **Vardhan Naidu**

---

## Overview

Historically, major Telugu newsrooms like *Eenadu* used proprietary page-layout applications (e.g., Adobe PageMaker, InDesign) utilizing legacy font systems like **4C Lipika** to publish newspapers. Since 4C Lipika uses a visual character mapping system overlaying the standard CP1252/CP1251 Windows encoding, these files are unreadable as logical Telugu text and cannot be searched, indexed, or easily digitized.

This **Web Application** makes this translator publicly available to anyone with a web browser. It features:
1. **FastAPI Backend**: A performant API service handling text translations and batch file conversions.
2. **Premium Glassmorphic Frontend**: A fully responsive web interface with dark/light modes, drag-and-drop file uploads, copy tools, live character stats, and toast notifications.

---

## Features

### Web Interface & UX
- **Responsive Theme Modes**: Supports both a Catppuccin Mocha-inspired dark mode and a clean, high-contrast light mode.
- **Bi-directional Translation**: Toggles between Unicode-to-Legacy and Legacy-to-Unicode conversion modes.
- **Text Area Translators**: Paste, translate, copy output, clear fields, and view real-time statistics (characters, words, translation speeds).
- **Document Drag-and-Drop**: Upload `.txt` and `.docx` files, translate them dynamically preserving typography/formatting runs, and download the output immediately.
- **Micro-interactions**: Subtle loading animations, progress indicators, and custom success/error toast alerts.

### Backend & API
- **FastAPI Core**: Lightweight, asynchronous web framework generating automatic OpenAPI/Swagger interfaces at `/docs`.
- **Sliding-Window Rate Limiting**: Security middleware that guards endpoints against overloading, tracking clients by IP.
- **Word Document (.docx) Translation Services**: Parses paragraphs, tables, and runs, converting Telugu text layout layers while preserving fonts and styling.
- **Production Packaging**: Docker and docker-compose configurations, Render blueprint manifests, Heroku Procfiles, and GitHub CI actions.

---

## Project Structure

```text
translator/
├── translation_engine.py           # Unicode → 4C Lipika engine (syllable assembly, phrases, CLI)
├── translation_mappings.py         # Glyph tables: consonants, vowel signs, conjunct rules, phrases
├── linguistic_utils.py             # Telugu syllable segmenter and CP1252 byte encoder
├── keymap_rules.py                 # Generated syllable rules from the 4C Lipika keymap
├── keymap.py                       # 4C Lipika keyboard-driver simulator (tests + legacy decoding)
├── config.py                       # Desktop settings (userdata/config.json) and rotating logger
├── app.py                          # Tkinter desktop application
├── backend/
│   ├── main.py                     # FastAPI application entrypoint (REST endpoints)
│   ├── services.py                 # File & text translation services (.docx, .txt)
│   ├── schemas.py                  # Pydantic validation schemas
│   ├── config.py                   # Web settings (CORS, rate limits, upload limits)
│   └── tests/                      # API endpoint tests
├── tests/                          # Regression tests: newsroom words, keymap, decoding, paragraphs
├── frontend-src/                   # React + Vite source for the web UI (`npm run build` → frontend/)
├── frontend/                       # Built web UI served by the backend
├── reference/                      # 4C Eenadu font and 4C Lipika keymaps used to verify mappings
├── docs/                           # Architecture, API, deployment, user guide, troubleshooting
├── requirements.txt                # Python dependencies
├── Dockerfile / docker-compose.yml # Container build and local run
├── render.yaml / Procfile          # Render / Heroku deployment
├── runtime.txt                     # Python version for hosted deploys
└── .github/workflows/ci.yml        # CI: runs the test suite
```

---

## Installation & Local Development

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/translator.git
   cd translator
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the backend server**:
   ```bash
   uvicorn backend.main:app --reload
   ```
   Open `http://127.0.0.1:8000` in your web browser.

---

## Container Deployment (Docker)

To run the application locally inside Docker:

```bash
# Build & start container services
docker-compose up --build
```
Access the translator web page at `http://localhost:8000`.

---

## Web API Reference

The FastAPI service exposes an interactive Swagger documentation page at:
- **Interactive docs**: `http://localhost:8000/docs`

For details on JSON payloads and multipart upload formats, see [docs/web_api.md](docs/web_api.md).

---

## Deployment to the Cloud

For instructions on deploying the application to **Render** or **Railway**, see [docs/deployment.md](docs/deployment.md).

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
