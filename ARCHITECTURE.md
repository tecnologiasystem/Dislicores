# Arquitectura del Sistema - Gateway API

## Flujo de Datos (3 Capas)

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENTE                                  │
│  (Tu aplicación, Postman, cURL, Frontend, etc.)                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Request
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CAPA API (FastAPI)                            │
│  Archivos: app/api/*.py                                          │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   calls.py   │  │ campaigns.py │  │  contacts.py │ ...     │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  Responsabilidades:                                              │
│  • Recibir peticiones HTTP                                      │
│  • Validar datos (Pydantic)                                     │
│  • Manejar errores HTTP                                         │
│  • Delegar al BLL                                               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ Python Call
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│               CAPA BLL (Business Logic Layer)                    │
│  Archivos: app/bll/*.py                                          │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  calls_bll   │  │campaigns_bll │  │ contacts_bll │ ...     │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  Responsabilidades (FUTURAS):                                    │
│  • Validaciones de negocio                                      │
│  • Transformaciones de datos                                    │
│  • Cache                                                        │
│  • Logging y auditoría                                          │
│  • Reglas de negocio personalizadas                            │
│                                                                  │
│  NOTA: Actualmente solo pasa datos al DAL                      │
│        ¡Aquí es donde agregarás TU lógica!                     │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ Python Call
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                CAPA DAL (Data Access Layer)                      │
│  Archivos: app/dal/*.py                                          │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  calls_dal   │  │campaigns_dal │  │ contacts_dal │ ...     │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  ┌────────────────────────────────────────────────┐            │
│  │   external_api_client.py (Cliente HTTP Base)   │            │
│  │   • Autenticación (X-API-Key)                  │            │
│  │   • Métodos: GET, POST, PUT, DELETE, PATCH     │            │
│  │   • Manejo de errores HTTP                     │            │
│  └────────────────────────────────────────────────┘            │
│                                                                  │
│  Responsabilidades:                                              │
│  • Comunicación con API externa                                 │
│  • Autenticación                                                │
│  • Construcción de URLs                                         │
│  • Serialización de datos                                       │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Request (con API Key)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    API EXTERNA (Tercero)                         │
│                    https://api.gail.ai                           │
│                                                                  │
│  OpenAPI Spec: JSON API GAIL.json                               │
│                                                                  │
│  Endpoints disponibles:                                          │
│  • /v1/calls                                                    │
│  • /v1/campaigns                                                │
│  • /v1/contacts                                                 │
│  • /v1/contact_lists                                            │
│  • /v1/scripts                                                  │
│  • ... y más                                                    │
└─────────────────────────────────────────────────────────────────┘
```

## Ejemplo de Flujo Completo

### Crear un Contacto

```
1. Cliente hace request:
   POST http://localhost:8000/v1/contacts
   Body: { "firstName": "Juan", "lastName": "Pérez", ... }

2. API Layer (contacts.py):
   • Valida datos con Pydantic (ContactRequest)
   • Llama a ContactsBLL.create_contact()

3. BLL Layer (contacts_bll.py):
   • [AQUÍ PUEDES AGREGAR LÓGICA]
   • Llama a ContactsDAL.create_contact()

4. DAL Layer (contacts_dal.py):
   • Usa ExternalAPIClient
   • Hace POST a https://api.gail.ai/v1/contacts
   • Incluye X-API-Key en headers
   • Retorna respuesta

5. Respuesta se devuelve al cliente
```

## Configuración

### Variables de Entorno (.env)
```env
EXTERNAL_API_URL=https://api.gail.ai    # URL base del tercero
EXTERNAL_API_KEY=tu_api_key              # API Key del tercero
DEBUG=True                                # Modo debug
```

## Archivos Principales

```
main.py                    → Aplicación FastAPI principal
app/
  config.py                → Configuración (lee .env)
  api/
    models.py              → Modelos Pydantic (validación)
    calls.py               → Router de llamadas
    campaigns.py           → Router de campañas
    contacts.py            → Router de contactos
    contact_lists.py       → Router de listas
    scripts.py             → Router de scripts
  bll/
    *_bll.py              → Lógica de negocio (TU CÓDIGO AQUÍ)
  dal/
    external_api_client.py → Cliente HTTP base
    *_dal.py              → Acceso a API externa
```

## Ventajas de esta Arquitectura

✅ **Separación de responsabilidades**
   - Cada capa tiene un propósito claro

✅ **Escalable**
   - Fácil agregar nueva lógica en BLL
   - No afecta otras capas

✅ **Testeable**
   - Puedes mockear cada capa independientemente

✅ **Mantenible**
   - Código organizado y limpio
   - Fácil de entender para nuevos desarrolladores

✅ **Flexible**
   - Si cambia la API del tercero, solo tocas DAL
   - Si cambian requisitos de negocio, solo tocas BLL

## Cómo Agregar Funcionalidad

### Ejemplo: Validar email duplicado antes de crear contacto

En `app/bll/contacts_bll.py`:

```python
async def create_contact(self, contact_data: Dict[str, Any]) -> Dict[str, Any]:
    # 1. Validar que el email no exista
    emails = contact_data.get("emails", [])
    if emails:
        existing = await self.dal.get_contacts({"search": emails[0]})
        if existing.get("total", 0) > 0:
            raise ValueError(f"Email {emails[0]} ya existe")
    
    # 2. Agregar timestamp
    if "additionalData" not in contact_data:
        contact_data["additionalData"] = {}
    contact_data["additionalData"]["created_at"] = datetime.now().isoformat()
    
    # 3. Llamar al DAL
    return await self.dal.create_contact(contact_data)
```

¡No necesitas tocar API ni DAL!
