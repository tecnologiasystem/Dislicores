"""
API Router para Contactos (Contacts)
Endpoints para gestión de contactos
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.api.models import ContactRequest, BulkAddContactsRequest
from app.bll.contacts_bll import ContactsBLL

router = APIRouter(
    prefix="/v1/contacts",
    tags=["Contacts"]
)

bll = ContactsBLL()


@router.get("")
async def get_contacts(
    search: Optional[str] = Query(None),
    after: Optional[str] = Query(None),
    before: Optional[str] = Query(None),
    limit: Optional[int] = Query(50),
    page: Optional[int] = Query(None),
    size: Optional[int] = Query(None)
):
    """Obtiene todos los contactos con filtros opcionales"""
    try:
        params = {
            "search": search,
            "after": after,
            "before": before,
            "limit": limit,
            "page": page,
            "size": size
        }
        params = {k: v for k, v in params.items() if v is not None}
        return await bll.get_contacts(params if params else None)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("")
async def create_contact(request: ContactRequest):
    """Crea un nuevo contacto"""
    try:
        return await bll.create_contact(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{contact_id}")
async def get_contact_by_id(contact_id: str):
    """Obtiene un contacto por ID"""
    try:
        return await bll.get_contact_by_id(contact_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{contact_id}")
async def update_contact(contact_id: str, request: ContactRequest):
    """Actualiza un contacto"""
    try:
        return await bll.update_contact(contact_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk_add")
async def bulk_add_contacts(request: BulkAddContactsRequest):
    """Crea múltiples contactos en bulk"""
    try:
        return await bll.bulk_add_contacts(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{contact_id}/archive")
async def archive_contact(contact_id: str):
    """Archiva un contacto"""
    try:
        return await bll.archive_contact(contact_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/variable_fields")
async def get_variable_fields():
    """Obtiene los campos variables disponibles para contactos"""
    try:
        return await bll.get_variable_fields()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
