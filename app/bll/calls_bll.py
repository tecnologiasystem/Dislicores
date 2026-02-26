"""
Business Logic Layer para Llamadas (Calls)
Lógica de negocio intermedia entre API y DAL
"""
from typing import Dict, Any
from app.dal.calls_dal import CallsDAL


class CallsBLL:
    """BLL para gestión de llamadas"""
    
    def __init__(self):
        self.dal = CallsDAL()
    
    async def start_call(self, call_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inicia una llamada individual
        Aquí se puede agregar validaciones, transformaciones, etc.
        """
        # TODO: Aquí puedes agregar lógica de negocio personalizada
        # Por ejemplo: validaciones, logs, transformaciones de datos
        
        return await self.dal.start_call(call_data)
    
    async def bulk_start_calls(self, calls_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inicia múltiples llamadas
        """
        # TODO: Validaciones de bulk, límites, etc.
        
        return await self.dal.bulk_start_calls(calls_data)
