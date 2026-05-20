from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
from circuit_breaker import CircuitBreaker
import httpx

app = FastAPI()

# REQUIRED HEADER MIDDLEWARE
class StudentIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Student-ID"] = "BSCS23011"
        return response

app.add_middleware(StudentIDMiddleware)

breaker = CircuitBreaker(
    failure_threshold=3,
    recovery_timeout=30
)

# Simulated LLM Call
def call_llm(prompt: str):

    # intentionally invalid URL to simulate failure
    response = httpx.get(
        "http://fake-llm-api.com/generate",
        timeout=5.0
    )

    return response.text

@app.get("/ask-ai")
def ask_ai(prompt: str):

    try:
        result = breaker.call(call_llm, prompt)

        return {
            "response": result,
            "fallback": False
        }

    except Exception:

        return {
            "response": "AI temporarily unavailable. Please try later.",
            "fallback": True,
            "circuit_state": breaker.state
        }
    
    # result = call_llm(prompt)

    # return {
    #     "response": result
    # }