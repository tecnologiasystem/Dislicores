"""
Personalización de la documentación de la API
"""

# HTML personalizado para Swagger UI
custom_swagger_ui_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Dislicores API - Documentación</title>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" type="text/css" href="https://unpkg.com/swagger-ui-dist@5.9.0/swagger-ui.css">
    <style>
        body {
            margin: 0;
            padding: 0;
        }
        .topbar {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            border-bottom: 3px solid #5a67d8;
        }
        .topbar-wrapper img {
            content: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="white"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>');
        }
        .swagger-ui .info {
            margin: 50px 0;
        }
        .swagger-ui .info .title {
            font-size: 2.5em;
            color: #667eea;
            font-weight: 700;
        }
        .swagger-ui .info .description {
            font-size: 1.1em;
            line-height: 1.6;
        }
        .swagger-ui .scheme-container {
            background: #f7fafc;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .swagger-ui .opblock {
            border-radius: 8px;
            margin: 15px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .swagger-ui .opblock.opblock-get .opblock-summary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        .swagger-ui .opblock.opblock-post .opblock-summary {
            background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
        }
        .swagger-ui .opblock.opblock-put .opblock-summary {
            background: linear-gradient(135deg, #ed8936 0%, #dd6b20 100%);
        }
        .swagger-ui .opblock.opblock-delete .opblock-summary {
            background: linear-gradient(135deg, #f56565 0%, #e53e3e 100%);
        }
        .swagger-ui .opblock-tag {
            font-size: 1.5em;
            font-weight: 600;
            padding: 15px 0;
            border-bottom: 2px solid #e2e8f0;
            margin: 30px 0 15px 0;
        }
        .swagger-ui .btn.execute {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            font-weight: 600;
        }
        .swagger-ui .btn.execute:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        }
        .swagger-ui .model-title {
            color: #667eea;
            font-weight: 600;
        }
        /* Animación suave */
        .swagger-ui .opblock {
            transition: all 0.3s ease;
        }
        .swagger-ui .opblock:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
    </style>
</head>
<body>
    <div id="swagger-ui"></div>
    <script src="https://unpkg.com/swagger-ui-dist@5.9.0/swagger-ui-bundle.js"></script>
    <script src="https://unpkg.com/swagger-ui-dist@5.9.0/swagger-ui-standalone-preset.js"></script>
    <script>
        window.onload = function() {
            window.ui = SwaggerUIBundle({
                url: '/openapi.json',
                dom_id: '#swagger-ui',
                deepLinking: true,
                presets: [
                    SwaggerUIBundle.presets.apis,
                    SwaggerUIStandalonePreset
                ],
                plugins: [
                    SwaggerUIBundle.plugins.DownloadUrl
                ],
                layout: "StandaloneLayout",
                defaultModelsExpandDepth: 1,
                defaultModelExpandDepth: 1,
                docExpansion: "list",
                filter: true,
                showExtensions: true,
                showCommonExtensions: true,
                syntaxHighlight: {
                    activate: true,
                    theme: "monokai"
                }
            });
        }
    </script>
</body>
</html>
"""

# HTML personalizado para ReDoc
custom_redoc_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Dislicores API - Documentación</title>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: 'Inter', sans-serif;
        }
    </style>
</head>
<body>
    <redoc spec-url='/openapi.json'></redoc>
    <script src="https://cdn.redoc.ly/redoc/latest/bundles/redoc.standalone.js"></script>
    <script>
        Redoc.init('/openapi.json', {
            scrollYOffset: 50,
            hideDownloadButton: false,
            theme: {
                colors: {
                    primary: {
                        main: '#667eea'
                    },
                    success: {
                        main: '#48bb78'
                    },
                    warning: {
                        main: '#ed8936'
                    },
                    error: {
                        main: '#f56565'
                    },
                    text: {
                        primary: '#2d3748',
                        secondary: '#718096'
                    },
                    border: {
                        dark: '#e2e8f0',
                        light: '#f7fafc'
                    }
                },
                typography: {
                    fontSize: '16px',
                    fontFamily: '"Inter", sans-serif',
                    headings: {
                        fontFamily: '"Inter", sans-serif',
                        fontWeight: '600'
                    },
                    code: {
                        fontSize: '14px',
                        fontFamily: '"Monaco", "Courier New", monospace',
                        backgroundColor: '#f7fafc'
                    }
                },
                sidebar: {
                    backgroundColor: '#f7fafc',
                    textColor: '#2d3748',
                    activeTextColor: '#667eea',
                    groupItems: {
                        activeBackgroundColor: '#e6fffa',
                        activeTextColor: '#667eea',
                        textTransform: 'none'
                    },
                    level1Items: {
                        activeBackgroundColor: '#e6fffa',
                        activeTextColor: '#667eea',
                        textTransform: 'none'
                    }
                },
                rightPanel: {
                    backgroundColor: '#1a202c',
                    textColor: '#fff'
                }
            },
            expandResponses: '200,201',
            jsonSampleExpandLevel: 2,
            hideSingleRequestSampleTab: true,
            menuToggle: true,
            nativeScrollbars: false,
            pathInMiddlePanel: false,
            requiredPropsFirst: true,
            sortPropsAlphabetically: false,
            expandDefaultServerVariables: true,
            maxDisplayedEnumValues: 3
        }, document.getElementById('redoc-container'));
    </script>
</body>
</html>
"""
