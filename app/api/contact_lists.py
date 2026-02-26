"""
API Router para Listas de Contactos (Contact Lists)
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.api.models import ContactListRequest, AddRemoveContactsRequest
from app.bll.contact_lists_bll import ContactListsBLL

router = APIRouter(
    prefix="/v1/contact_lists",
    tags=["Contact Lists"]
)

bll = ContactListsBLL()


@router.get("")
async def get_contact_lists(
    includeContactCount: Optional[bool] = Query(False)
):
    """Obtiene todas las listas de contactos"""
    try:
        params = {"includeContactCount": includeContactCount} if includeContactCount else None
        return await bll.get_contact_lists(params)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("")
async def create_contact_list(request: ContactListRequest):
    """Crea una nueva lista de contactos"""
    try:
        return await bll.create_contact_list(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{list_id}")
async def get_contact_list_by_id(list_id: str):
    """Obtiene una lista de contactos por ID"""
    try:
        return await bll.get_contact_list_by_id(list_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{list_id}")
async def update_contact_list(list_id: str, request: ContactListRequest):
    """Actualiza una lista de contactos"""
    try:
        return await bll.update_contact_list(list_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{list_id}/archive")
async def archive_contact_list(list_id: str):
    """Archiva una lista de contactos"""
    try:
        return await bll.archive_contact_list(list_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{list_id}/restore")
async def restore_contact_list(list_id: str):
    """Restaura una lista de contactos archivada"""
    try:
        return await bll.restore_contact_list(list_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{list_id}/contacts")
async def get_contacts_from_list(list_id: str):
    """Obtiene los contactos de una lista"""
    try:
        return await bll.get_contacts_from_list(list_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{list_id}/add")
async def add_contacts_to_list(list_id: str, request: AddRemoveContactsRequest):
    """Añade contactos a una lista"""
    try:
        return await bll.add_contacts_to_list(list_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{list_id}/remove")
async def remove_contacts_from_list(list_id: str, request: AddRemoveContactsRequest):
    """Elimina contactos de una lista"""
    try:
        return await bll.remove_contacts_from_list(list_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
