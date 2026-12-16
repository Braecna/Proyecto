from django.contrib.auth import authenticate, get_user_model, login
from django.shortcuts import redirect, render
from .models import curso, encargado_curso, categoria, Inscripcion, pais, Idioma, clientes, provincia, region
from .serializer import cursoSerializer, encargado_cursoSerializer, categoriaSerializer, InscripcionSerializer, paisSerializer, IdiomaSerializer, clientesSerializer, provinciaSerializer, regionSerializer
from rest_framework import viewsets
from rest_framework.permissions import DjangoModelPermissions
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models as mod
from . import serializer as ser
from django.urls import reverse_lazy
from .forms import RegionForm
from . import forms
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group

@login_required
def inicio(request):
    return render(request, 'inicio.html')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registro Exitoso. ¡Bienvenido!")
            return redirect('/')
        else:
            messages.error(request, "No ha sido posible Registrarlo. Por favor revise el formulario por errores.")
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form':form})

def pagina_no_encontrada(request, ruta_inexistente=None):
    return render(request, '404.html', status=404)


class GroupBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group
    context_object_name = 'group'


class ModelViewPermissions(DjangoModelPermissions):
    perms_map = {
        **DjangoModelPermissions.perms_map,
        'GET': ['%(app_label)s.view_%(model_name)s'],
        'HEAD': ['%(app_label)s.view_%(model_name)s'],
    }


class ListadoGrupos(GroupBaseMixin, ListView):
    permission_required = 'auth.view_group'
    template_name = 'cursos_app/grupos/lista_grupo.html'
    context_object_name = 'groups'
    queryset = Group.objects.prefetch_related(
        'permissions', 'user_set'
    ).order_by('name')


class CrearGrupo(GroupBaseMixin, CreateView):
    permission_required = 'auth.add_group'
    form_class = forms.FormularioGrupo
    template_name = 'cursos_app/grupos/formulario_grupo.html'
    success_url = reverse_lazy('listado_grupos')


class ActualizarGrupo(GroupBaseMixin, UpdateView):
    permission_required = 'auth.change_group'
    form_class = forms.FormularioGrupo
    template_name = 'cursos_app/grupos/formulario_grupo.html'
    success_url = reverse_lazy('listado_grupos')


class DetalleGrupo(GroupBaseMixin, DetailView):
    permission_required = 'auth.view_group'
    template_name = 'cursos_app/grupos/detalle_grupo.html'
    queryset = Group.objects.prefetch_related(
        'permissions__content_type', 'user_set'
    )


class EliminarGrupo(GroupBaseMixin, DeleteView):
    permission_required = 'auth.delete_group'
    template_name = 'cursos_app/grupos/eliminar_grupo.html'
    success_url = reverse_lazy('listado_grupos')




#vistas basadas en clase
#---------------------------REGIONES------------------------------------
class cursoViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = curso.objects.all()
    serializer_class = cursoSerializer
class cursoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_curso'
    model=curso
    template_name='cursos_app/cursos/lista_curso.html'
class cursoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_curso'
    model=mod.curso
    form_class = forms.CursoForm
    template_name='cursos_app/cursos/crear_curso.html'
    success_url = reverse_lazy("lista_curso")
class cursoDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_curso'
    model= mod.curso
    template_name='cursos_app/cursos/detalle_curso.html'
class cursoedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_curso'
    model=mod.curso
    form_class=forms.CursoForm
    template_name='cursos_app/cursos/crear_curso.html'
    success_url=reverse_lazy('lista_curso')
