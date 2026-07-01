from django.shortcuts import redirect, render
from .models import Tecnico, Tecnologia, Curso

# Create your views here.
def index(request):
    return render(request, 'index.html')

def tecnicos(request):
    return render(request, 'tecnicos.html')

def crearTecnico(request):

    tecnologias = Tecnologia.objects.all()

    if request.method == "POST":

        TecnologiaSeleccionada = Tecnologia.objects.get(
            id=request.POST["tecnologia"]
        )

        Tecnico.objects.create(
            nombres=request.POST["nombres"],
            apellidos=request.POST["apellidos"],
            cedula=request.POST["cedula"],
            telefono=request.POST["telefono"],
            correo=request.POST["correo"],
            direccion=request.POST["direccion"],
            fecha_nacimiento=request.POST["fecha_nacimiento"],
            nivel=request.POST["nivel"],
            tecnologia=TecnologiaSeleccionada,
            activo=True,
            foto=request.FILES.get("foto")
        )

        return redirect("/tecnicos/")

    return render(request, "creardt.html", {
        "tecnologias": tecnologias
    })

def tecnicos(request):

    listaTecnicos = Tecnico.objects.all()

    return render(request, "tecnicos.html", {
        "tecnicos": listaTecnicos
    })