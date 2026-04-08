from domain.catalog import CatalogNode
from domain.common_types import ErrorEntityNotFound
from storage.interface import EntityRepository
from storage.impl import EntityRepositoryImpl

class ErrorCatalogNodeNotFound(ErrorEntityNotFound):
    """Raised when a catalog node with a given ID does not exist."""
    def __init__(self, id: str):
        super().__init__(f"CreativeWork #{id} not found")
        self.creative_work_id = id

class CatalogService:
    def __init__(self, repo: EntityRepository = None):
        self.repo = repo or EntityRepositoryImpl()

    def get_catalog_node(self, id: str) -> CatalogNode:
        data = self.repo.get(id)
        if not data:
            raise ErrorCatalogNodeNotFound(id)
        return CatalogNode(**data)
