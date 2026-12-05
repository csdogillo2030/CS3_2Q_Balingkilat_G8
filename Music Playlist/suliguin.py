# Suliguin, Jose Santiago T.

class Song:
    def __init__(self, title, artist, album, duration, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.language = language
    def ___str__(self):
        return f"Title: {self.title} \n Artist: {self.artist} \n Album: {self.album} \n Duration: {self.duration} \n Language: {self.language}"
