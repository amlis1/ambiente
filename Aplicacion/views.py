from django.shortcuts import redirect, render
from .models import Tecnico, Tecnologia, Curso
from django.shortcuts import render, get_object_or_404
from .models import Tecnico, Curso
from django.contrib import messages

def certificado(request, tecnico_id, curso_id):

    tecnico = get_object_or_404(Tecnico, id=tecnico_id)
    curso = get_object_or_404(Curso, id=curso_id)

    return render(request, "certificado.html", {
        "tecnico": tecnico,
        "curso": curso,
        "url": f"/verificarCertificado/{tecnico.id}/{curso.id}/"
    })


def verificarCertificado(request, tecnico_id, curso_id):

    tecnico = get_object_or_404(Tecnico, id=tecnico_id)
    curso = get_object_or_404(Curso, id=curso_id)

    return render(request, "verificarCertificado.html", {
        "tecnico": tecnico,
        "curso": curso
    })
# Create your views here.
def index(request):
    return render(request, 'index.html')

def tecnicos(request):
    return render(request, 'tecnicos.html')

def crearTecnico(request):

    tecnologias = Tecnologia.objects.all()

    if request.method == "POST":

        nombres = request.POST.get("nombres", "").strip()
        apellidos = request.POST.get("apellidos", "").strip()
        cedula = request.POST.get("cedula", "").strip()
        telefono = request.POST.get("telefono", "").strip()
        correo = request.POST.get("correo", "").strip()
        direccion = request.POST.get("direccion", "").strip()
        fecha_nacimiento = request.POST.get("fecha_nacimiento", "").strip()
        nivel = request.POST.get("nivel", "").strip()
        tecnologia = request.POST.get("tecnologia", "").strip()
        foto = request.FILES.get("foto")

        # Validar campos obligatorios
        if (
            not nombres or
            not apellidos or
            not cedula or
            not telefono or
            not correo or
            not direccion or
            not fecha_nacimiento or
            not nivel or
            not tecnologia or
            not foto
        ):
            messages.error(request, "Todos los campos son obligatorios.")
            return render(request, "creardt.html", {
                "tecnologias": tecnologias
            })

        # Verificar que exista la tecnología
        try:
            tecnologiaSeleccionada = Tecnologia.objects.get(id=tecnologia)
        except Tecnologia.DoesNotExist:
            messages.error(request, "La tecnología seleccionada no existe.")
            return render(request, "creardt.html", {
                "tecnologias": tecnologias
            })

        # Validar cédula repetida
        if Tecnico.objects.filter(cedula=cedula).exists():
            messages.error(request, "La cédula ya se encuentra registrada.")
            return render(request, "creardt.html", {
                "tecnologias": tecnologias
            })

        # Validar correo repetido
        if Tecnico.objects.filter(correo=correo).exists():
            messages.error(request, "El correo ya se encuentra registrado.")
            return render(request, "creardt.html", {
                "tecnologias": tecnologias
            })

        # Guardar técnico
        Tecnico.objects.create(
            nombres=nombres,
            apellidos=apellidos,
            cedula=cedula,
            telefono=telefono,
            correo=correo,
            direccion=direccion,
            fecha_nacimiento=fecha_nacimiento,
            nivel=nivel,
            tecnologia=tecnologiaSeleccionada,
            foto=foto
        )

        messages.success(request, "Técnico registrado correctamente.")

        return redirect("/tecnicos/")

    return render(request, "creardt.html", {
        "tecnologias": tecnologias
    })


def eliminarTecnico(request, id):

    tecnico = get_object_or_404(Tecnico, id=id)

    try:
        tecnico.delete()
        messages.success(request, "El técnico fue eliminado correctamente.")
    except Exception:
        messages.error(request, "No se pudo eliminar el técnico.")

    return redirect("/tecnicos/")

def tecnicos(request):

    listaTecnicos = Tecnico.objects.all()

    return render(request, "tecnicos.html", {
        "tecnicos": listaTecnicos
    })

def cursos(request):

    listaCursos = Curso.objects.all()

    return render(request, "cursos.html", {
        "cursos": listaCursos
    })

