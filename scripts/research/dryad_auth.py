#!/usr/bin/env python3
"""Build authenticated headers for Dryad's protected file-download API.

Credentials are read only from environment variables and are never printed:
  DRYAD_API_TOKEN, or DRYAD_CLIENT_ID + DRYAD_CLIENT_SECRET.
"""
import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

TOKEN_URL = "https://datadryad.org/oauth/token"


def dryad_headers():
    token = os.environ.get("DRYAD_API_TOKEN", "").strip()
    if not token:
        client_id = os.environ.get("DRYAD_CLIENT_ID", "").strip()
        client_secret = os.environ.get("DRYAD_CLIENT_SECRET", "").strip()
        if client_id and client_secret:
            body = urlencode({
                "client_id": client_id,
                "client_secret": client_secret,
                "grant_type": "client_credentials",
            }).encode("utf-8")
            request = Request(
                TOKEN_URL,
                data=body,
                headers={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"},
                method="POST",
            )
            with urlopen(request, timeout=45) as response:
                payload = json.loads(response.read().decode("utf-8"))
            token = str(payload.get("access_token", "")).strip()
            if not token:
                raise RuntimeError("Dryad OAuth returned no access_token; check the API account credentials.")
        else:
            raise RuntimeError(
                "Dryad now requires an API bearer token for file downloads. "
                "Sign in at https://datadryad.org/account with ORCID, create a Dryad API account, "
                "then set DRYAD_API_TOKEN or DRYAD_CLIENT_ID and DRYAD_CLIENT_SECRET. "
                "Do not paste credentials into GitHub or commit them to the repository."
            )
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": "DrPlant-GoldMask/1.0",
    }
