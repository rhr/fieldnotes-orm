import os
from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv

load_dotenv()

_API_KEY = os.getenv("API_KEY")
_scheme = APIKeyHeader(name="X-API-Key")


def require_api_key(key: str = Security(_scheme)) -> None:
    if key != _API_KEY:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid API key")
