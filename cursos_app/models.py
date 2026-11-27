from django.db import models
from django.conf import settings
# Create your models here.
int_habilitado=1


class categoria(models.Model):
    categoria_id= models.AutoField(primary_key=True)
    n_categoria = models.CharField(max_length=100, null=False)
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de categorias de cursos"
    def __str__(self):
        return f'{self.n_categoria}'

class encargado_curso(models.Model):
    encargado_id= models.AutoField(primary_key=True)
    profesor =models.ForeignKey('auth.User', on_delete=models.CASCADE, db_column='username')
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de encargados de cursos"
    def __str__(self):
        return f'{self.profesor}'

class curso(models.Model):
    MODALIDADES = [
        ('online', '100% Online Asincrónico'),
        ('semipresencial', 'Semi-presencial / Práctico'),
        ('en_vivo', 'Clases en Vivo (Streaming)'),
    ]
    curso_id= models.AutoField(primary_key=True)
    n_curso = models.CharField(max_length=100, null=False)
    slug = models.CharField(max_length=150, unique=True, blank=True)#####
    categoria = models.ForeignKey(categoria, on_delete=models.CASCADE)
    subtitulo_area = models.CharField(max_length=80, blank=True)#####
    badge_tag = models.CharField(max_length=40, blank=True)#####
    nivel = models.CharField(max_length=40, default="Nivel Inicial")#####
    modalidad = models.CharField(max_length=20, choices=MODALIDADES, default='online')#####
    fecha_inicio = models.DateField(null=False)
    fecha_termino = models.DateField(null=False)
    tiempo_ejecucion = models.CharField(max_length=10, null=False)
    horas_cronologicas = models.PositiveSmallIntegerField(default=40)#####
    precio_promocional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)#####
    cuotas_info = models.CharField(max_length=60, default="Hasta 3 cuotas sin interés")#####
    codigo_sence = models.CharField(max_length=20, null=True, blank=True)#####
    tiene_sence = models.BooleanField(default=False)#####
    acreditacion_sec = models.BooleanField(default=False)#####
    normativa_referencia = models.CharField(max_length=100, blank=True)#####
    certificacion_tipo = models.CharField(max_length=120, blank=True)#####
    imagen = models.ImageField(upload_to='cursos/', null=True, blank=True)#####
    imagen_url = models.URLField(max_length=500, blank=True)#####
    destacado = models.BooleanField(default=False)
    valor_curso = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    descripcion = models.TextField(null=False)
    encargado = models.ForeignKey(encargado_curso, on_delete=models.CASCADE, db_column='profesor')
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table = "curso"
        db_table_comment = "Tabla de cursos EduFlow"
        ordering = ['-destacado', 'curso_id']
    def __str__(self):
        return f'{self.n_curso}'    


class Inscripcion(models.Model):
    ESTADO = [
    ('pendiente', 'Pendiente'),
    ('confirmada', 'Confirmada'),
    ('cancelada', 'Cancelada'),
    ('finalizada', 'Finalizada'),
    ]
    inscripcion_id= models.AutoField(primary_key=True)
    curso = models.ForeignKey(curso, on_delete=models.CASCADE, db_column='n_curso')
    usuario=models.ForeignKey('auth.User', on_delete=models.CASCADE, db_column='username')
    fecha_inscripcion = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=50,choices=ESTADO, null=False)
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de inscripciones a cursos"

class pais(models.Model):
    pais_id= models.AutoField(primary_key=True)
    nombre_pais = models.CharField(max_length=100, null=False)
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de paises"
    def __str__(self):
        return f'{self.nombre_pais}'

class region(models.Model):
    region_id= models.AutoField(primary_key=True)
    nombre_region = models.CharField(max_length=100, null=False)
    pais = models.ForeignKey(pais,on_delete=models.PROTECT,related_name='regiones')
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de regiones"
    def __str__(self):
        return f'{self.nombre_region}-{self.pais}'

class provincia(models.Model):
    provincia_id= models.AutoField(primary_key=True)
    nombre_provincia = models.CharField(max_length=100, null=False)
    region=models.ForeignKey(region,on_delete=models.PROTECT,related_name='provincias')
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de provincias"
    def __str__(self):
        return f'{self.nombre_provincia}-{self.region}'

class Idioma(models.Model):
    idioma_id= models.AutoField(primary_key=True)
    sigla = models.CharField(max_length=100, null=False)
    nombre_espanol = models.CharField(max_length=100, null=False)
    nombre_nativo = models.CharField(max_length=100, null=False)
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de idiomas"
    def __str__(self):
        return f'{self.nombre_espanol}-{self.nombre_nativo}'

class clientes(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="cliente",)
    direccion = models.CharField(max_length=100, null=False)
    numero_domicilio = models.CharField(max_length=20, null=False)
    provincia = models.ForeignKey(provincia, on_delete=models.PROTECT, related_name='clientes')
    telefono = models.CharField(max_length=20, null=False)
    habilitado = models.BooleanField(int_habilitado,default=True,null=False,blank=False)
    class Meta:
        db_table_comment = "Tabla de clientes"

