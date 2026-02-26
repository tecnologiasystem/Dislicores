"""
Business Logic Layer para Scripts
"""
from typing import Dict, Any, Optional
from app.dal.scripts_dal import ScriptsDAL


class ScriptsBLL:
    """BLL para gestión de scripts"""
    
    def __init__(self):
        self.dal = ScriptsDAL()
    
    async def get_scripts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene todos los scripts"""
        return await self.dal.get_scripts(params)
    
    async def get_script_by_id(self, script_id: str) -> Dict[str, Any]:
        """Obtiene un script específico"""
        return await self.dal.get_script_by_id(script_id)
    
    # Phone Scripts
    async def create_phone_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un script de teléfono"""
        return await self.dal.create_phone_script(script_data)
    
    async def update_phone_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un script de teléfono"""
        return await self.dal.update_phone_script(script_id, script_data)
    
    async def get_phone_script_use_cases(self, script_id: str) -> Dict[str, Any]:
        """Obtiene casos de uso del script"""
        return await self.dal.get_phone_script_use_cases(script_id)
    
    async def update_phone_script_use_cases(self, script_id: str, use_cases_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza casos de uso"""
        return await self.dal.update_phone_script_use_cases(script_id, use_cases_data)
    
    # Blaster Scripts
    async def create_blaster_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un script blaster"""
        return await self.dal.create_blaster_script(script_data)
    
    async def update_blaster_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un script blaster"""
        return await self.dal.update_blaster_script(script_id, script_data)
    
    # Email Scripts
    async def create_email_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un script de email"""
        return await self.dal.create_email_script(script_data)
    
    async def update_email_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un script de email"""
        return await self.dal.update_email_script(script_id, script_data)
    
    # Text Scripts
    async def get_text_scripts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene scripts de texto"""
        return await self.dal.get_text_scripts(params)
    
    async def get_text_script_by_id(self, script_id: str) -> Dict[str, Any]:
        """Obtiene un script de texto específico"""
        return await self.dal.get_text_script_by_id(script_id)
    
    async def create_text_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un script de texto"""
        return await self.dal.create_text_script(script_data)
    
    async def update_text_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un script de texto"""
        return await self.dal.update_text_script(script_id, script_data)
    
    # Archive/Restore
    async def archive_script(self, script_id: str) -> Dict[str, Any]:
        """Archiva un script"""
        return await self.dal.archive_script(script_id)
    
    async def restore_script(self, script_id: str) -> Dict[str, Any]:
        """Restaura un script"""
        return await self.dal.restore_script(script_id)
