# Script para configurar IIS con el sitio Dislicores
# Ejecutar como Administrador: Click derecho -> Ejecutar con PowerShell como Administrador

$SourcePath = "C:\Users\j.castillo\Documents\Dislicores"
$DestPath = "C:\inetpub\Dislicores"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Configurando Dislicores en IIS" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar que se está ejecutando como administrador
$currentPrincipal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
$isAdmin = $currentPrincipal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "ERROR: Este script debe ejecutarse como Administrador" -ForegroundColor Red
    Write-Host "Click derecho en el archivo -> 'Ejecutar con PowerShell'" -ForegroundColor Yellow
    Write-Host "O desde PowerShell como Admin: .\setup-iis.ps1" -ForegroundColor Yellow
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host "[1/5] Creando estructura de carpetas..." -ForegroundColor Green
New-Item -Path "$DestPath\css" -ItemType Directory -Force | Out-Null
New-Item -Path "$DestPath\js" -ItemType Directory -Force | Out-Null
Write-Host "      Carpetas creadas: css, js" -ForegroundColor Gray

Write-Host "[2/5] Copiando archivos del frontend..." -ForegroundColor Green
Copy-Item -Path "$SourcePath\frontend\index.html" -Destination "$DestPath\" -Force
Copy-Item -Path "$SourcePath\frontend\css\styles.css" -Destination "$DestPath\css\" -Force
Copy-Item -Path "$SourcePath\frontend\js\app.js" -Destination "$DestPath\js\" -Force
Write-Host "      index.html, styles.css, app.js copiados" -ForegroundColor Gray

Write-Host "[3/5] Copiando web.config..." -ForegroundColor Green
Copy-Item -Path "$SourcePath\web.config" -Destination "$DestPath\" -Force
Write-Host "      web.config copiado" -ForegroundColor Gray

Write-Host "[4/5] Verificando Application Request Routing..." -ForegroundColor Green
Import-Module WebAdministration -ErrorAction SilentlyContinue

# Verificar si ARR está instalado
$arrInstalled = Get-WebConfigurationProperty -pspath 'MACHINE/WEBROOT/APPHOST' -filter "system.webServer/proxy" -name "enabled" -ErrorAction SilentlyContinue

if ($arrInstalled -eq $null) {
    Write-Host "      ADVERTENCIA: Application Request Routing (ARR) no está instalado o configurado" -ForegroundColor Yellow
    Write-Host "      Debes habilitar el proxy en IIS Manager:" -ForegroundColor Yellow
    Write-Host "      1. Abrir IIS Manager" -ForegroundColor Yellow
    Write-Host "      2. Seleccionar el servidor (nivel superior)" -ForegroundColor Yellow
    Write-Host "      3. Doble click en 'Application Request Routing Cache'" -ForegroundColor Yellow
    Write-Host "      4. Click en 'Server Proxy Settings' (panel derecho)" -ForegroundColor Yellow
    Write-Host "      5. Marcar 'Enable proxy' y hacer click en 'Apply'" -ForegroundColor Yellow
} else {
    # Intentar habilitar el proxy
    try {
        Set-WebConfigurationProperty -pspath 'MACHINE/WEBROOT/APPHOST' -filter "system.webServer/proxy" -name "enabled" -value "True"
        Write-Host "      Proxy habilitado en ARR" -ForegroundColor Gray
    } catch {
        Write-Host "      No se pudo habilitar automáticamente. Habilítalo manualmente en IIS Manager." -ForegroundColor Yellow
    }
}

Write-Host "[5/5] Configurando permisos..." -ForegroundColor Green
# Dar permisos al usuario IIS
$acl = Get-Acl $DestPath
$accessRule = New-Object System.Security.AccessControl.FileSystemAccessRule("IIS_IUSRS","ReadAndExecute","ContainerInherit,ObjectInherit","None","Allow")
$acl.SetAccessRule($accessRule)
$accessRule2 = New-Object System.Security.AccessControl.FileSystemAccessRule("IUSR","ReadAndExecute","ContainerInherit,ObjectInherit","None","Allow")
$acl.SetAccessRule($accessRule2)
Set-Acl $DestPath $acl
Write-Host "      Permisos configurados para IIS_IUSRS y IUSR" -ForegroundColor Gray

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "CONFIGURACIÓN COMPLETADA" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Archivos copiados a: $DestPath" -ForegroundColor White
Write-Host ""
Write-Host "SIGUIENTE PASO: Configurar el sitio en IIS Manager" -ForegroundColor Yellow
Write-Host "1. Abrir IIS Manager" -ForegroundColor White
Write-Host "2. Expandir 'Sites' -> Click derecho -> 'Add Website'" -ForegroundColor White
Write-Host "3. Configurar:" -ForegroundColor White
Write-Host "   - Site name: Dislicores" -ForegroundColor Gray
Write-Host "   - Physical path: C:\inetpub\Dislicores" -ForegroundColor Gray
Write-Host "   - Binding: http, Port: 80, Host: dislicores.systemgroupglobal.com" -ForegroundColor Gray
Write-Host "4. Iniciar el backend FastAPI:" -ForegroundColor White
Write-Host "   cd C:\Users\j.castillo\Documents\Dislicores" -ForegroundColor Gray
Write-Host "   python main.py" -ForegroundColor Gray
Write-Host ""
Write-Host "Para verificar:" -ForegroundColor Yellow
Write-Host "- Backend: http://localhost:8000/docs" -ForegroundColor Gray
Write-Host "- Frontend: http://dislicores.systemgroupglobal.com" -ForegroundColor Gray
Write-Host ""

Read-Host "Presiona Enter para salir"
