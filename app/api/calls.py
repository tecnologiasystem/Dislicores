"""
API Router para Llamadas (Calls)
Gestión de llamadas telefónicas automatizadas
"""
from fastapi import APIRouter, HTTPException
from app.api.models import StartCallRequest, BulkStartCallRequest
from app.bll.calls_bll import CallsBLL

router = APIRouter(
    prefix="/v1/calls",
    tags=["📞 Llamadas"],
    responses={
        500: {"description": "Error interno del servidor"},
        400: {"description": "Solicitud inválida"}
    }
)

bll = CallsBLL()


@router.post(
    "",
    summary="Iniciar llamada individual",
    description="""
    Inicia una llamada telefónica individual con los datos proporcionados.
    
    **Parámetros importantes:**
    - `to`: Número de teléfono del destinatario (requerido)
    - `name`: Nombre del contacto (requerido)
    - `scriptId`: ID del script a utilizar (opcional)
    - `preRecorded`: Si es una llamada pre-grabada (requerido)
    
    **Ejemplo de uso:**
    ```json
    {
      "to": "+573001234567",
      "name": "Juan Pérez",
      "preRecorded": false,
      "scriptId": "script_123"
    }
    ```
    """,
    response_description="Llamada iniciada exitosamente"
)
async def start_call(request: StartCallRequest):
    """Inicia una llamada telefónica individual"""
    try:
        result = await bll.start_call(request.model_dump(exclude_none=True))
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al iniciar la llamada: {str(e)}")


@router.post(
    "/bulk",
    summary="Iniciar múltiples llamadas",
    description="""
    Inicia múltiples llamadas telefónicas en una sola operación (bulk).
    
    **Ideal para:**
    - Campañas masivas
    - Notificaciones a grupos grandes
    - Recordatorios múltiples
    
    **Ejemplo de uso:**
    ```json
    {
      "items": [
        {
          "to": "+573001234567",
          "name": "Juan Pérez",
          "preRecorded": false
        },
        {
          "to": "+573009876543",
          "name": "María García",
          "preRecorded": false
        }
      ]
    }
    ```
    """,
    response_description="Llamadas iniciadas exitosamente"
)
async def bulk_start_call(request: BulkStartCallRequest):
    """Inicia múltiples llamadas telefónicas en bulk"""
    try:
        result = await bll.bulk_start_calls(request.model_dump(exclude_none=True))
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al iniciar las llamadas: {str(e)}")
