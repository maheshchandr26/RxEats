"""
main.py

FastAPI Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router


app = FastAPI(

    title="RxEats API",

    version="2.0"

)

# ----------------------------

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)

# ----------------------------

app.include_router(router)

# ----------------------------


@app.get("/")
def root():

    return {

        "message": "RxEats Backend Running"

    }