# API de Comunicaciones Dislicores

API REST para gestión de comunicaciones con clientes (llamadas, campañas, contactos, scripts) de Dislicores.

## 📁 Estructura del Proyecto

```
nose/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuración general
│   ├── api/                   # Capa API (Endpoints)
│   │   ├── __init__.py
│   │   ├── models.py          # Modelos Pydantic
│   │   ├── calls.py           # Endpoints de llamadas
│   │   ├── campaigns.py       # Endpoints de campañas
│   │   ├── contacts.py        # Endpoints de contactos
│   │   ├── contact_lists.py   # Endpoints de listas
│   │   └── scripts.py         # Endpoints de scripts
│   ├── bll/                   # Capa BLL (Business Logic Layer)
│   │   ├── __init__.py
│   │   ├── calls_bll.py
│   │   ├── campaigns_bll.py
│   │   ├── contacts_bll.py
│   │   ├── contact_lists_bll.py
│   │   └── scripts_bll.py
│   └── dal/                   # Capa DAL (Data Access Layer)
│       ├── __init__.py
│       ├── external_api_client.py  # Cliente HTTP base
│       ├── calls_dal.py
│       ├── campaigns_dal.py
│       ├── contacts_dal.py
│       ├── contact_lists_dal.py
│       └── scripts_dal.py
├── main.py                    # Aplicación FastAPI
├── requirements.txt           # Dependencias
├── .env                       # Variables de entorno (configurado)
└── README.md
```

## 🏗️ Arquitectura de 3 Capas

### 1. **API Layer** (`app/api/`)
- Recibe las peticiones del cliente
- Valida datos usando modelos Pydantic
- Delega la lógica al BLL
- Maneja errores HTTP

### 2. **BLL - Business Logic Layer** (`app/bll/`)
- Capa intermedia para lógica de negocio
- **Aquí se puede agregar**:
  - Validaciones personalizadas
  - Transformaciones de datos
  - Reglas de negocio de Dislicores
  - Logging y auditoría
  - Cache
  - Etc.

### 3. **DAL - Data Access Layer** (`app/dal/`)
- Se comunica con la API de Lula
- Gestiona las peticiones HTTP
- Maneja autenticación (API Key)
- No contiene lógica de negocio

## 🚀 Instalación y Uso

1. **Clonar el repositorio**
```bash
cd "c:\Users\j.castillo\3D Objects\nose"
```

2. **Crear entorno virtual**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. **Instalar dependencias**
```powershell
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```powershell
cp .env.example .env
# Editar .env con tus credenciales
```

5. **Ejecutar la aplicación**
```powershell
python main.py
```

La API estará disponible en: `http://localhost:8000`

## 📚 Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔑 Configuración

Edita el archivo `.env`:

```env
EXTERNAL_API_URL=https://api.gail.ai
EXTERNAL_API_KEY=tu_api_key_del_tercero
DEBUG=True
```

## 📋 Endpoints Principales

### Calls (Llamadas)
- `POST /v1/calls` - Iniciar llamada
- `POST /v1/calls/bulk` - Llamadas en bulk

### Campaigns (Campañas)
- `GET /v1/campaigns` - Listar campañas
- `POST /v1/campaigns` - Crear campaña
- `GET /v1/campaigns/{id}` - Obtener campaña
- `PUT /v1/campaigns/{id}` - Actualizar campaña
- `POST /v1/campaigns/{id}/start` - Iniciar campaña
- `POST /v1/campaigns/{id}/stop` - Detener campaña
- ... y más

### Contacts (Contactos)
- `GET /v1/contacts` - Listar contactos
- `POST /v1/contacts` - Crear contacto
- `GET /v1/contacts/{id}` - Obtener contacto
- `PUT /v1/contacts/{id}` - Actualizar contacto
- ... y más

### Contact Lists (Listas de Contactos)
- `GET /v1/contact_lists` - Listar listas
- `POST /v1/contact_lists` - Crear lista
- `POST /v1/contact_lists/{id}/add` - Añadir contactos
- ... y más

### Scripts
- `GET /v1/scripts` - Listar scripts
- `POST /v1/scripts/phone` - Crear script telefónico
- `POST /v1/scripts/email` - Crear script email
- `POST /v1/scripts/text` - Crear script texto
- ... y más

## 🔧 Desarrollo Futuro

La capa **BLL** está preparada para agregar lógica de negocio como:

1. **Validaciones personalizadas**
   - Validar formatos de teléfono según país
   - Validar emails duplicados
   - Límites de llamadas por cliente

2. **Transformaciones**
   - Normalizar datos antes de enviar al tercero
   - Agregar campos personalizados

3. **Cache**
   - Cachear campañas activas
   - Cachear listas de contactos

4. **Logging & Auditoría**
   - Registrar todas las operaciones
   - Tracking de cambios

5. **Reglas de negocio**
   - Lógica específica del cliente
   - Integraciones con otros sistemas

## 📝 Ejemplo de Uso

```python
import httpx

# Obtener campañas
async with httpx.AsyncClient() as client:
    response = await client.get("http://localhost:8000/v1/campaigns")
    print(response.json())

# Crear un contacto
async with httpx.AsyncClient() as client:
    response = await client.post(
        "http://localhost:8000/v1/contacts",
        json={
            "firstName": "Juan",
            "lastName": "Pérez",
            "emails": ["juan@dislicores.com"],
            "phoneNumbers": [
                {"number": "+1234567890", "type": "mobile"}
            ]
        }
    )
    print(response.json())
```

## 🛠️ Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **Pydantic** - Validación de datos
- **HTTPX** - Cliente HTTP asíncrono
- **Uvicorn** - Servidor ASGI
- **API de Lula** - Backend de comunicaciones

## 👥 Para Dislicores

Esta API está diseñada específicamente para Dislicores. Cada capa tiene una responsabilidad clara:

- **API**: Interfaz REST para los clientes
- **BLL**: Lógica de negocio personalizada de Dislicores (expandible)
- **DAL**: Comunicación con API de Lula

---

**Proyecto**: API de Comunicaciones Dislicores  
**Versión**: 1.0.0  
**Backend**: Lula API (https://api.lula.com)
