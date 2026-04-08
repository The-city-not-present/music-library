from fastapi import APIRouter

from service.catalog_service import CatalogService
from service.creativework_service import CreativeWorkService
from service.recording_service import RecordingService



router = APIRouter()

catalog_service = CatalogService()
creativework_service = CreativeWorkService()
recording_service = RecordingService()



@router.get("/catalog/{id}")
def get_catalog(id: str):
    return catalog_service.get_catalog_node(id)

@router.get("/creativework/{id}")
def get_creativework(id: str):
    return creativework.get_creativework_node(id)

@router.get("/recording/{id}")
def get_recording(id: str):
    return recording_service.get_recording_node(id)
