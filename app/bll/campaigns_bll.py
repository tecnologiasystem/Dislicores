"""
Business Logic Layer para Campañas (Campaigns)
"""
from typing import Dict, Any, Optional
from app.dal.campaigns_dal import CampaignsDAL


class CampaignsBLL:
    """BLL para gestión de campañas"""
    
    def __init__(self):
        self.dal = CampaignsDAL()
    
    async def get_campaigns(self) -> Dict[str, Any]:
        """Obtiene todas las campañas"""
        return await self.dal.get_campaigns()
    
    async def get_campaign_by_id(self, campaign_id: str) -> Dict[str, Any]:
        """Obtiene una campaña específica"""
        return await self.dal.get_campaign_by_id(campaign_id)
    
    async def get_campaigns_by_sequence(self, sequence_id: str) -> Dict[str, Any]:
        """Obtiene campañas por secuencia"""
        return await self.dal.get_campaigns_by_sequence(sequence_id)
    
    async def create_campaign(self, campaign_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea una nueva campaña
        TODO: Aquí se pueden agregar validaciones de negocio
        """
        return await self.dal.create_campaign(campaign_data)
    
    async def update_campaign(self, campaign_id: str, campaign_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza una campaña"""
        return await self.dal.update_campaign(campaign_id, campaign_data)
    
    async def start_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """Inicia una campaña"""
        return await self.dal.start_campaign(campaign_id)
    
    async def stop_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """Detiene una campaña"""
        return await self.dal.stop_campaign(campaign_id)
    
    async def archive_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """Archiva una campaña"""
        return await self.dal.archive_campaign(campaign_id)
    
    async def restore_campaign(self, campaign_id: str) -> Dict[str, Any]:
        """Restaura una campaña"""
        return await self.dal.restore_campaign(campaign_id)
    
    async def add_contact_to_campaign(self, campaign_id: str, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """Añade un contacto a la campaña"""
        return await self.dal.add_contact_to_campaign(campaign_id, contact_data)
    
    async def bulk_add_contacts(self, campaign_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """Añade múltiples contactos a la campaña"""
        return await self.dal.bulk_add_contacts(campaign_id, contacts_data)
    
    async def get_touchpoints(self, campaign_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene touchpoints de la campaña"""
        return await self.dal.get_touchpoints(campaign_id, params)
    
    async def get_touchpoint_by_id(self, campaign_id: str, touchpoint_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene un touchpoint específico"""
        return await self.dal.get_touchpoint_by_id(campaign_id, touchpoint_id, params)
    
    async def get_contacts_results(self, campaign_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene resultados de contactos"""
        return await self.dal.get_contacts_results(campaign_id, params)
