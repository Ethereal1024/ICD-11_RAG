from typing import Self
from urllib.parse import urlsplit

import httpx


class ICDClient:
    def __init__(
        self,
        base_url: str = "http://127.0.0.1:8382",
        timeout: float = 30.0,
    ):
        self._client = httpx.Client(
            base_url=base_url,
            headers={
                "Accept": "application/json",
                "Accept-Language": "en",
                "API-Version": "v2",
            },
            timeout=timeout,
            trust_env=False,
        )
        
    def get(self, url: str) -> dict:
        path = urlsplit(url).path
        
        response = self._client.get(path)
        response.raise_for_status()
        
        return response.json()
    
    def close(self) -> None:
        self._client.close()
