from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import expeditions, localities, specimens

app = FastAPI(title="Fieldnotes REST API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(specimens.router, prefix="/specimens", tags=["specimens"])
app.include_router(localities.router, prefix="/localities", tags=["localities"])
app.include_router(expeditions.router, prefix="/expeditions", tags=["expeditions"])
