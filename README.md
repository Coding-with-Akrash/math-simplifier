# MathGenius AI

A mathematics teacher and solver for Pakistani Matric and FSc students. Phase 1 is a working vertical slice: a premium React app talking to a FastAPI server that solves with SymPy, explains step by step, and checks every answer a second way.

![GitHub last commit](https://img.shields.io/github/last-commit/Coding-with-Akrash/math-simplifier)
![GitHub repo size](https://img.shields.io/github/repo-size/Coding-with-Akrash/math-simplifier)
![GitHub issues](https://img.shields.io/github/issues/Coding-with-Akrash/math-simplifier)
![GitHub stars](https://img.shields.io/github/stars/Coding-with-Akrash/math-simplifier?style=social)
![GitHub forks](https://img.shields.io/github/forks/Coding-with-Akrash/math-simplifier?style=social)

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Node](https://img.shields.io/badge/Node-18%2B-green?logo=node.js&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.4-38B2AC?logo=tailwind-css&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-5-646CFF?logo=vite&logoColor=white)
![SymPy](https://img.shields.io/badge/SymPy-1.12-FF6F00?logo=sympy&logoColor=white)

![License](https://img.shields.io/github/license/Coding-with-Akrash/math-simplifier)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

---

## What works in Phase 1

- **AI Math Solver & AI Voice Teacher**: linear, quadratic and simultaneous equations, higher-degree equations (answers only), differentiation, integration (indefinite and definite), factorising, expanding, simplifying and arithmetic. Steps are written in KaTeX, spoken step by step in English, Urdu or Roman Urdu, and checked a second way (substitution, sum and product of roots, Cramer's rule, numerical derivative, differentiating the result).
- **Voice**: the browser's built-in speech (pause, resume, repeat, speed, voice choice) and dictation. No API key needed. Which voices exist depends on the device.
- **Image / OCR**: upload a photo of a printed or handwritten equation; the server reads it with tesseract-ocr and the extracted equation is solved and spoken step by step, just like a typed question.
- **Graph Studio**: NumPy-sampled curves, x-intercepts, hover readout.
- **Formula Library**: standard formulas for Matric/FSc, searchable.

---

## Not built yet (marked "Soon" in the app)

Learn, Matric and FSc lessons, practice questions, MCQ tests, past papers, student progress, the LLM tutor and textbook RAG. Nothing is shown as textbook content until a textbook has actually been indexed. Photo/handwriting upload is now built (see Image / OCR above).

---

## Quick Start

### Prerequisites
- Python 3.11+
- Node 18+
- Tesseract OCR engine (for image upload)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Coding-with-Akrash/math-simplifier.git
cd math-simplifier

# 2. Start the server (Terminal 1)
cd server
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt

# Install Tesseract OCR:
# Windows: winget install tesseract (or choco install tesseract)
# macOS:   brew install tesseract
# Linux:   apt install tesseract-ocr

uvicorn app.main:app --reload --port 8000

# 3. Start the client (Terminal 2)
cd ../client
npm install
npm run dev          # opens http://localhost:5173
```

### Test the API directly

```bash
curl localhost:8000/api/solve \
  -H "content-type: application/json" \
  -d '{"question":"x^2-5x+6=0","lang":"en"}'
```

---

## Project Structure

```
math-simplifier/
├── client/                 # React + Vite frontend
│   ├── src/
│   │   ├── components/     # Reusable components (Tex, etc.)
│   │   ├── pages/          # Solver, Graphs, Formulas
│   │   ├── lib/            # Speech utilities
│   │   └── api.js          # API client
│   ├── tailwind.config.js  # Professional color palette
│   └── vite.config.js
├── server/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py         # FastAPI app & routes
│   │   ├── solver.py       # SymPy solving logic
│   │   ├── plot.py         # NumPy graph generation
│   │   ├── ocr.py          # Tesseract OCR
│   │   └── i18n.py         # Translations
│   └── requirements.txt
└── README.md
```

---

## Deployment

### Single Container (Docker) — Recommended

Deploy both frontend and backend in one container:

```bash
# Build the image
docker build -t mathgenius .

# Run locally
docker run -p 8000:8000 mathgenius
# Open http://localhost:8000
```

**Deploy to any cloud** (Railway, Render, Fly.io, AWS, GCP, Azure, DigitalOcean):
1. Push this repo to GitHub
2. Connect to your platform
3. Set build to use `Dockerfile`
4. Set port to `8000`
5. Deploy — that's it!

The container includes:
- React frontend (built, served as static files)
- FastAPI backend (Python 3.11)
- Tesseract OCR (pre-installed)

---

### Separate Deployments (Alternative)

#### Frontend (Vercel/Netlify)

1. Connect your GitHub repo to Vercel
2. **Framework Preset**: Vite
3. **Root Directory**: `client`
4. **Build Command**: `npm run build`
5. **Output Directory**: `dist`
6. **Environment Variables**:
   - `VITE_API_URL` = your backend URL (e.g., `https://your-backend.vercel.app`)

#### Backend (Railway / Render / Fly.io / Vercel Python)

1. Deploy the `server/` folder
2. Set environment variables:
   - `CORS_ORIGINS` = your frontend URL (e.g., `https://your-frontend.vercel.app`)
3. Ensure Tesseract is available on the host (built-in on Railway/Render with apt)

---

## Features in Detail

| Feature | Description |
|---------|-------------|
| **Step-by-step solving** | Every step explained with LaTeX math notation |
| **Voice teacher** | Text-to-speech in English, Urdu, Roman Urdu |
| **Second verification** | Every answer checked via alternative method |
| **OCR from images** | Upload photos of handwritten/printed equations |
| **Graph plotting** | Interactive graphs with intercepts & hover values |
| **Formula library** | Curated Matric/FSc formulas, searchable |
| **Multi-board support** | Punjab, Federal, KPK, Sindh, Balochistan |
| **Responsive design** | Works on mobile, tablet, desktop |

---

## Safety Notes

- Questions are parsed by a restricted SymPy parser: only maths characters and a fixed list of functions are accepted
- Each solve has a 12-second timeout
- Add per-user rate limiting before a public launch
- OCR is best-effort: works best on clear, well-lit, high-contrast photos of printed equations. Handwriting and faint scans may misread symbols, so always check the extracted text before solving.

---

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

Distributed under the MIT License. See `LICENSE` for more information.

---

## Contact

**Akrash** - [akrashnoor2580@gmail.com]

---

## Acknowledgments

- [SymPy](https://www.sympy.org/) - Symbolic mathematics
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [React](https://react.dev/) - UI library
- [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS
- [KaTeX](https://katex.org/) - Fast math typesetting
- [Tesseract.js](https://tesseract.projectnaptha.com/) - OCR engine
- [Framer Motion](https://www.framer.com/motion/) - Animations
- [Lucide](https://lucide.dev/) - Icons
