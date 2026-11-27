# Marksheet Reader

Automated system that reads marksheets from various Indian educational boards (CBSE, ICSE, State Boards) using OCR, intelligently maps varying subject names to a standardized schema, and stores structured data in a unified database. Built with EduPlus ERP integration in mind.

## Features

- **Multi-format upload**: JPEG, PNG, BMP, TIFF, WebP, PDF
- **OCR extraction**: EasyOCR (primary) + Tesseract (fallback) with image preprocessing
- **Board detection**: Auto-detects CBSE, ICSE, Maharashtra, and other state boards
- **Intelligent subject mapping**: Fuzzy matching with rapidfuzz + admin learning loop
- **Review workflow**: Low-confidence extractions flagged for manual review
- **ERP integration**: REST API endpoints + CSV export for EduPlus compatibility
- **Admin dashboard**: Stats, student management, subject mapping administration

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.12, FastAPI, SQLAlchemy, Alembic |
| Frontend | React 19, TypeScript, Vite, Ant Design |
| OCR | EasyOCR, pytesseract, OpenCV, Pillow |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Mapping | rapidfuzz (fuzzy string matching) |

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- (Optional) Tesseract OCR installed on system
- (Optional) Poppler for PDF support

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
# source venv/bin/activate    # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Seed initial data (boards, subjects, mapping rules)
python -m app.seed

# Start the server
uvicorn app.main:app --reload
# API docs: http://localhost:8000/docs
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
# App: http://localhost:5173
```

## Project Structure

```
Marksheet_reader/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── config.py            # App settings
│   │   ├── database.py          # SQLAlchemy setup
│   │   ├── seed.py              # Database seeder
│   │   ├── models/              # SQLAlchemy models (7 tables)
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   ├── routers/             # API endpoints
│   │   ├── services/            # Business logic (OCR, mapping, pipeline)
│   │   ├── board_parsers/       # Board-specific parsing strategies
│   │   └── seed_data/           # Initial data (subjects, boards, mappings)
│   ├── alembic/                 # Database migrations
│   ├── requirements.txt
│   └── .env
├── frontend/
│   └── src/
│       ├── pages/               # Dashboard, Upload, Marksheets, Students, etc.
│       ├── components/          # Layout, shared components
│       ├── api/                 # API client (axios)
│       └── types/               # TypeScript interfaces
└── uploads/                     # Uploaded marksheet files
```

## How It Works

```
Upload File 뿯↽ Image Preprocessing (grayscale, threshold, deskew)
  뿯↽ OCR (EasyOCR / Tesseract)
  뿯↽ Board Detection (keyword matching)
  뿯↽ Field Parsing (Strategy Pattern: CBSE/ICSE/Maharashtra/Generic)
  뿯↽ Subject Mapping (exact match 뿯↽ fuzzy match 뿯↽ flag for review)
  뿯↽ Store in Database 뿯↽ Display Results
```

### Learning Loop

When an admin manually corrects a subject mapping, a new mapping rule is auto-created. Future marksheets with the same OCR text will auto-resolve, eliminating repeated manual work.

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `POST /api/upload/single` | Upload single marksheet |
| `POST /api/upload/bulk` | Upload multiple marksheets |
| `GET /api/marksheets` | List marksheets (filterable) |
| `GET /api/students` | Search students |
| `GET /api/mappings` | View mapping rules |
| `POST /api/mappings/resolve/{id}` | Resolve unmatched subject |
| `GET /api/erp/export/csv` | Export data as CSV |
| `GET /api/dashboard/stats` | Dashboard statistics |
| `GET /docs` | Interactive API documentation |

## Database Schema

- **boards** — Educational board registry (CBSE, ICSE, Maharashtra, etc.)
- **standard_subjects** — Canonical subject list (40 subjects)
- **subject_mapping_rules** — Maps OCR text variations to standard subjects (46 rules)
- **students** — Extracted student information
- **marksheets** — Uploaded documents with processing status
- **marks** — Individual subject marks per marksheet
- **upload_batches** — Bulk upload tracking

## Supported Boards

- CBSE (Central Board of Secondary Education)
- ICSE / ISC (Council for Indian School Certificate Examinations)
- Maharashtra State Board (SSC/HSC)
- Generic fallback parser for other boards
