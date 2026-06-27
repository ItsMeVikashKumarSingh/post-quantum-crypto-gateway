from fastapi import APIRouter
from src.benchmark.models import BenchmarkRequest, BenchmarkResponse, AlgorithmBenchmarkResult
from src.benchmark.benchmarker import Benchmarker

router = APIRouter(prefix="/api/benchmark", tags=["Benchmarking Engine"])

@router.post("/run", response_model=BenchmarkResponse)
def run_benchmark(request: BenchmarkRequest):
    results = Benchmarker.run_all(request.iterations)
    typed_results = [AlgorithmBenchmarkResult(**r) for r in results]
    return BenchmarkResponse(iterations=request.iterations, results=typed_results)
