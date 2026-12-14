from dataclasses import dataclass
from model.artist import Artist

@dataclass
class Album:
    id : int
    title : str
    artist_id : Artist