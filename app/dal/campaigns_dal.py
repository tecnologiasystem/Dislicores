"""
Data Access Layer para Campañas (Campaigns)
Gestiona las llamadas a la API de Lula relacionadas con campañas
"""
from typing import Dict, Any, List, Optional
from app.dal.external_api_client import ExternalAPIClient


class CampaignsDAL:
    """DAL para operaciones de campañas"""
    
    def __init__(self):
        self.client = ExternalAPIClient()
    
    async def get_campaigns(self) -> Dict[str, Any]:
        """
        Obtiene todas las campañas
        Endpoint: GET /v1/campaigns
        """
        return await self.client.get("/v1/campaigns")
    
    async def get_campaign_by_id(self, campaign_id: str) -> Dict[str, Any]:
        """
        Obtiene una campaña por ID
        Endpoint: GET /v1/campaigns/{id}
        """
        return await self.client.get(f"/v1/campaigns/{campaign_id}")
    
    async def get_campaigns_by_sequence(self, sequence_id: str) -> Dict[str, Any]:
        """
        Obtiene campañas por ID de secuencia
        Endpoint: GET /v1/campaigns/by-sequence/{id}
        """
        return await self.client.get(f"/v1/campaigns/by-sequence/{sequence_id}")
    
    async def create_campaign(self, campaign_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea una nueva campaña
        Endpoint: POST /v1/campaigns
        """
        return await self.client.post("/v1/campaigns", campaign_data)
    
    async def update_campaign(self, campaign_id: str, campaign_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza una campaña existente
        Endpoint: PUT /v1/campaigns/{id}
        """
        return await self.client.put(f"/v1/campaigns/{campaign_id}", campaign_data)
    
    async def start_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """
        Inicia una campaña
        Endpoint: POST /v1/campaigns/{id}/start
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/start", {})
    
    async def stop_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """
        Detiene una campaña
        Endpoint: POST /v1/campaigns/{id}/stop
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/stop", {})
    
    async def archive_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """
        Archiva una campaña
        Endpoint: POST /v1/campaigns/{id}/archive
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/archive", {})
    
    async def restore_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """
        Restaura una campaña archivada
        Endpoint: POST /v1/campaigns/{id}/restore
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/restore", {})
    
    async def add_contact_to_campaign(self, campaign_id: str, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Añade un contacto a una campaña
        Endpoint: POST /v1/campaigns/{id}/contacts
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/contacts", contact_data)
    
    async def bulk_add_contacts(self, campaign_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Añade múltiples contactos a una campaña
        Endpoint: POST /v1/campaigns/{id}/contacts/bulk_add
        """
        return await self.client.post(f"/v1/campaigns/{campaign_id}/contacts/bulk_add", contacts_data)
    
    async def get_touchpoints(self, campaign_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene los touchpoints de una campaña
        Endpoint: GET /v1/campaigns/{id}/touchpoints
        """
        return await self.client.get(f"/v1/campaigns/{campaign_id}/touchpoints", params=params)
    
    async def get_touchpoint_by_id(self, campaign_id: str, touchpoint_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene un touchpoint específico
        Endpoint: GET /v1/campaigns/{id}/touchpoints/{touchpointId}
        """
        return await self.client.get(f"/v1/campaigns/{campaign_id}/touchpoints/{touchpoint_id}", params=params)
    
    async def get_contacts_results(self, campaign_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene resultados de contactos de una campaña
        Endpoint: GET /v1/campaigns/{id}/contacts/results
        """
        return await self.client.get(f"/v1/campaigns/{campaign_id}/contacts/results", params=params)
