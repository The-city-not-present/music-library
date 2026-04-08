from dataclasses import dataclass
from datetime import date
from typing import Dict

from .common_types import NodeID, CatalogNodeType
from .base inport BaseEntityNode


@dataclass
class CatalogNode(BaseEntityNode):
    id: NodeID
    title: str
    type: CatalogNodeType
    author_ids:  list[NodeID] = None
    creation_date: date
    copyright_holder_ids:  list[NodeID]
    properties: Dict = field(default_factory=dict)
    links: dict[str, str]
