"""
URL configuration for monumentproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.http import HttpResponse
from django.urls import include, path


def home(request):
    return HttpResponse(
        """
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0" />
            <title>Inicio - Monument Project</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    margin: 0;
                    padding: 2rem;
                    background: #f7f7f7;
                    color: #222;
                }
                .box {
                    max-width: 720px;
                    margin: 2rem auto;
                    padding: 1.5rem;
                    background: #fff;
                    border-radius: 10px;
                    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
                }
                h1 { margin-top: 0; }
                h2 {
                    margin-top: 1.3rem;
                    margin-bottom: 0.4rem;
                    font-size: 1.1rem;
                }
                ul {
                    padding-left: 1.2rem;
                    margin-top: 0.3rem;
                }
                li { margin-bottom: 0.35rem; }
                code {
                    background: #f0f0f0;
                    padding: 2px 6px;
                    border-radius: 6px;
                }
                a {
                    color: #0a58ca;
                    text-decoration: none;
                    font-weight: 600;
                }
                a:hover { text-decoration: underline; }
            </style>
        </head>
        <body>
            <div class="box">
                <h1>Monument Project</h1>

                <h2>Inicio rapido</h2>
                <ul>
                    <li><a href="/api/">API raiz (mapa de endpoints)</a></li>
                    <li><a href="/api/monuments">GET /api/monuments (publico)</a></li>
                    <li><a href="/api-auth/login/">Login navegador DRF</a></li>
                    <li><a href="/admin/">Panel de administracion</a></li>
                </ul>

                <h2>JWT</h2>
                <ul>
                    <li><a href="/api/register">POST /api/register</a></li>
                    <li><a href="/api/login">POST /api/login</a></li>
                    <li><a href="/api/refresh">POST /api/refresh</a></li>
                </ul>

                <p><code>POST</code>, <code>PUT</code> y <code>DELETE</code> de monuments requieren autenticacion.</p>
                <p>Header JWT: <code>Authorization: Bearer &lt;access_token&gt;</code></p>
            </div>
        </body>
        </html>
        """
    )


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/', include('monumentapp.urls')),
    path('api-auth/', include('rest_framework.urls')),
]
