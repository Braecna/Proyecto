from django.contrib.auth import authenticate, get_user_model, login
from django.shortcuts import redirect, render
from .models import curso, encargado_curso, categoria, Inscripcion, pais, Idioma, clientes, provincia, region
from .serializer import cursoSerializer, encargado_cursoSerializer, categoriaSerializer, InscripcionSerializer, paisSerializer, IdiomaSerializer, clientesSerializer, provinciaSerializer, regionSerializer
from rest_framework import viewsets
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
    queryset = curso.objects.all()
    serializer_class = cursoSerializer
class cursoListView(ListView):
    model=curso
    template_name='cursos_app/cursos/lista_curso.html'
class cursoCreateView(CreateView):
    model=mod.curso
    form_class = forms.CursoForm
    template_name='cursos_app/cursos/crear_curso.html'
    success_url = reverse_lazy("lista_curso")
class cursoDetailView(DetailView):
    model= mod.curso
    template_name='cursos_app/cursos/detalle_curso.html'
class cursoedit(UpdateView):
    model=mod.curso
    form_class=forms.CursoForm
    template_name='cursos_app/cursos/crear_curso.html'
    success_url=reverse_lazy('lista_curso')
class deshabilitarcurso(UpdateView):
    model=mod.curso
    form_class=forms.DeshabilitarCurso
    template_name='cursos_app/cursos/crear_curso.html'
    success_url = reverse_lazy('lista_curso')
class cursoDelete(DeleteView):
    model=mod.curso
    success_url=reverse_lazy('lista_curso')
    template_name='cursos_app/cursos/eliminar_curso.html'
#---------------------------ENCARGADOS------------------------------------
class encargado_cursoViewSet(viewsets.ModelViewSet):
    queryset = encargado_curso.objects.all()
    serializer_class = encargado_cursoSerializer
class encargadoCreateView(CreateView):
    model=mod.encargado_curso
    form_class=forms.EncargadoForm
    template_name='cursos_app/encargados/crear_encargado.html'
class encargadoListView(ListView):
    model=encargado_curso
    template_name='cursos_app/encargados/lista_encargado.html'
class encargadoDetail(DetailView):
    model=mod.encargado_curso
    template_name='cursos_app/encargados/detalle_encargado.html'
class encargadoedit(UpdateView):
    model=mod.encargado_curso
    form_class=forms.EncargadoForm
    template_name='cursos_app/encargados/crear_encargado.html'
    success_url=reverse_lazy('lista_encargado')
class deshabilitarEncargado(UpdateView):
    model=mod.encargado_curso
    form_class=forms.DeshabilitarEncargado
    template_name='cursos_app/encargados/crear_encargado.html'
    success_url=reverse_lazy('lista_encargado')
class encargadoDelete(DeleteView):
    model=mod.encargado_curso
    success_url=reverse_lazy('lista_encargado')
    template_name='cursos_app/encargados/eliminar_encargado.html'
#---------------------------CATEGORIA------------------------------------
class categoriaViewSet(viewsets.ModelViewSet):
    queryset = categoria.objects.all()
    serializer_class = categoriaSerializer
class categoriaListView(ListView):
    model= categoria
    template_name='cursos_app/categorias/lista_categoria.html'
class categoriaCreateView(CreateView):
    model=mod.categoria
    form_class=forms.CategoriaForm
    template_name='cursos_app/categorias/crear_categoria.html'
class categoriaDetailView(DetailView):
    model=mod.categoria
    template_name='cursos_app/categorias/detalle_categoria.html'
class categoriaedit(UpdateView):
    model=mod.categoria
    form_class=forms.CategoriaForm
    template_name='cursos_app/categorias/crear_categoria.html'
    success_url=reverse_lazy('lista_categoria')
class deshabilitarcategoria(UpdateView):
    model=mod.categoria
    form_class=forms.DeshabilitarCategoria
    template_name='cursos_app/categorias/crear_categoria.html'
    success_url=reverse_lazy('lista_categoria')
