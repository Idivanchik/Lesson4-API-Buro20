import argparse
from dotenv import load_dotenv
import os
from tools import download_song_image, download_song_text, get_song_info


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for downloading song's image and lyrics and getting information about it by id on Genius.com")
    parser.add_argument("-id", "--id", help="Put song's id here.", type=int, required=False)
    args = parser.parse_args()
    if args.id:
        song_id = args.id
    else:
        song_id = input("Inter song's id: ")
        print()
    song_info = get_song_info(song_id=song_id, access_token=genius_access_token)
    for key in song_info.keys():
        print(f"{key}: {song_info[key]}")
    download_song_text(song_info=song_info)
    download_song_image(genius_access_token, song_info=song_info)


if __name__ == "__main__":
    main()
