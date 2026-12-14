from dataclasses import dataclass
from model.album import Album

@dataclass
class Track:
    id : int
    name : str
    album_id :Album
    genre_id :int