class categoriaDelete(DeleteView):
    model=mod.categoria
    success_url=reverse_lazy('lista_categoria')
    template_name='cursos_app/categorias/eliminar_categoria.html'
#---------------------------INSCRIPCIONES------------------------------------
class InscripcionViewSet(viewsets.ModelViewSet):
    queryset = Inscripcion.objects.all()
    serializer_class = InscripcionSerializer
class InscripcionCreateView(CreateView):
    model=mod.Inscripcion
    form_class=forms.InscripcionForm
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class InscripcionListView(ListView):
    model=Inscripcion
    template_name='cursos_app/inscripciones/lista_inscripcion.html'
class InscripcionDetailView(DetailView):
    model=mod.Inscripcion
    template_name='cursos_app/inscripciones/detalle_inscripcion.html'
class Inscripcionedit(UpdateView):
    model=mod.Inscripcion
    form_class=forms.InscripcionForm
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class deshabilitarinscripcion(UpdateView):
    model=mod.Inscripcion
    form_class=forms.DeshabilitarInscripcion
    template_name='cursos_app/inscripciones/crear_inscripcion.html'
    success_url=reverse_lazy('lista_inscripcion')
class InscripcionDelete(DeleteView):
    model=mod.Inscripcion
    success_url=reverse_lazy('lista_inscripcion')
    template_name='cursos_app/inscripciones/eliminar_inscripcion.html'
#---------------------------PAISES------------------------------------
class paisViewSet(viewsets.ModelViewSet):
    queryset = mod.pais.objects.all()
    serializer_class = paisSerializer
class paisListView(ListView):
    model = pais
    template_name = 'cursos_app/paises/pais_list.html'
class paisCreateView(CreateView):
    model = mod.pais
    form_class = forms.PaisForm
    template_name = 'cursos_app/paises/crear_pais.html'
    success_url = reverse_lazy('lista_pais')
class paisDetailView(DetailView):
    model= mod.pais
    template_name='cursos_app/paises/detalle_pais.html'
class paisedit(UpdateView):
    model=mod.pais
    form_class=forms.PaisForm
    template_name='cursos_app/paises/crear_pais.html'
    success_url=reverse_lazy('lista_pais')
class deshabilitarPais(UpdateView):
    model=mod.pais
    form_class = forms.DeshabilitarPais
    template_name='cursos_app/paises/crear_pais.html'
    success_url = reverse_lazy('lista_pais')
class paisDelete(DeleteView):
    model=mod.pais
    success_url=reverse_lazy('lista_pais')
    template_name='cursos_app/paises/eliminar_pais.html'
#---------------------------IDIOMAS------------------------------------
class IdiomaViewSet(viewsets.ModelViewSet):
    queryset = Idioma.objects.all()
    serializer_class = IdiomaSerializer
class IdiomaListView(ListView):
    model=Idioma
    template_name='cursos_app/idiomas/lista_idioma.html'
class IdiomaCreateView(CreateView):
    model=mod.Idioma
    form_class = forms.IdiomaForm
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class IdiomaDetailView(DetailView):
    model=mod.Idioma
    template_name='cursos_app/idiomas/detalle_idioma.html'
class Idiomaedit(UpdateView):
    model=mod.Idioma
    form_class=forms.IdiomaForm
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class deshabilitarIdioma(UpdateView):
    model=mod.Idioma
    form_class=forms.DeshabilitarIdioma
    template_name='cursos_app/idiomas/crear_idioma.html'
    success_url=reverse_lazy('lista_idioma')
class idiomaDelete(DeleteView):
    model=mod.Idioma
    success_url=reverse_lazy('lista_idioma')
    template_name='cursos_app/idiomas/eliminar_idioma.html'
