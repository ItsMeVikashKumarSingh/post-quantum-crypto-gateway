import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from src.api.crypto_router import router as crypto_router
from src.api.benchmark_router import router as benchmark_router
from src.benchmark.benchmarker import Benchmarker
from src.visualization.plotter import CryptoPlotter

# Initialize FastAPI App
app = FastAPI(
    title="Quantum-Safe Cryptography Toolkit",
    description="REST API and visual dashboard demonstrating Post-Quantum Cryptography vs Classical Cryptography",
    version="1.0.0"
)

# Ensure static directories exist
STATIC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "visualization", "static"))
TEMPLATES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "visualization", "templates"))
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(TEMPLATES_DIR, exist_ok=True)

# Mount Static Files and Setup Templates
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Include Routers
app.include_router(crypto_router)
app.include_router(benchmark_router)

@app.get("/", response_class=HTMLResponse)
def get_dashboard(request: Request):
    """
    Renders the premium interactive Web Dashboard.
    """
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"oqs_available": os.environ.get("OQS_AVAILABLE", "True") == "True"}
    )

@app.post("/api/benchmark/run-and-plot")
def run_and_plot(iterations: int = 50):
    """
    Runs a full benchmark suite, generates static Matplotlib plots, and returns raw results.
    """
    results = Benchmarker.run_all(iterations)
    
    # Generate Matplotlib plots
    CryptoPlotter.generate_all_plots(results, STATIC_DIR)
    
    return {
        "iterations": iterations,
        "results": results,
        "plots": [
            "/static/key_sizes.png",
            "/static/keygen_speed.png",
            "/static/operations_speed.png"
        ]
    }
