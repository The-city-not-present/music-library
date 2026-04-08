from domain.creativeworks import CreativeWorkNode
from domain.common_types import ErrorEntityNotFound
from storage.interface import CreativeWorksRepository
from storage.impl import CreativeWorksRepositoryImpl

class ErrorCreativeWorkNotFound(ErrorEntityNotFound):
    """Raised when a creative work with a given ID does not exist."""
    def __init__(self, id: str):
        super().__init__(f"CreativeWork #{id} not found")
        self.creative_work_id = id

class CreativeWorkService:
    def __init__(self, repo: CreativeWorksRepository = None):
        self.repo = repo or CreativeWorksRepositoryImpl()

    def get_creativework_node(self, id: str) -> CreativeWorkNode:
        data = self.repo.get(id)
        if not data:
            raise ErrorCreativeWorkNotFound(id)
        return CreativeWorkNode(**data)
