"""
Data Access Layer para Contactos (Contacts)
Gestiona las llamadas a la API de Lula relacionadas con contactos
"""
from typing import Dict, Any, Optional
from app.dal.external_api_client import ExternalAPIClient


class ContactsDAL:
    """DAL para operaciones de contactos"""
    
    def __init__(self):
        self.client = ExternalAPIClient()
    
    async def get_contacts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene todos los contactos
        Endpoint: GET /v1/contacts
        """
        return await self.client.get("/v1/contacts", params=params)
    
    async def get_contact_by_id(self, contact_id: str) -> Dict[str, Any]:
        """
        Obtiene un contacto por ID
        Endpoint: GET /v1/contacts/{id}
        """
        return await self.client.get(f"/v1/contacts/{contact_id}")
    
    async def create_contact(self, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un nuevo contacto
        Endpoint: POST /v1/contacts
        """
        return await self.client.post("/v1/contacts", contact_data)
    
    async def update_contact(self, contact_id: str, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un contacto existente
        Endpoint: PUT /v1/contacts/{id}
        """
        return await self.client.put(f"/v1/contacts/{contact_id}", contact_data)
    
    async def bulk_add_contacts(self, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea múltiples contactos
        Endpoint: POST /v1/contacts/bulk_add
        """
        return await self.client.post("/v1/contacts/bulk_add", contacts_data)
    
    async def archive_contact(self, contact_id: str) -> Dict[str, Any]:
        """
        Archiva un contacto
        Endpoint: POST /v1/contacts/{id}/archive
        """
        return await self.client.post(f"/v1/contacts/{contact_id}/archive", {})
    
    async def get_variable_fields(self) -> Dict[str, Any]:
        """
        Obtiene los campos variables disponibles
        Endpoint: GET /v1/contacts/variable_fields
        """
        return await self.client.get("/v1/contacts/variable_fields")
