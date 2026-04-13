import requests
from bs4 import BeautifulSoup
import model
import calculations


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7"
}


def scrape_steam(game_obj):
    # Lógica BeautifulSoup para Steam usando game_obj.steam_id
    pass

def scrape_gog(game_obj):
    # Lógica BeautifulSoup para GOG usando game_obj.gog_id
    pass


scrapers = {
    Store.STEAM: scrape_steam,
    Store.GOG: scrape_gog
}


