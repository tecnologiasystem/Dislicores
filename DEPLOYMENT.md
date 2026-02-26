# Guía de Deployment - Reverse Proxy para Dislicores API

## Arquitectura

Este proyecto utiliza un **reverse proxy** para exponer el frontend públicamente mientras mantiene el backend API protegido. Las peticiones a la API se enrutan a través del proxy sin exponer directamente el backend.

```
Internet → dislicores.systemgroupglobal.com → Web Server (IIS/Nginx) → Backend (FastAPI:8000)
                                               ↓
                                          Frontend (HTML/CSS/JS)
```

## Opción 1: Deployment con IIS (Windows Server)

### Requisitos Previos
- Windows Server con IIS instalado
- URL Rewrite Module para IIS
- Application Request Routing (ARR) para IIS
- Python 3.9+ instalado

### Paso 1: Instalar Módulos de IIS

1. Descargar e instalar [URL Rewrite Module](https://www.iis.net/downloads/microsoft/url-rewrite)
2. Descargar e instalar [Application Request Routing](https://www.iis.net/downloads/microsoft/application-request-routing)

### Paso 2: Configurar ARR

1. Abrir IIS Manager
2. Seleccionar el servidor en el panel izquierdo
3. Doble click en "Application Request Routing Cache"
4. Click en "Server Proxy Settings" en el panel derecho
5. Marcar "Enable proxy"
6. Click "Apply"

### Paso 3: Desplegar el Backend

```powershell
# Navegar al directorio del proyecto
cd C:\Users\j.castillo\Documents\Dislicores

# Instalar dependencias
pip install -r requirements.txt

# Crear un servicio de Windows para el backend (opcional pero recomendado)
# O usar un script de inicio automático

# Iniciar el backend en el puerto 8000
python main.py
```

**Recomendación:** Usar NSSM (Non-Sucking Service Manager) para crear un servicio de Windows:

```powershell
# Descargar NSSM desde https://nssm.cc/download
nssm install DislicoresAPI "C:\Path\To\Python\python.exe" "C:\Users\j.castillo\Documents\Dislicores\main.py"
nssm start DislicoresAPI
```

### Paso 4: Configurar el Sitio Web en IIS

1. Abrir IIS Manager
2. Expandir "Sites" en el panel izquierdo
3. Click derecho → "Add Website"
4. Configurar:
   - **Site name:** Dislicores
   - **Physical path:** `C:\Users\j.castillo\Documents\Dislicores\frontend`
   - **Binding:**
     - Type: https
     - Port: 443
     - Host name: dislicores.systemgroupglobal.com
     - SSL certificate: (seleccionar certificado SSL)

5. Copiar el archivo `web.config` a la raíz del sitio web:
   ```powershell
   Copy-Item web.config -Destination frontend\
   ```

### Paso 5: Configurar DNS

Agregar un registro DNS A o CNAME que apunte a tu servidor:
```
dislicores.systemgroupglobal.com → [IP del servidor]
```

### Paso 6: Verificar

1. Verificar que el backend esté corriendo: http://localhost:8000/docs
2. Acceder al sitio: https://dislicores.systemgroupglobal.com
3. Verificar que las peticiones a `/api/` se redirijan correctamente al backend

---

## Opción 2: Deployment con Nginx (Linux)

### Requisitos Previos
- Ubuntu/Debian Linux Server
- Nginx instalado
- Python 3.9+ instalado
- Certbot para certificados SSL (Let's Encrypt)

### Paso 1: Instalar Dependencias

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Nginx
sudo apt install nginx -y

# Instalar Python y pip
sudo apt install python3 python3-pip python3-venv -y

# Instalar Certbot
sudo apt install certbot python3-certbot-nginx -y
```

### Paso 2: Configurar el Backend

```bash
# Crear directorio para la aplicación
sudo mkdir -p /var/www/dislicores

# Copiar archivos del proyecto
sudo cp -r /path/to/project/* /var/www/dislicores/

# Crear entorno virtual
cd /var/www/dislicores
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 3: Crear Servicio Systemd para el Backend

Crear archivo `/etc/systemd/system/dislicores.service`:

```ini
[Unit]
Description=Dislicores FastAPI Backend
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/dislicores
Environment="PATH=/var/www/dislicores/venv/bin"
ExecStart=/var/www/dislicores/venv/bin/python main.py

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Iniciar el servicio:

```bash
sudo systemctl daemon-reload
sudo systemctl enable dislicores
sudo systemctl start dislicores
sudo systemctl status dislicores
```

### Paso 4: Configurar Nginx

```bash
# Copiar configuración de Nginx
sudo cp nginx.conf /etc/nginx/sites-available/dislicores

# Actualizar la ruta del root en el archivo
sudo nano /etc/nginx/sites-available/dislicores
# Cambiar: root /var/www/dislicores/frontend;

# Crear symlink
sudo ln -s /etc/nginx/sites-available/dislicores /etc/nginx/sites-enabled/

# Probar configuración
sudo nginx -t

# Reiniciar Nginx
sudo systemctl restart nginx
```

### Paso 5: Obtener Certificado SSL

```bash
# Obtener certificado SSL con Let's Encrypt
sudo certbot --nginx -d dislicores.systemgroupglobal.com

# Certbot configurará automáticamente Nginx con SSL
```

### Paso 6: Configurar Firewall

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
```

### Paso 7: Verificar

```bash
# Verificar backend
curl http://localhost:8000/docs

# Verificar Nginx
curl https://dislicores.systemgroupglobal.com
```

---

## Estructura de Archivos

```
Dislicores/
├── frontend/
│   ├── index.html          # Página principal
│   ├── css/
│   │   └── styles.css      # Estilos
│   └── js/
│       └── app.js          # Lógica del frontend
├── app/                     # Código del backend
├── web.config              # Configuración IIS
├── nginx.conf              # Configuración Nginx
├── main.py                 # Entry point del backend
└── requirements.txt        # Dependencias Python
```

## Configuración de CORS en el Backend

Asegúrate de que `main.py` tenga configurado CORS correctamente:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://dislicores.systemgroupglobal.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Rutas del Reverse Proxy

| Ruta Frontend | Destino Backend | Descripción |
|--------------|-----------------|-------------|
| `/api/*` | `http://localhost:8000/api/*` | Todas las peticiones API |
| `/docs` | `http://localhost:8000/docs` | Documentación Swagger |
| `/openapi.json` | `http://localhost:8000/openapi.json` | Especificación OpenAPI |
| `/*` | `frontend/index.html` | Archivos estáticos y SPA routing |

## Monitoreo y Logs

### IIS
- Logs de IIS: `C:\inetpub\logs\LogFiles`
- Logs del backend: Configurar en `main.py` o usar el output del servicio

### Nginx
- Logs de acceso: `/var/log/nginx/dislicores_access.log`
- Logs de error: `/var/log/nginx/dislicores_error.log`
- Logs del backend: `sudo journalctl -u dislicores -f`

## Troubleshooting

### Problema: 502 Bad Gateway

**Solución:** Verificar que el backend esté corriendo en el puerto 8000:
```bash
# Windows
netstat -ano | findstr :8000

# Linux
sudo netstat -tulpn | grep :8000
```

### Problema: CORS errors

**Solución:** Verificar que el dominio esté en la lista de `allow_origins` en el middleware de CORS del backend.

### Problema: 404 en rutas del SPA

**Solución:** Verificar que las reglas de rewrite estén configuradas correctamente en `web.config` o `nginx.conf` para redirigir todas las rutas no encontradas a `index.html`.

## Seguridad

1. **HTTPS Only:** Siempre usar HTTPS en producción
2. **Headers de Seguridad:** Ya configurados en `web.config` y `nginx.conf`
3. **Rate Limiting:** Considerar implementar rate limiting en el backend
4. **Firewall:** Solo exponer puertos 80 y 443; puerto 8000 debe ser interno
5. **Variables de Entorno:** No hardcodear credenciales, usar variables de entorno
6. **Actualizaciones:** Mantener actualizado Python, dependencias, y el servidor web

## Mantenimiento

### Actualizar Backend

```bash
# Detener servicio
# Windows: nssm stop DislicoresAPI
# Linux: sudo systemctl stop dislicores

# Actualizar código
git pull  # o copiar archivos nuevos

# Instalar nuevas dependencias
pip install -r requirements.txt

# Reiniciar servicio
# Windows: nssm start DislicoresAPI
# Linux: sudo systemctl start dislicores
```

### Actualizar Frontend

```bash
# Windows IIS
Copy-Item frontend\* -Destination C:\inetpub\wwwroot\dislicores\frontend\ -Recurse -Force

# Linux Nginx
sudo cp -r frontend/* /var/www/dislicores/frontend/
sudo systemctl reload nginx
```

## Backup

Realizar backup regular de:
- Base de datos (si existe)
- Archivos de configuración
- Certificados SSL
- Código fuente

## Contacto y Soporte

Para soporte técnico, contactar al equipo de System Group Global.
