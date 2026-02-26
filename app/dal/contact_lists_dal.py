"""
Data Access Layer para Listas de Contactos (Contact Lists)
"""
from typing import Dict, Any, Optional
from app.dal.external_api_client import ExternalAPIClient


class ContactListsDAL:
    """DAL para operaciones de listas de contactos"""
    
    def __init__(self):
        self.client = ExternalAPIClient()
    
    async def get_contact_lists(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene todas las listas de contactos
        Endpoint: GET /v1/contact_lists
        """
        return await self.client.get("/v1/contact_lists", params=params)
    
    async def get_contact_list_by_id(self, list_id: str) -> Dict[str, Any]:
        """
        Obtiene una lista de contactos por ID
        Endpoint: GET /v1/contact_lists/{id}
        """
        return await self.client.get(f"/v1/contact_lists/{list_id}")
    
    async def create_contact_list(self, list_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea una nueva lista de contactos
        Endpoint: POST /v1/contact_lists
        """
        return await self.client.post("/v1/contact_lists", list_data)
    
    async def update_contact_list(self, list_id: str, list_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza una lista de contactos
        Endpoint: PUT /v1/contact_lists/{id}
        """
        return await self.client.put(f"/v1/contact_lists/{list_id}", list_data)
    
    async def archive_contact_list(self, list_id: str) -> Dict[str, Any]:
        """
        Archiva una lista de contactos
        Endpoint: POST /v1/contact_lists/{id}/archive
        """
        return await self.client.post(f"/v1/contact_lists/{list_id}/archive", {})
    
    async def restore_contact_list(self, list_id: str) -> Dict[str, Any]:
        """
        Restaura una lista de contactos archivada
        Endpoint: POST /v1/contact_lists/{id}/restore
        """
        return await self.client.post(f"/v1/contact_lists/{list_id}/restore", {})
    
    async def get_contacts_from_list(self, list_id: str) -> Dict[str, Any]:
        """
        Obtiene los contactos de una lista
        Endpoint: GET /v1/contact_lists/{id}/contacts
        """
        return await self.client.get(f"/v1/contact_lists/{list_id}/contacts")
    
    async def add_contacts_to_list(self, list_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Añade contactos a una lista
        Endpoint: POST /v1/contact_lists/{id}/add
        """
        return await self.client.post(f"/v1/contact_lists/{list_id}/add", contacts_data)
    
    async def remove_contacts_from_list(self, list_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Elimina contactos de una lista
        Endpoint: POST /v1/contact_lists/{id}/remove
        """
        return await self.client.post(f"/v1/contact_lists/{list_id}/remove", contacts_data)
