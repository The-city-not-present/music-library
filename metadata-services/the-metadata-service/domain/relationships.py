from dataclasses import dataclass, field
from typing import Dict
from datetime import date

from .common_types import NodeID, RelationshipID, Confidence, RelationshipType


@dataclass
class Relationship:
    id: RelationshipID   # Unique identifier for this relationship
    from_node_id: NodeID  # The ID of the source CatalogNode
    to_node_id: NodeID    # The ID of the target CatalogNode
    type: RelationshipType           # e.g., "performed_by", "collaborated_with", "derived_from"
    confidence: Confidence = 1.0  # 0.0 to 1.0, default full confidence
    properties: Dict = field(default_factory=dict)  # Optional metadata about the relationship
    created_at: date = field(default_factory=date.today)  # When this relationship was recorded - if you re-run your ETL or sync from external sources, having a created_at field lets you decide: “Ignore relationships older than X”, “Update confidence only if newer than last recorded”
