import logging
import os
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from typing import Literal

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .ocr import ocr_image
from .plot import plot
from .solver import MathError, solve_problem

log = logging.getLogger('mathgenius')
app = FastAPI(title='MathGenius API', version='0.1.0')
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in os.getenv('CORS_ORIGINS', '*').split(',')],
    allow_methods=['GET', 'POST'],
    allow_headers=['Content-Type'],
)
pool = ThreadPoolExecutor(max_workers=4)
ocr_pool = ThreadPoolExecutor(max_workers=2)


class SolveIn(BaseModel):
    question: str = Field(min_length=1, max_length=300)
    lang: Literal['en', 'ru', 'ur'] = 'en'


class GraphIn(BaseModel):
    expr: str = Field(min_length=1, max_length=200)
    xmin: float = -10
    xmax: float = 10


def run(fn, *args):
    """Runs the maths with a time limit so one hard question cannot block the server."""
    try:
        return pool.submit(fn, *args).result(timeout=12)
    except MathError as e:
        return JSONResponse({'ok': False, 'error': str(e)}, status_code=422)
    except TimeoutError:
        return JSONResponse({'ok': False, 'error': 'That took too long to solve. Try a simpler form of the question.'}, status_code=408)
    except Exception:
        log.exception('solver failed')
        return JSONResponse({'ok': False, 'error': 'I hit an unexpected problem with that question. Try rewording it.'}, status_code=500)


def run_ocr(fn, *args):
    """OCR can take longer than a solve, so it gets its own pool and a longer cap."""
    try:
        return ocr_pool.submit(fn, *args).result(timeout=45)
    except MathError as e:
        return JSONResponse({'ok': False, 'error': str(e)}, status_code=422)
    except TimeoutError:
        return JSONResponse({'ok': False, 'error': 'OCR is taking too long. Try a smaller, clearer photo.'}, status_code=408)
    except Exception:
        log.exception('ocr failed')
        return JSONResponse({'ok': False, 'error': 'I hit an unexpected problem reading that image.'}, status_code=500)


@app.get('/api/health')
def health():
    return {'ok': True}


@app.post('/api/solve')
def solve(body: SolveIn):
    return run(solve_problem, body.question, body.lang)


@app.post('/api/graph')
def graph(body: GraphIn):
    return run(plot, body.expr, body.xmin, body.xmax)


@app.post('/api/ocr')
def ocr(file: UploadFile = File(...)):
    """Extract the equation text from an uploaded photo of a handwritten or printed equation."""
    data = file.file.read()
    try:
        text = run_ocr(ocr_image, data)
    finally:
        file.file.close()
    if isinstance(text, JSONResponse):
        return text
    return {'ok': True, 'text': text}

# Serve React frontend
frontend_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'client', 'dist')
if os.path.isdir(frontend_dir):
    app.mount('/assets', StaticFiles(directory=os.path.join(frontend_dir, 'assets')), name='assets')

    @app.get('/{full_path:path}')
    async def serve_spa(full_path: str):
        # Serve index.html for all non-API routes (SPA fallback)
        if full_path.startswith('api/'):
            return JSONResponse({'ok': False, 'error': 'Not found'}, status_code=404)
        index_path = os.path.join(frontend_dir, 'index.html')
        if os.path.isfile(index_path):
            return FileResponse(index_path)
        return JSONResponse({'ok': False, 'error': 'Frontend not built'}, status_code=503)
