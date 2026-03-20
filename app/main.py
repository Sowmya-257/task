from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.middleware.logging_middleware import LoggingMiddleware

app = FastAPI(
    title="SecureOps API",
    description="Scalable backend with JWT auth, role-based access, audit logs",
    version="1.0.0"
)

#  CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#  Logging middleware
app.add_middleware(LoggingMiddleware)

#  Routes
app.include_router(api_router, prefix="/api/v1")

#  Health check (important for deployment)
@app.get("/")
def health():
    return {"status": "Backend running successfully!"}