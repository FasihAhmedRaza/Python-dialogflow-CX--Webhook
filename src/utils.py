from fastapi import HTTPException, status, Header

from src import config


async def verify_api_key(
    x_api_key: str | None = Header(None, alias="X-API-Key"),
) -> bool:
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="X-API-Key header is required",
        )
    print(f"Received API key: {x_api_key}")

    if config.X_API_KEY != x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
    print("API key is valid.")
    return True
