import argparse
from dotenv import load_dotenv
import os
from tools import search_by_name, get_song_info, get_artist_info


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for searching content on Genius.com")
    parser.add_argument("-s", "--search", help="Put name here.", required=False)
    args = parser.parse_args()
    if args.search:
        name = args.search
    else:
        name = input("Search on Genius.com: ")
    hits = search_by_name(name, genius_access_token)
    artists_ids = []
    print()
    for hit in hits:
        hit_info = hit["result"]
        song_info = get_song_info(song_info_raw=hit_info)
        print("result type: song")
        for key in song_info.keys():
            print(f"{key}: {song_info[key]}")
        print()
        for primary_artist in hit_info["primary_artists"]:
            artist_id = primary_artist["id"]
            if artist_id not in artists_ids:
                artist_info = get_artist_info(artist_id, genius_access_token)
                artists_ids.append(artist_id)
                if name.lower() in artist_info["name"].lower():
                    print("result type: artist")
                    for key in artist_info.keys():
                        print(f"{key}: {artist_info[key]}")
                    print()


if __name__ == "__main__":
    main()
