from track_uris import build_track_uri_csv, BATCH_SIZE, DEFAULT_CSV
from spotify_service import load_uris_from_csv, create_playlist_from_uris


def main():
    csv_path = build_track_uri_csv()
    uris = load_uris_from_csv(csv_path)
    playlist_id = create_playlist_from_uris(uris, batch_size=BATCH_SIZE)

    print("Playlist created:", playlist_id)


if __name__ == "__main__":
    main()
