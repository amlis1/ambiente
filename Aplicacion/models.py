from django.db import models

# ======================================================
# TABLA DE TECNOLOGÍAS
# ======================================================
class Tecnologia(models.Model):

    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre


# ======================================================
# TABLA DE CURSOS
# ======================================================
class Curso(models.Model):

    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()

    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    duracion_horas = models.IntegerField()

    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


# ======================================================
# TABLA PRINCIPAL TÉCNICOS
# ======================================================
class Tecnico(models.Model):

    # ------------------------------
    # DATOS PERSONALES
    # ------------------------------

    nombres = models.CharField(max_length=100)

    apellidos = models.CharField(max_length=100)

    cedula = models.CharField(max_length=10, unique=True)

    telefono = models.CharField(max_length=15)

    correo = models.EmailField()

    direccion = models.TextField()

    # ------------------------------
    # FECHAS
    # ------------------------------

    fecha_nacimiento = models.DateField()

    fecha_registro = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    # ------------------------------
    # BOOLEANO
    # ------------------------------

    activo = models.BooleanField(default=True)

    # ------------------------------
    # FOTO
    # ------------------------------

    foto = models.ImageField(
        upload_to="tecnicos/",
        null=True,
        blank=True
    )

    # ------------------------------
    # NIVEL (CHOICES)
    # ------------------------------

    NIVELES = [
        ("Junior", "Junior"),
        ("Semi Senior", "Semi Senior"),
        ("Senior", "Senior"),
    ]

    nivel = models.CharField(
        max_length=20,
        choices=NIVELES,
        default="Junior"
    )

    # ------------------------------
    # RELACIÓN CON TECNOLOGÍA
    # ------------------------------

    tecnologia = models.ForeignKey(
        Tecnologia,
        on_delete=models.CASCADE,
        related_name="tecnicos"
    )

    # ------------------------------
    # RELACIÓN MUCHOS A MUCHOS
    # ------------------------------

    cursos = models.ManyToManyField(
        Curso,
        related_name="tecnicos"
    )

    # ------------------------------
    # REPRESENTACIÓN
    # ------------------------------

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"