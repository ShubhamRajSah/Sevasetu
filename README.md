# SevaSetu — Government Scheme Awareness for Betterment of Livelihood

**25SC39 – Community Project (Review 2 / Final Release)**  
**East Point College of Engineering and Technology (EPCET), Bengaluru**  
Department of Computer Science and Engineering (AI & ML)

## Overview
SevaSetu is a voice-first, trilingual (English, Kannada, Hindi) web portal that bridges the last-mile awareness gap between Central/Karnataka welfare schemes and eligible citizens. It matches citizen profiles against **16 verified livelihood schemes**, flags **near-miss opportunities**, builds a **de-duplicated document readiness checklist** (saved in `localStorage`), supports **side-by-side scheme comparison**, and routes users directly to official government portals.

## Key Features (Review 2 Final)
- **16 Verified Central & Karnataka Schemes:** PM-KISAN, Gruha Lakshmi, Yuva Nidhi, PM SVANidhi, PM Vishwakarma, Ayushman Bharat (PMJAY), MGNREGA, Raitha Siri, Ganga Kalyana, PMMVY, PM Mudra (PMMY), Gruha Jyothi, Anna Bhagya, Shakti Scheme, PM Surya Ghar, and Sukanya Samriddhi Yojana.
- **Trilingual UI & Voice Support:** English (`en-IN`), Kannada (`kn-IN`), and Hindi (`hi-IN`) with Web Speech API voice search and text-to-speech readout.
- **One-Click Demo Profiles:** Instant presets (*Marginal Farmer*, *Woman Head*, *Unemployed Graduate*, *Street Vendor*).
- **Near-Miss Eligibility Engine:** Highlights schemes missed by just one parameter with clear explanations.
- **Document Readiness Progress Bar:** Persists checked documents via `localStorage` and prints cleanly as a PDF checklist.
- **Side-by-Side Comparison Modal:** Compare up to 3 schemes across level, category, benefits, income cap, documents, and official links.
- **Hybrid FastAPI + Vercel Architecture:** Routes `/api/*` requests to a serverless Python FastAPI backend (`api/index.py` → `backend/main.py`) with automatic local fallback if offline.

## Tech Stack
- **Frontend:** React 19, TypeScript, Vite 8, Tailwind CSS v4, Lucide Icons, Web Speech API
- **Backend:** Python 3.10+, FastAPI, Pydantic, Uvicorn
- **Deployment:** GitHub + Vercel (`vercel.json` + `requirements.txt` + `api/index.py`)

## API Endpoints
- `GET /api/schemes` — List all 16 schemes (optional `?category=` filter)
- `GET /api/schemes/{scheme_id}` — Fetch single scheme details
- `POST /api/check-eligibility` — Evaluate citizen profile (returns `eligible`, `near_miss`, `required_documents`)
- `POST /api/voice-query` — Trilingual keyword search across English, Kannada, and Hindi

## Run Locally
```bash
# Frontend
npm install
npm run dev

# Backend (optional standalone FastAPI server)
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

## Deploy to GitHub & Vercel
```bash
git add .
git commit -m "Review 2 final release: 16 schemes, compare modal, readiness tracker, Vercel API"
git push origin main
```
Vercel auto-detects `vercel.json` (Build Command: `npm run build`, Output Directory: `dist`) and serves both the React frontend and `/api/*` FastAPI endpoints.

## Project Team
- **Shubham Raj Sah** (`1EP25CI107`)
- **Pavan P** (`1EP25CI079`)
- **Rajan Kumar Singh** (`1EP25CI088`)
- **Nitish Kumar Saw** (`1EP25CI076`)
- **Sanjeev Kumar B** (`1EP25CI100`)

**Under the Guidance of:** Mrs. Stephi S, Assistant Professor, Dept. of CSE (AI&ML), EPCET