#---------------------------PROVINCIAS------------------------------------
class provinciaViewSet(viewsets.ModelViewSet):
    queryset = provincia.objects.all()
    serializer_class = provinciaSerializer
class provinciaListView(ListView):
    model=mod.provincia
    template_name = 'cursos_app/provincias/lista_provincia.html'

class provinciaCreateView(CreateView):
    model=mod.provincia
    form_class=forms.ProvinciaForm
    template_name= 'cursos_app/provincias/crear_provincia.html'
    success_url=reverse_lazy('lista_provincia')

class provinciaDetailView(DetailView):
    model=mod.provincia
    template_name='cursos_app/provincias/detalle_provincia.html'

class provinciaedit(UpdateView):
    model=mod.provincia
    form_class=forms.ProvinciaForm
    template_name = 'cursos_app/provincias/crear_provincia.html'
    success_url=reverse_lazy('lista_provincia')

class deshabilitarRegion(UpdateView):
    model=mod.provincia
    form_class=forms.DeshabilitarProvinciaForm
    success_url=reverse_lazy('lista_provincia')
    template_name='cursos_app/provincias/crear_provincia.html'

class provinciaDelete(DeleteView):
    model=mod.provincia
    success_url=reverse_lazy('lista_provincia')
    template_name='cursos_app/provincias/eliminar_provincia.html'
#---------------------------REGIONES------------------------------------
class regionViewSet(viewsets.ModelViewSet):
    queryset = region.objects.all()
    serializer_class = regionSerializer

class regionesListView(ListView):
    model=mod.region
    template_name='cursos_app/regiones/lista_region.html'

class regionesCreateView(CreateView):
    model=mod.region
    form_class= RegionForm
    template_name= 'cursos_app/regiones/crear_region.html'
    success_url = reverse_lazy('lista_region')

class regionesDetailView(DetailView):
    model=mod.region
    template_name='cursos_app/regiones/detalle_region.html'
    
class regionesedit(UpdateView):
    model=mod.region
    form_class=forms.RegionForm
    success_url=reverse_lazy('lista_region')
    template_name = 'cursos_app/regiones/crear_region.html'

class DeshabilitarRegion(UpdateView):
    model=mod.region
    form_class=forms.DeshabilitarRegionForm
    success_url= reverse_lazy('lista_region')
    template_name = 'cursos_app/regiones/crear_region.html'

class regionDelete(DeleteView):
    model=mod.region
    success_url=reverse_lazy('lista_region')
    template_name='cursos_app/regiones/eliminar_region.html'
#---------------------------CLIENTES------------------------------------
class clienteViewSet(viewsets.ModelViewSet):
    queryset=clientes.objects.all()
    serializer_class=clientesSerializer
class clienteListView(ListView):
    model=mod.clientes
    template_name='cursos_app/clientes/lista_cliente.html'
class clienteCreateView(CreateView):
    model=mod.clientes
    form_class=forms.ClienteForm
    template_name='cursos_app/clientes/crear_cliente.html'
    success_url = reverse_lazy('lista_cliente')
class clienteDetailView(DetailView):
    model=mod.clientes
    template_name='cursos_app/clientes/detalle_cliente.html'
class clienteedit(UpdateView):
    model=mod.clientes
    form_class=forms.ClienteEditForm
    success_url=reverse_lazy('lista_cliente')
    template_name = 'cursos_app/clientes/crear_cliente.html'
    def form_valid(self, form):
        # No permite cambiar el usuario al editar
        form.instance.user = self.object.user
        return super().form_valid(form)
class deshabilitarCliente(UpdateView):
    model=mod.clientes
    form_class=forms.Deshabilitarcliente
    success_url=reverse_lazy('lista_cliente')
    template_name = 'cursos_app/clientes/crear_cliente.html'
class clienteDelete(DeleteView):
    model=mod.clientes
    success_url=reverse_lazy('lista_cliente')
    template_name='cursos_app/clientes/eliminar_cliente.html'



