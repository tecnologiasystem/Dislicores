"""
API Router para Scripts
Endpoints para gestión de scripts (phone, blaster, email, text)
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.api.models import (
    PhoneScriptRequest, 
    BlasterScriptRequest, 
    EmailScriptRequest, 
    TextScriptRequest,
    UseCaseAssociationRequest
)
from app.bll.scripts_bll import ScriptsBLL

router = APIRouter(
    prefix="/v1/scripts",
    tags=["Scripts"]
)

bll = ScriptsBLL()


# ==================== GENERAL ====================
@router.get("")
async def get_scripts(
    direction: Optional[str] = Query(None),
    status: Optional[str] = Query(None)
):
    """Obtiene todos los scripts"""
    try:
        params = {}
        if direction:
            params["direction"] = direction
        if status:
            params["status"] = status
        return await bll.get_scripts(params if params else None)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{script_id}")
async def get_script_by_id(script_id: str):
    """Obtiene un script por ID"""
    try:
        return await bll.get_script_by_id(script_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{script_id}/archive")
async def archive_script(script_id: str):
    """Archiva un script"""
    try:
        return await bll.archive_script(script_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{script_id}/restore")
async def restore_script(script_id: str):
    """Restaura un script archivado"""
    try:
        return await bll.restore_script(script_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== PHONE SCRIPTS ====================
@router.post("/phone")
async def create_phone_script(request: PhoneScriptRequest):
    """Crea un script de teléfono"""
    try:
        return await bll.create_phone_script(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/phone/{script_id}")
async def update_phone_script(script_id: str, request: PhoneScriptRequest):
    """Actualiza un script de teléfono"""
    try:
        return await bll.update_phone_script(script_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/phone/{script_id}/use_cases")
async def get_phone_script_use_cases(script_id: str):
    """Obtiene los casos de uso de un script de teléfono"""
    try:
        return await bll.get_phone_script_use_cases(script_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/phone/{script_id}/use_cases")
async def update_phone_script_use_cases(script_id: str, request: list[UseCaseAssociationRequest]):
    """Actualiza los casos de uso de un script de teléfono"""
    try:
        data = [item.model_dump(exclude_none=True) for item in request]
        return await bll.update_phone_script_use_cases(script_id, {"useCaseAssociations": data})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== BLASTER SCRIPTS ====================
@router.post("/blaster")
async def create_blaster_script(request: BlasterScriptRequest):
    """Crea un script blaster"""
    try:
        return await bll.create_blaster_script(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/blaster/{script_id}")
async def update_blaster_script(script_id: str, request: BlasterScriptRequest):
    """Actualiza un script blaster"""
    try:
        return await bll.update_blaster_script(script_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== EMAIL SCRIPTS ====================
@router.post("/email")
async def create_email_script(request: EmailScriptRequest):
    """Crea un script de email"""
    try:
        return await bll.create_email_script(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/email/{script_id}")
async def update_email_script(script_id: str, request: EmailScriptRequest):
    """Actualiza un script de email"""
    try:
        return await bll.update_email_script(script_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== TEXT SCRIPTS ====================
@router.get("/text")
async def get_text_scripts(
    status: Optional[str] = Query(None)
):
    """Obtiene scripts de texto"""
    try:
        params = {"status": status} if status else None
        return await bll.get_text_scripts(params)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/text/{script_id}")
async def get_text_script_by_id(script_id: str):
    """Obtiene un script de texto por ID"""
    try:
        return await bll.get_text_script_by_id(script_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/text")
async def create_text_script(request: TextScriptRequest):
    """Crea un script de texto"""
    try:
        return await bll.create_text_script(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/text/{script_id}")
async def update_text_script(script_id: str, request: TextScriptRequest):
    """Actualiza un script de texto"""
    try:
        return await bll.update_text_script(script_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
