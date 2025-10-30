def print_lyrics():
    lyrics=[
        "Hathon ko sambhaale mere hatrhon me",
        "Kese hathon ko sambhaale mere hathon mein?"
        "Jab tak neend aaye in lakeeron mein"
        "Batein hon.."
        "Haan..."
    ]
    delays=[2.0, 1.8 2.1, 2.4,1.7]
    print("Arz kiya hai Lyrics")
    time.sleep(1.5)
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])