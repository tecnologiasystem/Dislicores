// Configuración de la API
const API_BASE_URL = '/api';

// Función para hacer peticiones a la API
async function apiRequest(endpoint) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('Error en la petición:', error);
        throw error;
    }
}

// Función para mostrar el contenedor de datos
function showDataContainer() {
    const container = document.getElementById('data-container');
    container.classList.add('active');
}

// Función para mostrar loading
function showLoading() {
    const container = document.getElementById('data-container');
    container.innerHTML = '<div class="loading">Cargando...</div>';
    showDataContainer();
}

// Función para mostrar error
function showError(message) {
    const container = document.getElementById('data-container');
    container.innerHTML = `<div class="error">Error: ${message}</div>`;
    showDataContainer();
}

// Función para crear tabla
function createTable(data, columns) {
    if (!data || data.length === 0) {
        return '<p>No hay datos disponibles</p>';
    }
    
    let html = '<table class="data-table"><thead><tr>';
    
    // Headers
    columns.forEach(col => {
        html += `<th>${col.label}</th>`;
    });
    html += '</tr></thead><tbody>';
    
    // Rows
    data.forEach(row => {
        html += '<tr>';
        columns.forEach(col => {
            const value = row[col.key] || '-';
            html += `<td>${value}</td>`;
        });
        html += '</tr>';
    });
    
    html += '</tbody></table>';
    return html;
}

// Cargar campañas
async function loadCampaigns() {
    showLoading();
    try {
        const campaigns = await apiRequest('/campaigns/');
        
        const columns = [
            { key: 'id', label: 'ID' },
            { key: 'name', label: 'Nombre' },
            { key: 'description', label: 'Descripción' },
            { key: 'status', label: 'Estado' },
            { key: 'created_at', label: 'Fecha Creación' }
        ];
        
        const container = document.getElementById('data-container');
        container.innerHTML = '<h3>Campañas Activas</h3>' + createTable(campaigns, columns);
    } catch (error) {
        showError('No se pudieron cargar las campañas');
    }
}

// Cargar contactos
async function loadContacts() {
    showLoading();
    try {
        const contacts = await apiRequest('/contacts/');
        
        const columns = [
            { key: 'id', label: 'ID' },
            { key: 'first_name', label: 'Nombre' },
            { key: 'last_name', label: 'Apellido' },
            { key: 'phone', label: 'Teléfono' },
            { key: 'email', label: 'Email' },
            { key: 'status', label: 'Estado' }
        ];
        
        const container = document.getElementById('data-container');
        container.innerHTML = '<h3>Lista de Contactos</h3>' + createTable(contacts, columns);
    } catch (error) {
        showError('No se pudieron cargar los contactos');
    }
}

// Cargar llamadas
async function loadCalls() {
    showLoading();
    try {
        const calls = await apiRequest('/calls/');
        
        const columns = [
            { key: 'id', label: 'ID' },
            { key: 'contact_id', label: 'ID Contacto' },
            { key: 'campaign_id', label: 'ID Campaña' },
            { key: 'status', label: 'Estado' },
            { key: 'duration', label: 'Duración (s)' },
            { key: 'created_at', label: 'Fecha' }
        ];
        
        const container = document.getElementById('data-container');
        container.innerHTML = '<h3>Historial de Llamadas</h3>' + createTable(calls, columns);
    } catch (error) {
        showError('No se pudieron cargar las llamadas');
    }
}

// Routing simple para SPA
function handleRoute() {
    const path = window.location.pathname;
    
    if (path === '/campaigns') {
        loadCampaigns();
    } else if (path === '/contacts') {
        loadContacts();
    } else if (path === '/calls') {
        loadCalls();
    }
}

// Event listeners
document.addEventListener('DOMContentLoaded', () => {
    handleRoute();
    
    // Interceptar clicks en los enlaces de navegación
    document.querySelectorAll('nav a:not([target])').forEach(link => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');
            if (href.startsWith('/') && !href.startsWith('/docs')) {
                e.preventDefault();
                window.history.pushState({}, '', href);
                handleRoute();
            }
        });
    });
});

// Manejar navegación del navegador
window.addEventListener('popstate', handleRoute);
