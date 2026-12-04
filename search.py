import argparse
from dotenv import load_dotenv
import os
from tools import search_by_name, get_song_info, get_artist_info, get_songs_by_artist


def main():
    load_dotenv()
    genius_access_token = os.environ["GENIUS_ACCESS_TOKEN"]
    parser = argparse.ArgumentParser(description="This program may be used for searching songs on Genius.com by song's title or name of it's author.")
    parser.add_argument("-s", "--search", help="Put name here.", required=False)
    args = parser.parse_args()
    if args.search:
        name = args.search
    else:
        name = input("Search on Genius.com: ")
    hits = search_by_name(name, genius_access_token)
    artists_ids = []
    print("\n==================================================\n")
    print("Searching by title: \n")
    if len(hits) > 0:
        for hit in hits:
            hit_info = hit["result"]
            song_info = get_song_info(song_info_raw=hit_info)
            in_artist_list = False
            for primary_artist in hit_info["primary_artists"]:
                hit_artist_id = primary_artist["id"]
                if name.lower() in primary_artist["name"].lower():
                    if hit_artist_id not in artists_ids:
                        artists_ids.append(hit_artist_id)
                    in_artist_list = True
            if not in_artist_list or name in song_info["title"]:
                for key in song_info.keys():
                    print(f"{key}: {song_info[key]}")
                print()
        print("==================================================\n")
        print("Searching by artist's name: \n")
        if len(artists_ids) > 0:
            for artist_id in artists_ids:
                artist_info = get_artist_info(artist_id, genius_access_token)
                for key in artist_info.keys():
                    print(f"{key}: {artist_info[key]}")
                print("\n" + artist_info["name"] + "'s songs:\n")
                artist_songs_info = get_songs_by_artist(artist_id, genius_access_token)
                for song_info in artist_songs_info:
                    for key in song_info.keys():
                        print(f"{key}: {song_info[key]}")
                    print()
                print("\n==================================================\n")
        else:
            print("No results.")
    else:
        print("No results.")


if __name__ == "__main__":
    main()
