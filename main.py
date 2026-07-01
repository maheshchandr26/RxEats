from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router

app = FastAPI(
    title="RxEats Knowledge Graph API",
    version="2.0",
    description="Knowledge Graph Powered Personalized Food-Drug Interaction System"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all API routes
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "RxEats Knowledge Graph API Running 🚀"
    }