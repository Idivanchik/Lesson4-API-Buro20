import argparse
from dotenv import load_dotenv
import os
from tools import search_by_name, get_song_info, get_artist_info, get_songs_by_artist


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for getting information about artist's songs by id or name on Genius.com")
    parser.add_argument("-id", "--id", help="Put artist's id here.", type=int, required=False)
    parser.add_argument("-s", "--search", help="Put artist's name here.", required=False)
    args = parser.parse_args()
    if args.id:
        artist_info = get_artist_info(args.id, genius_access_token)
        print("artist: " + artist_info["name"])
        for key in list(artist_info.keys())[1:]:
            print(f"{key}: {artist_info[key]}")
        print()
        print(artist_info["name"] + "'s songs:")
        print()
        artists_songs_info = get_songs_by_artist(artist_info["id"], genius_access_token)
        for song_info in artists_songs_info:
            for key in song_info.keys():
                print(f"{key}: {song_info[key]}")
            print()
        print("==================================================\n")
    else:
        if args.search:
            name = args.search
        else:
            name = input("Search artists on Genius.com: ")
        hits = search_by_name(name, genius_access_token)
        artists_ids = []
        print()
        for hit in hits:
            hit_info = hit["result"]
            for primary_artist in hit_info["primary_artists"]:
                artist_id = primary_artist["id"]
                if artist_id not in artists_ids:
                    artist_info = get_artist_info(artist_id, genius_access_token)
                    artists_ids.append(artist_id)
                    if name.lower() in artist_info["name"].lower():
                        print("artist: " + artist_info["name"])
                        for key in list(artist_info.keys())[1:]:
                            print(f"{key}: {artist_info[key]}")
                        print()
                        print(artist_info["name"] + "'s songs:")
                        print()
                        artists_songs_info = get_songs_by_artist(artist_info["id"], genius_access_token)
                        for song_info in artists_songs_info:
                            for key in song_info.keys():
                                print(f"{key}: {song_info[key]}")
                            print()
                        print("==================================================\n")


if __name__ == "__main__":
    main()
