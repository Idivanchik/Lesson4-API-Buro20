import argparse
from dotenv import load_dotenv
import os
from tools import search_by_name, get_song_info, download_song_image, download_song_text


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for downloading song's image and lyrics by its name or id on Genius.com")
    parser.add_argument("-id", "--id", help="Put song's id here.", type=int, required=False)
    parser.add_argument("-s", "--search", help="Put song's name here.", required=False)
    args = parser.parse_args()
    if args.id:
        song_info = get_song_info(song_id=args.id, access_token=genius_access_token)
        download_song_text(song_info=song_info)
        download_song_image(genius_access_token, song_info=song_info)
    else:
        if args.search:
            name = args.search
        else:
            name = input("Search on Genius.com: ")
        hits = search_by_name(name, genius_access_token)
        for hit in hits:
            hit_info = hit["result"]
            song_info = get_song_info(song_info_raw=hit_info)
            download_song_text(song_info=song_info)
            download_song_image(genius_access_token, song_info=song_info)
    print("Downloaded images and lyrics successfully.")


if __name__ == "__main__":
    main()
