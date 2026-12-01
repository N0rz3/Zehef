from lib.Requests import Request
from lib.colors import *
import json

class DarkRadar:
    """Infostealer check using Dark Radar's free API (no key, masked summary). https://darkradar.com/docs/free-api"""

    def __init__(self, email: str) -> None:
        self.email = email
        self.api = "https://api.darkradar.com/api/data"

    async def loader(self):
        response = await Request(self.api, headers={'Accept-Language': 'en'}, params={'searchType': 'email', 'searchValue': self.email}).get()

        try:
            body = response.json()

            if not body.get('success'):
                print(f"[{RED}DarkRadar{WHITE}] {body.get('message', 'Request failed')}")
                return

            data = body.get('data') or {}

            if data.get('found'):
                print(f"[{RED}DarkRadar{WHITE}] Email's result :")
                print("> Last seen :", data.get('lastSeen') or '/')
                print("> Stealer family :", data.get('stealerFamily') or '/')
                print("> Saved logins on infected device :", data.get('services') or '/')
            else:
                print(f"[{RED}DarkRadar{WHITE}] Email Safe")

        except (KeyError, json.JSONDecodeError, ValueError):
            print(f"[{RED}DarkRadar{WHITE}] Decode error")
