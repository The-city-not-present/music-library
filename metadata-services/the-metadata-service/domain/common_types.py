from enum import Enum
from typing import Literal

# Errors

class ErrorEntityNotFound(Exception):
    """Base exception for not found errors."""
    pass


# ----------------------------
# Node and Relationship Types
# ----------------------------


CatalogNodeType = str
# class CatalogNodeType(str, Enum):
#     ARTIST = "artist"
#     ALBUM = "album"
#     TRACK = "track"
#     SESSION = "session"
#     LABEL = "label"
#     MOVIE = "movie"
#     # add more as needed

class RelationshipType(str, Enum):
    # AUTHORED_BY = "authored_by"
    # PERFORMED_BY = "performed_by"
    # PRODUCED_BY = "produced_by"
    # COLLABORATED_WITH = "collaborated_with"
    ISINSTANCEOF = "is_instance_of"
    DERIVED_FROM = "derived_from"
    # add more as needed

class CreativeWorkNodeType(str, Enum): # TODO: review
    UNCERTAIN_MUSIC = "uncertain_music_file"
    TEXT = "text"
    MELODY = "melody"
    PERFORMANCEEVENT = "performance_event"
    ARRANGEMENT = "arrangement"
    COMBINED = "combined"
    RECORDING = "recording"
    # add more as needed


# ----------------------------
# Confidence & Scores
# ----------------------------

# Optional: define a type for clarity
Confidence = float  # 0.0 = completely unsure, 1.0 = fully certain

# ----------------------------
# Generic ID type
# ----------------------------
NodeID = str
RelationshipID = str

# ----------------------------
# Optional: roles in creative works
# ----------------------------
CreativeRole = Literal[
    "composer",
    "lyricist",
    "performer",
    "producer",
    "arranger",
    "engineer",
    "remixer"
]

# ----------------------------
# Example utility: validating enums
# ----------------------------
def is_valid_node_type(value: str) -> bool:
    return value in CatalogNodeType._value2member_map_

def is_valid_relationship_type(value: str) -> bool:
    return value in RelationshipType._value2member_map_
