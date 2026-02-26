# Guía de Inicio Rápido

## 1. Instalación

```powershell
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

## 2. Configuración

```powershell
# Copiar archivo de configuración
cp .env.example .env
```

Editar `.env` con tus credenciales:
```env
EXTERNAL_API_URL=https://api.gail.ai
EXTERNAL_API_KEY=tu_api_key_del_tercero
DEBUG=True
```

## 3. Ejecutar la API

```powershell
python main.py
```

La API estará disponible en: http://localhost:8000

## 4. Probar la API

### Opción 1: Swagger UI (Recomendado)
Abrir en el navegador: http://localhost:8000/docs

### Opción 2: Script de prueba
```powershell
python test_api.py
```

### Opción 3: cURL
```bash
# Health check
curl http://localhost:8000/health

# Obtener contactos
curl http://localhost:8000/v1/contacts

# Crear un contacto
curl -X POST http://localhost:8000/v1/contacts \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Juan",
    "lastName": "Pérez",
    "emails": ["juan@example.com"],
    "phoneNumbers": [{"number": "+1234567890", "type": "mobile"}]
  }'
```

## 5. Estructura de la Respuesta

Todas las respuestas vienen directamente de la API del tercero.

## 6. Agregar Lógica de Negocio

Para agregar tu propia lógica, edita los archivos BLL en `app/bll/`:

Ejemplo en `app/bll/contacts_bll.py`:
```python
async def create_contact(self, contact_data: Dict[str, Any]) -> Dict[str, Any]:
    # ✅ AQUÍ PUEDES AGREGAR TU LÓGICA
    
    # Ejemplo: Validar email duplicado
    if await self.email_existe(contact_data.get("emails", [])):
        raise ValueError("Email ya existe")
    
    # Ejemplo: Normalizar teléfono
    contact_data["phoneNumbers"] = self.normalizar_telefonos(
        contact_data.get("phoneNumbers", [])
    )
    
    # Ejemplo: Agregar metadata
    contact_data["additionalData"] = {
        "source": "mi_sistema",
        "created_at": datetime.now().isoformat()
    }
    
    # Llamar al DAL para enviar al tercero
    return await self.dal.create_contact(contact_data)
```

## 7. Endpoints Disponibles

### Calls
- `POST /v1/calls` - Iniciar llamada
- `POST /v1/calls/bulk` - Llamadas en bulk

### Campaigns  
- `GET /v1/campaigns` - Listar
- `POST /v1/campaigns` - Crear
- `GET /v1/campaigns/{id}` - Obtener
- `PUT /v1/campaigns/{id}` - Actualizar
- `POST /v1/campaigns/{id}/start` - Iniciar
- `POST /v1/campaigns/{id}/stop` - Detener

### Contacts
- `GET /v1/contacts` - Listar
- `POST /v1/contacts` - Crear
- `GET /v1/contacts/{id}` - Obtener
- `PUT /v1/contacts/{id}` - Actualizar
- `POST /v1/contacts/bulk_add` - Bulk add

### Contact Lists
- `GET /v1/contact_lists` - Listar
- `POST /v1/contact_lists` - Crear
- `GET /v1/contact_lists/{id}` - Obtener
- `POST /v1/contact_lists/{id}/add` - Añadir contactos

### Scripts
- `GET /v1/scripts` - Listar
- `POST /v1/scripts/phone` - Crear phone script
- `POST /v1/scripts/email` - Crear email script
- `POST /v1/scripts/text` - Crear text script

Ver documentación completa en: http://localhost:8000/docs
