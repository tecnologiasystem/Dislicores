"""
Business Logic Layer para Contactos (Contacts)
"""
from typing import Dict, Any, Optional
from app.dal.contacts_dal import ContactsDAL


class ContactsBLL:
    """BLL para gestión de contactos"""
    
    def __init__(self):
        self.dal = ContactsDAL()
    
    async def get_contacts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene todos los contactos con filtros opcionales"""
        return await self.dal.get_contacts(params)
    
    async def get_contact_by_id(self, contact_id: str) -> Dict[str, Any]:
        """Obtiene un contacto específico"""
        return await self.dal.get_contact_by_id(contact_id)
    
    async def create_contact(self, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un nuevo contacto
        TODO: Validaciones de email, teléfono, etc.
        """
        return await self.dal.create_contact(contact_data)
    
    async def update_contact(self, contact_id: str, contact_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un contacto"""
        return await self.dal.update_contact(contact_id, contact_data)
    
    async def bulk_add_contacts(self, contacts_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea múltiples contactos"""
        return await self.dal.bulk_add_contacts(contacts_data)
    
    async def archive_contact(self, contact_id: str) -> Dict[str, Any]:
        """Archiva un contacto"""
        return await self.dal.archive_contact(contact_id)
    
    async def get_variable_fields(self) -> Dict[str, Any]:
        """Obtiene campos variables disponibles"""
        return await self.dal.get_variable_fields()
