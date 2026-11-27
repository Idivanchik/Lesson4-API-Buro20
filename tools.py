# from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os
from pathlib import Path
import requests
from sanitize_filename import sanitize
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import urllib.request


def get_song_info(song_info_raw=False, song_id=False, access_token=False):
    if song_id:
        url = f"https://api.genius.com/songs/{song_id}"
        payload = {
            "Authorization": f"Bearer {access_token}"
        }
        response = requests.get(url, headers=payload)
        response.raise_for_status()
        song_info_raw = response.json()["response"]["song"]
    song_info = {
        "title": song_info_raw["title"],
        "artists": song_info_raw["artist_names"],
        "text_url": song_info_raw["url"],
        "image_url": song_info_raw["header_image_url"],
        "release_date": song_info_raw["release_date_for_display"],
        "id": song_info_raw["id"]
    }
    return song_info


def download_song_image(access_token, song_info=False, song_id=False):
    if song_id and not song_info:
        song_info = get_song_info(song_id=song_id, access_token=access_token)
    path = f"C:/Users/ipolt/OneDrive/Desktop/dvmn.org/API/Buro20/Lesson4-API-Buro20/songs/{sanitize(song_info["artists"])}/images"
    Path(path).mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(song_info["image_url"], f"{path}/{song_info["title"]}{"".join(Path(song_info["image_url"]).suffixes)}")


def download_song_text(song_info=False, song_id=False):
    # response = requests.get(song["url"]) <--- Заготовка под метод из урока (не работает?)
    # response.raise_for_status()
    # text = BeautifulSoup(response.text, lxml).find("div", "Lyrics__Container-sc-12f9e8d3-1 jhVhlB")
    # print(text)
    if song_id and not song_info:
        song_info = get_song_info(song_id=song_id, access_token=access_token)
    custom_options = Options()
    custom_options.add_argument("--start-maximized")
    path_driver = Service(r"chromedriver.exe")
    driver = webdriver.Chrome(service=path_driver, options=custom_options)
    driver.get(song_info["text_url"])
    try:
        text = driver.find_element(By.CLASS_NAME, "Lyrics__Container-sc-12f9e8d3-1.jhVhlB").text.split("Lyrics")[1]
    except:
        text = "This is instrumental song. (No text)"
    path = f"C:/Users/ipolt/OneDrive/Desktop/dvmn.org/API/Buro20/Lesson4-API-Buro20/songs/{sanitize(song_info["artists"])}/lyrics"
    Path(path).mkdir(parents=True, exist_ok=True)
    with open(f"{path}/{sanitize(song_info["title"])}.txt", "w", encoding="utf-8") as file:
        file.write(text)


def get_artist_info(artist_id, access_token):
    url = f"https://api.genius.com/artists/{artist_id}"
    payload = {
        "Authorization": f"Bearer {access_token}"
    }
    response = requests.get(url, headers=payload)
    response.raise_for_status()
    artist_info_raw = response.json()["response"]["artist"]
    artist_info = {
        "name": artist_info_raw["name"],
        "followers": artist_info_raw["followers_count"],
        "url": artist_info_raw["url"],
        "image_url": artist_info_raw["header_image_url"],
        "id": artist_info_raw["id"]
    }
    return artist_info


def get_songs_by_artist(artist_id, access_token):
    url = f"https://api.genius.com/artists/{artist_id}/songs"
    payload = {
        "Authorization": f"Bearer {access_token}"
    }
    response = requests.get(url, headers=payload)
    response.raise_for_status()
    songs = response.json()["response"]["songs"]
    songs_info = [get_song_info(song_info_raw) for song_info_raw in songs]
    return songs_info


def search_by_name(name, access_token):
    url = f"https://api.genius.com/search"
    params = {
        "q": name,
        "per_page": 20,
        "page": 1
    }
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    hits = []
    while True:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        current_hits = response.json()["response"]["hits"]
        hits.extend(current_hits)
        if len(current_hits) < params["per_page"]:
            break
        params["page"] += 1
    return hits

# Нужен ли здесь этот код?
def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    inabakumori_id = "2373395"
    inabakumori_songs_info = get_songs_by_artist(inabakumori_id, genius_access_token)
    for song_info in inabakumori_songs_info:
        download_song_text(song_info=song_info)
        download_song_image(genius_access_token, song_info=song_info)


if __name__ == "__main__":
    main()
