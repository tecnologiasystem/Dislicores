"""
Business Logic Layer para Listas de Contactos
"""
from typing import Dict, Any, Optional
from app.dal.contact_lists_dal import ContactListsDAL


class ContactListsBLL:
    """BLL para gestión de listas de contactos"""
    
    def __init__(self):
        self.dal = ContactListsDAL()
    
    async def get_contact_lists(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene todas las listas"""
        return await self.dal.get_contact_lists(params)
    
    async def get_contact_list_by_id(self, list_id: str) -> Dict[str, Any]:
        """Obtiene una lista específica"""
        return await self.dal.get_contact_list_by_id(list_id)
    
    async def create_contact_list(self, list_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea una nueva lista"""
        return await self.dal.create_contact_list(list_data)
    
    async def update_contact_list(self, list_id: str, list_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza una lista"""
        return await self.dal.update_contact_list(list_id, list_data)
    
    async def archive_contact_list(self, list_id: str) -> Dict[str, Any]:
        """Archiva una lista"""
        return await self.dal.archive_contact_list(list_id)
    
    async def restore_contact_list(self, list_id: str) -> Dict[str, Any]:
        """Restaura una lista"""
        return await self.dal.restore_contact_list(list_id)
    
    async def get_contacts_from_list(self, list_id: str) -> Dict[str, Any]:
        """Obtiene contactos de una lista"""
        return await self.dal.get_contacts_from_list(list_id)
    
    async def add_contacts_to_list(self, list_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """Añade contactos a la lista"""
        return await self.dal.add_contacts_to_list(list_id, contacts_data)
    
    async def remove_contacts_from_list(self, list_id: str, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """Elimina contactos de la lista"""
        return await self.dal.remove_contacts_from_list(list_id, contacts_data)