def crearCurso(request):

    if request.method == "POST":

        Curso.objects.create(

            nombre = request.POST["nombre"],

            descripcion = request.POST["descripcion"],

            fecha_inicio = request.POST["fecha_inicio"],

            fecha_fin = request.POST["fecha_fin"],

            duracion_horas = request.POST["duracion_horas"],

            activo = request.POST["activo"]

        )

        return redirect("/cursos/")

    return render(request, "cursocr.html")

def inscripciones(request):

    tecnicos = Tecnico.objects.filter(cursos__isnull=False).distinct()

    cursos = Curso.objects.all()

    return render(request, "inscripciones.html", {
        "tecnicos": tecnicos,
        "cursos": cursos
    })

def crearInscripcion(request):

    tecnicos = Tecnico.objects.all()
    cursos = Curso.objects.all()

    if request.method == "POST":

        tecnico_id = request.POST["tecnico"]
        curso_id = request.POST["curso"]

        tecnico = Tecnico.objects.get(id=tecnico_id)
        curso = Curso.objects.get(id=curso_id)

        tecnico.cursos.add(curso)

        return redirect("/inscripciones/")

    return render(request, "inscripcionescr.html", {
        "tecnicos": tecnicos,
        "cursos": cursos
    })
def eliminarCurso(request, id):

    curso = get_object_or_404(Curso, id=id)
    curso.delete()

    return redirect("/cursos/")

def editarCurso(request, id):

    curso = get_object_or_404(Curso, id=id)

    if request.method == "POST":

        curso.nombre = request.POST["nombre"]
        curso.descripcion = request.POST["descripcion"]
        curso.fecha_inicio = request.POST["fecha_inicio"]
        curso.fecha_fin = request.POST["fecha_fin"]
        curso.duracion_horas = request.POST["duracion_horas"]
        curso.activo = True if request.POST["activo"] == "True" else False

        curso.save()

        return redirect("/cursos/")

    return render(request, "editcurso.html", {
        "curso": curso
    })
def editarTecnico(request, id):

    tecnico = get_object_or_404(Tecnico, id=id)
    tecnologias = Tecnologia.objects.all()

    if request.method == "POST":

        tecnico.nombres = request.POST["nombres"]
        tecnico.apellidos = request.POST["apellidos"]
        tecnico.cedula = request.POST["cedula"]
        tecnico.telefono = request.POST["telefono"]
        tecnico.correo = request.POST["correo"]
        tecnico.direccion = request.POST["direccion"]
        tecnico.fecha_nacimiento = request.POST["fecha_nacimiento"]
        tecnico.nivel = request.POST["nivel"]
        tecnico.tecnologia_id = request.POST["tecnologia"]

        if "foto" in request.FILES:
            tecnico.foto = request.FILES["foto"]

        tecnico.save()

        return redirect("/tecnicos/")

    return render(request, "editarTecnico.html", {
        "tecnico": tecnico,
        "tecnologias": tecnologias
    })
def editarInscripcion(request, tecnico_id, curso_id):

    tecnico = get_object_or_404(Tecnico, id=tecnico_id)
    cursos = Curso.objects.all()

    if request.method == "POST":

        nuevo_tecnico_id = request.POST["tecnico"]
        nuevo_curso_id = request.POST["curso"]

        # quitar curso anterior
        tecnico.cursos.remove(get_object_or_404(Curso, id=curso_id))

        # asignar nuevo
        nuevo_tecnico = get_object_or_404(Tecnico, id=nuevo_tecnico_id)
        nuevo_curso = get_object_or_404(Curso, id=nuevo_curso_id)

        nuevo_tecnico.cursos.add(nuevo_curso)

        return redirect("/inscripciones/")

    return render(request, "editarInscripcion.html", {
        "tecnicos": Tecnico.objects.all(),
        "cursos": cursos,
        "inscripcion": {
            "tecnico": tecnico,
            "curso": get_object_or_404(Curso, id=curso_id)
        }
    })

def eliminarInscripcion(request, tecnico_id, curso_id):

    tecnico = get_object_or_404(Tecnico, id=tecnico_id)
    curso = get_object_or_404(Curso, id=curso_id)

    tecnico.cursos.remove(curso)

    return redirect("/inscripciones/")