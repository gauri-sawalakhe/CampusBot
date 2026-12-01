# CampusBot

CampusBot is a Streamlit college FAQ interface. This workspace has no official FAQ data or pre-existing RAG pipeline, so it only returns answers present in a verified FAQ CSV. It does not invent college facts or translate answer text.

## Requirements and setup

Python 3.10 or later is recommended.

```powershell
Set-Location C:\Users\sawal\OneDrive\Documents\CampusBot-UI
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

Run the app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Connect verified FAQ data

Create `data\faqs.csv` or open **FAQ Admin** in the app and upload a UTF-8 CSV. Both ways require `question` and `answer` headers. Optional headers are `category` and `source` (or `source_info`). The admin upload is kept in Streamlit session state and is not written to disk.

The CSV header format is:

```csv
question,answer,category,source
```

Use only current official college information. No sample FAQ answers are included. Local CSV files in `data` are read at app startup. Retrieval is a lightweight token relevance search and shows its source, matched terms, and a query-coverage score. This score is not a probability that the answer is correct. There is no generative model dependency.

Hindi and Marathi questions can map recognized topic terms to English FAQ terms. The selected language changes the interface; answers and citations remain exactly as provided by their FAQ source. Uncertain queries receive a safe no-answer response. The category cards and suggested questions are populated from available FAQ rows.

## Features

- Session-local chat history and chained follow-up context; regenerate reuses the correct turn context.
- English, Hindi, and Marathi interface text.
- Dynamic category navigation and suggested questions based only on loaded FAQ entries.
- CSV validation and per-session FAQ uploads.
- Source citations, matched terms, query-coverage score, copy, feedback, and regenerate controls.
- Light/dark themes, responsive layout, conversation reset, and session-only analytics.
- No paid APIs, API keys, or model downloads.

## Optional deployment link

Set `APP_URL` in Streamlit secrets to display the configured URL in FAQ Admin:

```toml
APP_URL = "https://your-deployed-campusbot-url"
```

Without a configured URL the app does not show a QR code or a fake deployment link.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Project structure

```text
CampusBot-UI/
├── app.py
├── campusbot/
│   ├── analytics.py
│   ├── faq.py
│   ├── feedback.py
│   ├── intent_detection.py
│   ├── memory.py
│   ├── multilingual.py
│   └── ui_components.py
├── data/                 # Add verified FAQ CSVs here
├── 03-Research/          # Design brief, feature research, inspiration checklist
├── tests/
├── requirements.txt
└── requirements-dev.txt
```
