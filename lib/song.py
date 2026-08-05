class Song:
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self,name,artist,genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        #prevent duplicates
        if genre not in cls.genres:
            cls.genres.append(genre)
            cls.genre_count[genre] = 0
        #always add to count
        Song.add_to_genre_count(genre)

    @classmethod
    def add_to_artists(cls, artist):
        #prevent duplicates
        if artist not in cls.artists:
            cls.artists.append(artist)
            cls.artist_count[artist] = 0
        #always add to count
        Song.add_to_artist_count(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] += 1

    @classmethod
    def add_to_artist_count(cls, artist):
        cls.artist_count[artist] += 1
