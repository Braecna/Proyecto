from django import forms
from . import models as mod
from django.contrib.auth.models import Group, Permission
from django.contrib.auth import get_user_model

class FormularioGrupo(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        queryset=Permission.objects.select_related("content_type").order_by(
            "content_type__app_label", "codename"
        ),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    usuarios = forms.ModelMultipleChoiceField(
        queryset=get_user_model()._default_manager.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Group
        fields = ["name", "permissions"]
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Grupo...',
                    'type': 'text'
                }
            )}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['permissions'].queryset = Permission.objects.exclude(
            content_type__app_label__in=[
                'admin', 'auth', 'contenttypes', 'sessions']
        )
        if self.instance.pk:
            self.fields["usuarios"].initial = self.instance.user_set.all()

    def save(self, commit=True):
        group = super().save(commit=commit)
        if commit:
            group.user_set.set(self.cleaned_data["usuarios"])
        return group





class RegionForm(forms.ModelForm):
    class Meta:
        model=mod.region
        fields=[
            'nombre_region',
            'pais']
        widgets={
            'nombre_region': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder': 'Nombre de Region...'
                }
            ),
            'pais': forms.Select(
                attrs={'class': 'form-select'}
            )
        }

class DeshabilitarRegionForm(forms.ModelForm):
    class Meta:
        model=mod.region
        fields=['habilitado']


class ProvinciaForm(forms.ModelForm):
    class Meta:
        model=mod.provincia
        fields=[
            'nombre_provincia',
            'region']
        widgets={
            'nombre_provincia': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder': 'Nombre de Provincia...'
                }
            ),
            'region': forms.Select(
                attrs={'class':'form-select'}
            )
        }   
class DeshabilitarProvinciaForm(forms.ModelForm):
    class Meta:
        model=mod.provincia
        fields=['habilitado']


class PaisForm(forms.ModelForm):
    class Meta:
        model=mod.pais
        fields=[
            'nombre_pais'
        ]
        widgets={
            'nombre_pais':forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre de Pais'
                }
            )
        }

class DeshabilitarPais(forms.ModelForm):
    class Meta:
        model=mod.pais
        fields=['habilitado']

class IdiomaForm(forms.ModelForm):
    class Meta:
        model=mod.Idioma
        fields=[
            'sigla',
            'nombre_espanol',
            'nombre_nativo']
        widgets={
            'sigla':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder': 'Sigla..'}
            ),
            'nombre_espanol':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Nombre Idioma...'
                }
            ),
            'nombre_nativo':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Nombre en Idioma Nativo...'
                }
            )
        }

class DeshabilitarIdioma(forms.ModelForm):
    class Meta:
        model=mod.Idioma
        fields=['habilitado']

class CursoForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        date_formats = ["%d-%m-%Y", "%Y-%m-%d"]
        self.fields["fecha_inicio"].input_formats = date_formats
        self.fields["fecha_termino"].input_formats = date_formats
    class Meta:
        model=mod.curso
        fields=[
            'n_curso',
            'slug',
            'categoria',
            'subtitulo_area',
            'badge_tag',
            'nivel',
            'modalidad',
            'fecha_inicio',
            'fecha_termino',
            'tiempo_ejecucion',
            'horas_cronologicas',
            'precio_promocional',
            'cuotas_info',
            'codigo_sence',
            'tiene_sence',
            'acreditacion_sec',
            'normativa_referencia',
            'certificacion_tipo',
            'imagen',
            'imagen_url',
            'destacado',
            'valor_curso',
            'descripcion',
            'encargado',

        ]
        widgets={
           'n_curso':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder': 'Nombre Curso...'}
            ),
           'slug':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder': 'Dirección-curso...'}
            ),
           'categoria':forms.Select(
                attrs={
                    'class':'form-select'}
            ),
           'subtitulo_area':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Subtitulo...'}
            ),
           'badge_tag':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Área...'}
            ),
           'nivel':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Dificultad...'}
            ),
           'modalidad':forms.Select(
                attrs={
                    'class':'form-select'}
            ),
            'fecha_inicio': forms.DateInput(
                format="%d-%m-%Y",
                attrs={
                    "class": "form-control",
                    "placeholder": "dd-mm-aaaa",
                    'type':'date'}
            ),
           'fecha_termino':forms.DateInput(
                format="%d-%m-%Y",
                attrs={
                    "class": "form-control",
                    "placeholder": "dd-mm-aaaa",
                    'type':'date'}
            ),
           'tiempo_ejecucion':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Tiempo requerido...'}
            ),
           'horas_cronologicas':forms.NumberInput(
                attrs={
                    'class':'form-control',
                    'min': 0,
                    'step': 1, 
                    'placeholder':'Tiempo requerido...'}
            ),
           'precio_promocional':forms.NumberInput(
                attrs={
                    'class':'form-control',
                    'min': 0,
                    'step': '0.01',
                    'placeholder':'0.00'}
            ),
            'cuotas_info':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Cuotas...'}
            ),
            'codigo_sence':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Codigo...'}
            ),    
            "tiene_sence": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            "acreditacion_sec": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            'normativa_referencia':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Normas...'}
            ),
            'certificacion_tipo':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Certificación...'}
            ),
            "imagen": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": "image/*",
                }
            ),
            "imagen_url": forms.URLInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Link...",
                }
            ),
            "destacado": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            'valor_curso':forms.NumberInput(
                attrs={
                    'class':'form-control',
                    'min': 0,
                    'step': '0.01',
                    'placeholder':'0'}
            ),
            'descripcion':forms.Textarea(
                attrs={
                    'class':'form-control',
                    'placeholder':'Descripcion Curso...',
                    'rows':4}
            ),
            'encargado':forms.Select(
                attrs={
                    'class':'form-select'}
            )
        }

class DeshabilitarCurso(forms.ModelForm):
    class Meta:
        model=mod.curso
        fields=['habilitado']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model=mod.categoria
        fields=[
            'n_categoria'
        ]
        widgets={
            'n_categoria':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Nombre de Categoria...'
                }
            )
        }

class DeshabilitarCategoria(forms.ModelForm):
    class Meta:
        model=mod.categoria
        fields=['habilitado']

class EncargadoForm(forms.ModelForm):
    class Meta:
        model=mod.encargado_curso
        fields=[
            'profesor'
        ]
        widgets={
            'profesor': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            )
        }
class DeshabilitarEncargado(forms.ModelForm):
    class Meta:
        model=mod.encargado_curso
        fields=['habilitado']

class ClienteForm(forms.ModelForm):
    class Meta:
        model=mod.clientes
        fields=[
            'user',
            'direccion',
            'numero_domicilio',
            'provincia',
            'telefono',
        ]
        widgets={
            'user': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'direccion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Dirección...'
                }
            ),
            'numero_domicilio': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Número de domicilio...'
                }
            ),
            'provincia': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '912345678...'
                }
            ),
        }
class ClienteEditForm(forms.ModelForm):
    class Meta:
        model=mod.clientes
        fields=[
            'direccion',
            'numero_domicilio',
            'provincia',
            'telefono',
        ]
        widgets={
            'direccion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Dirección...'
                }
            ),
            'numero_domicilio': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Dirección...'
                }
            ),
            'provincia': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Dirección...'
                }
            ),
        }
class Deshabilitarcliente(forms.ModelForm):
    class Meta:
        model=mod.clientes
        fields=[
            'habilitado'
        ]

class InscripcionForm(forms.ModelForm):
    class Meta:
        model=mod.Inscripcion
        fields=[
            'curso',
            'usuario',
            'estado'
        ]
        widgets={
            'curso': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'usuario': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'estado': forms.Select(
                attrs={
                    'class': 'form-select'
                }

            )

        }
class DeshabilitarInscripcion(forms.ModelForm):
    class Meta:
        model=mod.Inscripcion
        fields=[
            'habilitado'
        ]