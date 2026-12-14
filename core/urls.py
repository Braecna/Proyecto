"""
URL configuration for cursos project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path, include
#from cursos_app.views import inicio, login_view, pagina_no_encontrada
from django.contrib.auth import views as auth_views

from cursos_app import views

from drf_yasg import openapi
from drf_yasg.views import get_schema_view

vista_esquema = get_schema_view(
  openapi.Info(
    title='Documentación API "Cursos"',
    default_version='v1.0.0',
    description="API REST para gestionar cursos, categorías, encargados, inscripciones, clientes, idiomas y ubicaciones geográficas (países, regiones y provincias).",
    contact=openapi.Contact(name='Brandon Aedo Cerna', email='brandon.aedo@inacapmail.cl')
    ),
  public=True
)

urlpatterns = [

    path('', views.inicio, name='inicio'),

    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', views.registro, name='registro'),

    path('admin/', admin.site.urls),

        path("swagger/", vista_esquema.with_ui("swagger"), name="swagger"),
    path("redoc/", vista_esquema.with_ui("redoc"), name="redoc"),

    path('api/', include('cursos_app.urls')),
    path('<path:ruta_inexistente>', views.pagina_no_encontrada, name='pagina_no_encontrada',),
    ]