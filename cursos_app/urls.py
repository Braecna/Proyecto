from django.urls import path,include
from rest_framework import routers
from cursos_app import views

enrutador = routers.DefaultRouter()

enrutador.register(r'cursos', views.cursoViewSet)
enrutador.register(r'encargado_curso', views.encargado_cursoViewSet)
enrutador.register(r'categoria', views.categoriaViewSet)
enrutador.register(r'Inscripcion', views.InscripcionViewSet)
enrutador.register(r'pais', views.paisViewSet)
enrutador.register(r'Idioma', views.IdiomaViewSet)
enrutador.register(r'region', views.regionViewSet)
enrutador.register(r'clientes', views.clienteViewSet)
enrutador.register(r'provincia', views.provinciaViewSet)

urlpatterns = [
    path('', include(enrutador.urls)),
    path('paises/lista_pais',views.paisListView.as_view(), name='lista_pais'),
    path('paises/crear_pais',views.paisCreateView.as_view(),name='crear_pais'),
    path('paises/<int:pk>/detalle_pais',views.paisDetailView.as_view(),name='detalle_pais'),
    path('paises/<int:pk>/modificar_pais',views.paisedit.as_view(),name='modificar_pais'),
    path('paises/<int:pk>/deshabilitar_pais',views.deshabilitarPais.as_view(),name='deshabilitar_pais'),
    path('paises/<int:pk>/eliminar_pais',views.paisDelete.as_view(),name='eliminar_pais'),

    path('clientes/lista_cliente',views.clienteListView.as_view(),name='lista_cliente'),
    path('clientes/crear_cliente',views.clienteCreateView.as_view(),name='crear_cliente'),
    path('clientes/<int:pk>/detalle_cliente',views.clienteDetailView.as_view(),name='detalle_cliente'),
    path('clientes/<int:pk>/modificar_cliente',views.clienteedit.as_view(),name='modificar_cliente'),
    path('clientes/<int:pk>/deshabilitar_cliente',views.deshabilitarCliente.as_view(),name='deshabilitar_cliente'),
    path('clientes/<int:pk>/eliminar_cliente',views.clienteDelete.as_view(),name='eliminar_cliente'),

    path('regiones/lista_region',views.regionesListView.as_view(),name='lista_region'),
    path('regiones/crear_region',views.regionesCreateView.as_view(),name='crear_region'),
    path('regiones/<int:pk>/detalle_region',views.regionesDetailView.as_view(),name='detalle_region'),
    path('regiones/<int:pk>/modificar_region',views.regionesedit.as_view(),name='modificar_region'),
    path('regiones/<int:pk>/deshabilitar_region',views.DeshabilitarRegion.as_view(),name='deshabilitar_region'),
    path('regiones/<int:pk>/eliminar_region',views.regionDelete.as_view(),name='eliminar_region'),

    path('provincias/lista_provincia',views.provinciaListView.as_view(),name='lista_provincia'),
    path('provincias/crear_provincia',views.provinciaCreateView.as_view(),name='crear_provincia'),
    path('provincias/<int:pk>/detalle_provincia',views.provinciaDetailView.as_view(),name='detalle_provincia'),
    path('provincias/<int:pk>/modificar_provincia',views.provinciaedit.as_view(),name='modificar_provincia'),
    path('provincias/<int:pk>/deshabilitar_provincia',views.deshabilitarRegion.as_view(),name='deshabilitar_provincia'),
    path('provincias/<int:pk>/eliminar_provincia',views.provinciaDelete.as_view(),name='eliminar_provincia'),

    path('cursos/lista_curso',views.cursoListView.as_view(),name='lista_curso'),
    path('cursos/crear_cursos',views.cursoCreateView.as_view(),name='crear_curso'),
    path('cursos/<int:pk>/detalle_curso',views.cursoDetailView.as_view(),name='detalle_curso'),
    path('cursos/<int:pk>/modificar_curso',views.cursoedit.as_view(),name='modificar_curso'),
    path('cursos/<int:pk>/deshabilitar_curso',views.deshabilitarcurso.as_view(),name='deshabilitar_curso'),
    path('cursos/<int:pk>/eliminar_curso',views.cursoDelete.as_view(),name='eliminar_curso'),

    path('categorias/lista_categoria',views.categoriaListView.as_view(),name='lista_categoria'),
    path('categorias/crear_categoria',views.categoriaCreateView.as_view(),name='crear_categoria'),
    path('categorias/<int:pk>/detalle_categoria',views.categoriaDetailView.as_view(),name='detalle_categoria'),
    path('categorias/<int:pk>/modificar_categoria',views.categoriaedit.as_view(),name='modificar_categoria'),
    path('categorias/<int:pk>/deshabilitar_categoria',views.deshabilitarcategoria.as_view(),name='deshabilitar_categoria'),
    path('categorias/<int:pk>/eliminar_categoria',views.categoriaDelete.as_view(),name='eliminar_categoria'),
    
    path('idiomas/lista_idioma',views.IdiomaListView.as_view(),name='lista_idioma'),
    path('idiomas/crear_idioma',views.IdiomaCreateView.as_view(),name='crear_idioma'),
    path('idiomas/<int:pk>/detalle_idioma',views.IdiomaDetailView.as_view(),name='detalle_idioma'),
    path('idiomas/<int:pk>/modificar_idioma',views.Idiomaedit.as_view(),name='modificar_idioma'),
    path('idiomas/<int:pk>/deshabilitar_provincia',views.deshabilitarIdioma.as_view(),name='deshabilitar_idioma'),
    path('idiomas/<int:pk>/eliminar_idioma',views.idiomaDelete.as_view(),name='eliminar_idioma'),

    path('encargados/lista_encargado',views.encargadoListView.as_view(),name='lista_encargado'),
    path('encargados/crear_encargado',views.encargadoCreateView.as_view(),name='crear_encargado'),
    path('encargados/<int:pk>/detalle_encargado',views.encargadoDetail.as_view(),name='detalle_encargado'),
    path('encargados/<int:pk>/modificar_encargado',views.encargadoedit.as_view(),name='modificar_encargado'),
    path('encargados/<int:pk>/deshabilitar_encargado',views.deshabilitarEncargado.as_view(),name='deshabilitar_encargado'),
    path('encargados/<int:pk>/eliminar_encargado',views.encargadoDelete.as_view(),name='eliminar_encargado'),

    path('inscripciones/lista_inscripcion',views.InscripcionListView.as_view(),name='lista_inscripcion'),
    path('inscripciones/crear_inscripcion',views.InscripcionCreateView.as_view(),name='crear_inscripcion'),
    path('inscripciones/<int:pk>/detalle_inscripcion',views.InscripcionDetailView.as_view(),name='detalle_inscripcion'),
    path('inscripciones/<int:pk>/modificar_inscripcion',views.Inscripcionedit.as_view(),name='modificar_inscripcion'),
    path('inscripciones/<int:pk>/deshabilitar_inscripcion',views.deshabilitarinscripcion.as_view(),name='deshabilitar_inscripcion'),
    path('inscripciones/<int:pk>/eliminar_inscripcion',views.InscripcionDelete.as_view(),name='eliminar_inscripcion'),

    path('grupos/', views.ListadoGrupos.as_view(), name='listado_grupos'),
    path('grupos/crear/', views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupos/<int:pk>/', views.DetalleGrupo.as_view(), name='detalle_grupo',),
    path('grupos/<int:pk>/editar/', views.ActualizarGrupo.as_view(), name='actualizar_grupo',),
    path('grupos/<int:pk>/eliminar/', views.EliminarGrupo.as_view(), name='group_delete',),

]