class deshabilitarcurso(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_curso'
    model=mod.curso
    form_class=forms.DeshabilitarCurso
    template_name='cursos_app/cursos/crear_curso.html'
    success_url = reverse_lazy('lista_curso')
class cursoDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_curso'
    model=mod.curso
    success_url=reverse_lazy('lista_curso')
    template_name='cursos_app/cursos/eliminar_curso.html'
#---------------------------ENCARGADOS------------------------------------
class encargado_cursoViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = encargado_curso.objects.all()
    serializer_class = encargado_cursoSerializer
class encargadoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_encargado_curso'
    model=mod.encargado_curso
    form_class=forms.EncargadoForm
    template_name='cursos_app/encargados/crear_encargado.html'
class encargadoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_encargado_curso'
    model=encargado_curso
    template_name='cursos_app/encargados/lista_encargado.html'
class encargadoDetail(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_encargado_curso'
    model=mod.encargado_curso
    template_name='cursos_app/encargados/detalle_encargado.html'
class encargadoedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_encargado_curso'
    model=mod.encargado_curso
    form_class=forms.EncargadoForm
    template_name='cursos_app/encargados/crear_encargado.html'
    success_url=reverse_lazy('lista_encargado')
class deshabilitarEncargado(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_encargado_curso'
    model=mod.encargado_curso
    form_class=forms.DeshabilitarEncargado
    template_name='cursos_app/encargados/crear_encargado.html'
    success_url=reverse_lazy('lista_encargado')
class encargadoDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_encargado_curso'
    model=mod.encargado_curso
    success_url=reverse_lazy('lista_encargado')
    template_name='cursos_app/encargados/eliminar_encargado.html'
#---------------------------CATEGORIA------------------------------------
class categoriaViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = categoria.objects.all()
    serializer_class = categoriaSerializer
class categoriaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_categoria'
    model= categoria
    template_name='cursos_app/categorias/lista_categoria.html'
class categoriaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_categoria'
    model=mod.categoria
    form_class=forms.CategoriaForm
    template_name='cursos_app/categorias/crear_categoria.html'
class categoriaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_categoria'
    model=mod.categoria
    template_name='cursos_app/categorias/detalle_categoria.html'
class categoriaedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_categoria'
    model=mod.categoria
    form_class=forms.CategoriaForm
    template_name='cursos_app/categorias/crear_categoria.html'
    success_url=reverse_lazy('lista_categoria')
class deshabilitarcategoria(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_categoria'
    model=mod.categoria
    form_class=forms.DeshabilitarCategoria
    template_name='cursos_app/categorias/crear_categoria.html'
    success_url=reverse_lazy('lista_categoria')
class categoriaDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_categoria'
    model=mod.categoria
    success_url=reverse_lazy('lista_categoria')
    template_name='cursos_app/categorias/eliminar_categoria.html'
#---------------------------INSCRIPCIONES------------------------------------
class InscripcionViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = Inscripcion.objects.all()
    serializer_class = InscripcionSerializer
class InscripcionCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_inscripcion'
    model=mod.Inscripcion
    form_class=forms.InscripcionForm
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class InscripcionListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_inscripcion'
    model=Inscripcion
    template_name='cursos_app/inscripciones/lista_inscripcion.html'
class InscripcionDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_inscripcion'
    model=mod.Inscripcion
    template_name='cursos_app/inscripciones/detalle_inscripcion.html'
class Inscripcionedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_inscripcion'
    model=mod.Inscripcion
    form_class=forms.InscripcionForm
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class deshabilitarinscripcion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_inscripcion'
    model=mod.Inscripcion
    form_class=forms.DeshabilitarInscripcion
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class InscripcionDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_inscripcion'
    model=mod.Inscripcion
    success_url=reverse_lazy('lista_inscripcion')
    template_name='cursos_app/inscripciones/eliminar_inscripcion.html'
#---------------------------PAISES------------------------------------
class paisViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = mod.pais.objects.all()
    serializer_class = paisSerializer
class paisListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_pais'
    model = pais
    template_name = 'cursos_app/paises/pais_list.html'
class paisCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_pais'
    model = mod.pais
    form_class = forms.PaisForm
    template_name = 'cursos_app/paises/crear_pais.html'
    success_url = reverse_lazy('lista_pais')
class paisDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_pais'
    model= mod.pais
    template_name='cursos_app/paises/detalle_pais.html'
class paisedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_pais'
    model=mod.pais
    form_class=forms.PaisForm
    template_name='cursos_app/paises/crear_pais.html'
    success_url=reverse_lazy('lista_pais')
class deshabilitarPais(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_pais'
    model=mod.pais
    form_class = forms.DeshabilitarPais
    template_name='cursos_app/paises/crear_pais.html'
    success_url = reverse_lazy('lista_pais')
class paisDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_pais'
    model=mod.pais
    success_url=reverse_lazy('lista_pais')
    template_name='cursos_app/paises/eliminar_pais.html'
#---------------------------IDIOMAS------------------------------------
class IdiomaViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = Idioma.objects.all()
    serializer_class = IdiomaSerializer
class IdiomaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_idioma'
    model=Idioma
    template_name='cursos_app/idiomas/lista_idioma.html'
class IdiomaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_idioma'
    model=mod.Idioma
    form_class = forms.IdiomaForm
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class IdiomaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_idioma'
    model=mod.Idioma
    template_name='cursos_app/idiomas/detalle_idioma.html'
class Idiomaedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_idioma'
    model=mod.Idioma
    form_class=forms.IdiomaForm
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class deshabilitarIdioma(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_idioma'
    model=mod.Idioma
    form_class=forms.DeshabilitarIdioma
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class idiomaDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_idioma'
    model=mod.Idioma
    success_url=reverse_lazy('lista_idioma')
    template_name='cursos_app/idiomas/eliminar_idioma.html'
#---------------------------PROVINCIAS------------------------------------
class provinciaViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = provincia.objects.all()
    serializer_class = provinciaSerializer
class provinciaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_provincia'
    model=mod.provincia
    template_name = 'cursos_app/provincias/lista_provincia.html'

class provinciaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_provincia'
    model=mod.provincia
    form_class=forms.ProvinciaForm
    template_name= 'cursos_app/provincias/crear_provincia.html'
    success_url=reverse_lazy('lista_provincia')

class provinciaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_provincia'
    model=mod.provincia
    template_name='cursos_app/provincias/detalle_provincia.html'

class provinciaedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_provincia'
    model=mod.provincia
    form_class=forms.ProvinciaForm
    template_name = 'cursos_app/provincias/crear_provincia.html'
    success_url=reverse_lazy('lista_provincia')

class deshabilitarRegion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_provincia'
    model=mod.provincia
    form_class=forms.DeshabilitarProvinciaForm
    success_url=reverse_lazy('lista_provincia')
    template_name='cursos_app/provincias/crear_provincia.html'

class provinciaDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_provincia'
    model=mod.provincia
    success_url=reverse_lazy('lista_provincia')
    template_name='cursos_app/provincias/eliminar_provincia.html'
#---------------------------REGIONES------------------------------------
class regionViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset = region.objects.all()
    serializer_class = regionSerializer

class regionesListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_region'
    model=mod.region
    template_name='cursos_app/regiones/lista_region.html'

class regionesCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_region'
    model=mod.region
    form_class= RegionForm
    template_name= 'cursos_app/regiones/crear_region.html'
    success_url = reverse_lazy('lista_region')

class regionesDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_region'
    model=mod.region
    template_name='cursos_app/regiones/detalle_region.html'
    
class regionesedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_region'
    model=mod.region
    form_class=forms.RegionForm
    success_url=reverse_lazy('lista_region')
    template_name = 'cursos_app/regiones/crear_region.html'

class DeshabilitarRegion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_region'
    model=mod.region
    form_class=forms.DeshabilitarRegionForm
    success_url= reverse_lazy('lista_region')
    template_name = 'cursos_app/regiones/crear_region.html'

class regionDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_region'
    model=mod.region
    success_url=reverse_lazy('lista_region')
    template_name='cursos_app/regiones/eliminar_region.html'
#---------------------------CLIENTES------------------------------------
class clienteViewSet(viewsets.ModelViewSet):
    permission_classes = [ModelViewPermissions]
    queryset=clientes.objects.all()
    serializer_class=clientesSerializer
class clienteListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'cursos_app.view_clientes'
    model=mod.clientes
    template_name='cursos_app/clientes/lista_cliente.html'
class clienteCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'cursos_app.add_clientes'
    model=mod.clientes
    form_class=forms.ClienteForm
    template_name='cursos_app/clientes/crear_cliente.html'
    success_url = reverse_lazy('lista_cliente')
class clienteDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'cursos_app.view_clientes'
    model=mod.clientes
    template_name='cursos_app/clientes/detalle_cliente.html'
class clienteedit(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_clientes'
    model=mod.clientes
    form_class=forms.ClienteEditForm
    success_url=reverse_lazy('lista_cliente')
    template_name = 'cursos_app/clientes/crear_cliente.html'
    def form_valid(self, form):
        # No permite cambiar el usuario al editar
        form.instance.user = self.object.user
        return super().form_valid(form)
class deshabilitarCliente(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'cursos_app.change_clientes'
    model=mod.clientes
    form_class=forms.Deshabilitarcliente
    success_url=reverse_lazy('lista_cliente')
    template_name = 'cursos_app/clientes/crear_cliente.html'
class clienteDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'cursos_app.delete_clientes'
    model=mod.clientes
    success_url=reverse_lazy('lista_cliente')
    template_name='cursos_app/clientes/eliminar_cliente.html'



