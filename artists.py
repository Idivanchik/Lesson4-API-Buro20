import argparse
from dotenv import load_dotenv
import os
from tools import download_song_image, download_song_text, get_songs_by_artist


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for getting information about artist's songs by id on Genius.com")
    parser.add_argument("-id", "--id", help="Put artist's id here.", type=int, required=False)
    args = parser.parse_args()
    if args.id:
        artist_id = args.id
    else:
        artist_id = input("Inter artist's id: ")
        print()
    artist_songs_info = get_songs_by_artist(artist_id, genius_access_token)
    for song_info in artist_songs_info:
        for key in song_info.keys():
            print(f"{key}: {song_info[key]}")
        download_song_text(song_info=song_info)
        download_song_image(genius_access_token, song_info=song_info)


if __name__ == "__main__":
    main()
