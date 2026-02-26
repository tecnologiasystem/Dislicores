"""
Data Access Layer para Scripts
"""
from typing import Dict, Any, Optional
from app.dal.external_api_client import ExternalAPIClient


class ScriptsDAL:
    """DAL para operaciones de scripts"""
    
    def __init__(self):
        self.client = ExternalAPIClient()
    
    async def get_scripts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene todos los scripts
        Endpoint: GET /v1/scripts
        """
        return await self.client.get("/v1/scripts", params=params)
    
    async def get_script_by_id(self, script_id: str) -> Dict[str, Any]:
        """
        Obtiene un script por ID
        Endpoint: GET /v1/scripts/{scriptId}
        """
        return await self.client.get(f"/v1/scripts/{script_id}")
    
    # --- Phone Scripts ---
    async def create_phone_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un script de teléfono
        Endpoint: POST /v1/scripts/phone
        """
        return await self.client.post("/v1/scripts/phone", script_data)
    
    async def update_phone_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un script de teléfono
        Endpoint: PUT /v1/scripts/phone/{scriptId}
        """
        return await self.client.put(f"/v1/scripts/phone/{script_id}", script_data)
    
    async def get_phone_script_use_cases(self, script_id: str) -> Dict[str, Any]:
        """
        Obtiene los casos de uso de un script de teléfono
        Endpoint: GET /v1/scripts/phone/{scriptId}/use_cases
        """
        return await self.client.get(f"/v1/scripts/phone/{script_id}/use_cases")
    
    async def update_phone_script_use_cases(self, script_id: str, use_cases_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza los casos de uso de un script de teléfono
        Endpoint: PUT /v1/scripts/phone/{scriptId}/use_cases
        """
        return await self.client.put(f"/v1/scripts/phone/{script_id}/use_cases", use_cases_data)
    
    # --- Blaster Scripts ---
    async def create_blaster_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un script blaster
        Endpoint: POST /v1/scripts/blaster
        """
        return await self.client.post("/v1/scripts/blaster", script_data)
    
    async def update_blaster_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un script blaster
        Endpoint: PUT /v1/scripts/blaster/{scriptId}
        """
        return await self.client.put(f"/v1/scripts/blaster/{script_id}", script_data)
    
    # --- Email Scripts ---
    async def create_email_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un script de email
        Endpoint: POST /v1/scripts/email
        """
        return await self.client.post("/v1/scripts/email", script_data)
    
    async def update_email_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un script de email
        Endpoint: PUT /v1/scripts/email/{scriptId}
        """
        return await self.client.put(f"/v1/scripts/email/{script_id}", script_data)
    
    # --- Text Scripts ---
    async def get_text_scripts(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Obtiene scripts de texto
        Endpoint: GET /v1/scripts/text
        """
        return await self.client.get("/v1/scripts/text", params=params)
    
    async def get_text_script_by_id(self, script_id: str) -> Dict[str, Any]:
        """
        Obtiene un script de texto por ID
        Endpoint: GET /v1/scripts/text/{scriptId}
        """
        return await self.client.get(f"/v1/scripts/text/{script_id}")
    
    async def create_text_script(self, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un script de texto
        Endpoint: POST /v1/scripts/text
        """
        return await self.client.post("/v1/scripts/text", script_data)
    
    async def update_text_script(self, script_id: str, script_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un script de texto
        Endpoint: PUT /v1/scripts/text/{scriptId}
        """
        return await self.client.put(f"/v1/scripts/text/{script_id}", script_data)
    
    # --- Archive/Restore ---
    async def archive_script(self, script_id: str) -> Dict[str, Any]:
        """
        Archiva un script
        Endpoint: POST /v1/scripts/{scriptId}/archive
        """
        return await self.client.post(f"/v1/scripts/{script_id}/archive", {})
    
    async def restore_script(self, script_id: str) -> Dict[str, Any]:
        """
        Restaura un script archivado
        Endpoint: POST /v1/scripts/{scriptId}/restore
        """
        return await self.client.post(f"/v1/scripts/{script_id}/restore", {})
