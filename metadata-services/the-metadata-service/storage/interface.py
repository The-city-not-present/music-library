# storage/interfaces.py

from abc import ABC, abstractmethod
from domain.entities import Track, Artist, Album

class TrackRepository(ABC):
    @abstractmethod
    def get_by_id(self, track_id: int) -> Track:
        pass

    @abstractmethod
    def save(self, track: Track) -> None:
        pass

class ArtistRepository(ABC):
    @abstractmethod
    def get_by_id(self, artist_id: int) -> Artist:
        pass

    @abstractmethod
    def save(self, artist: Artist) -> None:
        pass

class AlbumRepository(ABC):
    @abstractmethod
    def get_by_id(self, album_id: int) -> Album:
        pass

    @abstractmethod
    def save(self, album: Album) -> None:
        pass
