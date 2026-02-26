"""
API Router para Campañas (Campaigns)
Gestión completa de campañas de comunicación
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.api.models import CampaignRequest, AddContactRequest, AddRemoveContactsRequest
from app.bll.campaigns_bll import CampaignsBLL

router = APIRouter(
    prefix="/v1/campaigns",
    tags=["📊 Campañas"],
    responses={
        500: {"description": "Error interno del servidor"},
        400: {"description": "Solicitud inválida"},
        404: {"description": "Campaña no encontrada"}
    }
)

bll = CampaignsBLL()


@router.get(
    "",
    summary="Listar todas las campañas",
    description="""
    Obtiene una lista de todas las campañas creadas.
    
    **Retorna:**
    - Lista completa de campañas con su estado, nombre, descripción, etc.
    - Información de contactos asociados
    - Reglas de rellamado configuradas
    """,
    response_description="Lista de campañas"
)
async def get_campaigns():
    """Obtiene todas las campañas disponibles"""
    try:
        return await bll.get_campaigns()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener campañas: {str(e)}")


@router.post(
    "",
    summary="Crear nueva campaña",
    description="""
    Crea una nueva campaña de comunicación.
    
    **Parámetros:**
    - `name`: Nombre de la campaña (ej: "Promoción Black Friday")
    - `description`: Descripción detallada (opcional)
    - `sequences`: Secuencias de contacto (opcional)
    - `redialingRules`: Reglas de rellamado (opcional)
    - `contactLists`: Listas de contactos asociadas (opcional)
    
    **Ejemplo:**
    ```json
    {
      "name": "Campaña Navideña 2025",
      "description": "Promociones especiales de fin de año"
    }
    ```
    """,
    response_description="Campaña creada exitosamente",
    status_code=201
)
async def create_campaign(request: CampaignRequest):
    """Crea una nueva campaña de comunicación"""
    try:
        return await bll.create_campaign(request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear campaña: {str(e)}")


@router.get(
    "/by-sequence/{sequence_id}",
    summary="Obtener campañas por secuencia",
    description="Obtiene todas las campañas asociadas a un ID de secuencia específico",
    response_description="Campañas encontradas"
)
async def get_campaigns_by_sequence(sequence_id: str):
    """Obtiene campañas asociadas a una secuencia específica"""
    try:
        return await bll.get_campaigns_by_sequence(sequence_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener campañas: {str(e)}")


@router.get(
    "/{campaign_id}",
    summary="Obtener campaña específica",
    description="""
    Obtiene los detalles completos de una campaña por su ID.
    
    **Retorna:**
    - Información completa de la campaña
    - Estado actual
    - Contactos asociados
    - Reglas configuradas
    """,
    response_description="Detalles de la campaña"
)
async def get_campaign_by_id(campaign_id: str):
    """Obtiene una campaña específica por su ID"""
    try:
        return await bll.get_campaign_by_id(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener campaña: {str(e)}")


@router.put(
    "/{campaign_id}",
    summary="Actualizar campaña",
    description="""
    Actualiza los datos de una campaña existente.
    
    **Puedes actualizar:**
    - Nombre
    - Descripción
    - Listas de contactos
    - Reglas de rellamado
    - Secuencias
    """,
    response_description="Campaña actualizada"
)
async def update_campaign(campaign_id: str, request: CampaignRequest):
    """Actualiza una campaña existente"""
    try:
        return await bll.update_campaign(campaign_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al actualizar campaña: {str(e)}")


@router.post(
    "/{campaign_id}/start",
    summary="▶️ Iniciar campaña",
    description="""
    Activa e inicia una campaña.
    
    **Al iniciar:**
    - La campaña comienza a ejecutarse
    - Se empiezan a enviar comunicaciones según las reglas configuradas
    - Los contactos empiezan a ser contactados
    """,
    response_description="Campaña iniciada exitosamente"
)
async def start_campaign(campaign_id: str):
    """Inicia la ejecución de una campaña"""
    try:
        return await bll.start_campaign(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al iniciar campaña: {str(e)}")


@router.post(
    "/{campaign_id}/stop",
    summary="⏸️ Detener campaña",
    description="""
    Detiene temporalmente una campaña en ejecución.
    
    **Al detener:**
    - Se pausan todas las comunicaciones pendientes
    - Los contactos ya contactados mantienen su estado
    - La campaña puede reiniciarse después
    """,
    response_description="Campaña detenida"
)
async def stop_campaign(campaign_id: str):
    """Detiene temporalmente una campaña activa"""
    try:
        return await bll.stop_campaign(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al detener campaña: {str(e)}")


@router.post(
    "/{campaign_id}/archive",
    summary="📦 Archivar campaña",
    description="""
    Archiva una campaña que ya no está en uso.
    
    **Al archivar:**
    - La campaña se marca como inactiva
    - No aparece en las listas principales
    - Puede restaurarse después si es necesario
    """,
    response_description="Campaña archivada"
)
async def archive_campaign(campaign_id: str):
    """Archiva una campaña inactiva"""
    try:
        return await bll.archive_campaign(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al archivar campaña: {str(e)}")


@router.post(
    "/{campaign_id}/restore",
    summary="♻️ Restaurar campaña",
    description="""
    Restaura una campaña previamente archivada.
    
    **Al restaurar:**
    - La campaña vuelve a estar disponible
    - Aparece nuevamente en las listas
    - Mantiene toda su configuración original
    """,
    response_description="Campaña restaurada"
)
async def restore_campaign(campaign_id: str):
    """Restaura una campaña archivada"""
    try:
        return await bll.restore_campaign(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al restaurar campaña: {str(e)}")


@router.post(
    "/{campaign_id}/contacts",
    summary="➕ Agregar contacto a campaña",
    description="""
    Agrega un contacto individual a una campaña.
    
    **Parámetros:**
    - `contactId`: ID del contacto a agregar
    
    **Ejemplo:**
    ```json
    {
      "contactId": "contact_123"
    }
    ```
    """,
    response_description="Contacto agregado a la campaña",
    status_code=202
)
async def add_contact_to_campaign(campaign_id: str, request: AddContactRequest):
    """Agrega un contacto a la campaña especificada"""
    try:
        return await bll.add_contact_to_campaign(campaign_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al agregar contacto: {str(e)}")


@router.post(
    "/{campaign_id}/contacts/bulk_add",
    summary="➕ Agregar múltiples contactos",
    description="""
    Agrega varios contactos a una campaña en una sola operación.
    
    **Ideal para:**
    - Importar listas grandes
    - Agregar grupos completos
    - Actualizar campañas masivas
    
    **Ejemplo:**
    ```json
    {
      "contactIds": ["contact_1", "contact_2", "contact_3"]
    }
    ```
    """,
    response_description="Contactos agregados a la campaña",
    status_code=207
)
async def bulk_add_contacts_to_campaign(campaign_id: str, request: AddRemoveContactsRequest):
    """Agrega múltiples contactos a la campaña en bulk"""
    try:
        return await bll.bulk_add_contacts(campaign_id, request.model_dump(exclude_none=True))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al agregar contactos: {str(e)}")


@router.get(
    "/{campaign_id}/touchpoints",
    summary="📊 Obtener puntos de contacto",
    description="""
    Obtiene todos los puntos de contacto (touchpoints) de una campaña.
    
    **Un touchpoint es:** Cada interacción individual con un contacto (llamada, mensaje, etc.)
    
    **Filtros disponibles:**
    - `includeTranscripts`: Incluir transcripciones de llamadas (default: false)
    - `after`: Touchpoints después de cierta fecha
    - `before`: Touchpoints antes de cierta fecha
    - `limit`: Máximo de resultados (default: 50)
    - `page` / `size`: Paginación
    
    **Retorna:**
    - Historial completo de interacciones
    - Resultados de cada contacto
    - Duración de llamadas
    - Estados y outcomes
    """,
    response_description="Lista de touchpoints"
)
async def get_touchpoints(
    campaign_id: str,
    includeTranscripts: Optional[bool] = Query(False, description="Incluir transcripciones de llamadas"),
    after: Optional[str] = Query(None, description="Filtrar después de esta fecha"),
    before: Optional[str] = Query(None, description="Filtrar antes de esta fecha"),
    limit: Optional[int] = Query(50, description="Máximo de resultados"),
    page: Optional[int] = Query(None, description="Número de página"),
    size: Optional[int] = Query(None, description="Tamaño de página")
):
    """Obtiene todos los puntos de contacto de la campaña"""
    try:
        params = {
            "includeTranscripts": includeTranscripts,
            "after": after,
            "before": before,
            "limit": limit,
            "page": page,
            "size": size
        }
        params = {k: v for k, v in params.items() if v is not None}
        return await bll.get_touchpoints(campaign_id, params)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener touchpoints: {str(e)}")


@router.get(
    "/{campaign_id}/touchpoints/{touchpoint_id}",
    summary="🔍 Obtener touchpoint específico",
    description="""
    Obtiene el detalle completo de un punto de contacto específico.
    
    **Incluye:**
    - Información del contacto
    - Resultado de la interacción
    - Duración (si es llamada)
    - Transcripción (si se solicita)
    - Outcome/resultado
    """,
    response_description="Detalle del touchpoint"
)
async def get_touchpoint_by_id(
    campaign_id: str,
    touchpoint_id: str,
    includeTranscripts: Optional[bool] = Query(False, description="Incluir transcripción")
):
    """Obtiene un punto de contacto específico por ID"""
    try:
        params = {"includeTranscripts": includeTranscripts}
        return await bll.get_touchpoint_by_id(campaign_id, touchpoint_id, params)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener touchpoint: {str(e)}")


@router.get(
    "/{campaign_id}/contacts/results",
    summary="📈 Resultados de contactos",
    description="""
    Obtiene los resultados consolidados de todos los contactos en la campaña.
    
    **Retorna:**
    - Estado de cada contacto
    - Resultados de interacciones
    - Métricas de éxito
    - Historial de touchpoints por contacto
    
    **Filtros:**
    - Paginación con `page` y `size`
    - Rango de fechas con `after` y `before`
    - Límite con `limit`
    """,
    response_description="Resultados de contactos"
)
async def get_contacts_results(
    campaign_id: str,
    after: Optional[str] = Query(None, description="Después de esta fecha"),
    before: Optional[str] = Query(None, description="Antes de esta fecha"),
    limit: Optional[int] = Query(50, description="Máximo de resultados"),
    page: Optional[int] = Query(None, description="Número de página"),
    size: Optional[int] = Query(None, description="Tamaño de página")
):
    """Obtiene resultados de contactos de la campaña"""
    try:
        params = {
            "after": after,
            "before": before,
            "limit": limit,
            "page": page,
            "size": size
        }
        params = {k: v for k, v in params.items() if v is not None}
        return await bll.get_contacts_results(campaign_id, params)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener resultados: {str(e)}")
