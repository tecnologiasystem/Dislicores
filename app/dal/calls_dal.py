"""
Data Access Layer para Llamadas (Calls)
Gestiona las llamadas a la API de Lula relacionadas con llamadas
"""
from typing import Dict, Any, List
from app.dal.external_api_client import ExternalAPIClient


class CallsDAL:
    """DAL para operaciones de llamadas"""
    
    def __init__(self):
        self.client = ExternalAPIClient()
    
    async def start_call(self, call_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inicia una llamada individual
        Endpoint: POST /v1/calls
        """
        return await self.client.post("/v1/calls", call_data)
    
    async def bulk_start_calls(self, calls_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inicia múltiples llamadas en bulk
        Endpoint: POST /v1/calls/bulk
        """
        return await self.client.post("/v1/calls/bulk", calls_data)
