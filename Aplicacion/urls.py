from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('tecnicos/', views.tecnicos),
    path('crearTecnico/', views.crearTecnico),
    path('cursos/', views.cursos),
    path('crearCurso/', views.crearCurso),
    path('inscripciones/',views.inscripciones),
    path('crearInscripcion/',views.crearInscripcion),
    path("certificado/<int:tecnico_id>/<int:curso_id>/", views.certificado),
    path("verificarCertificado/<int:tecnico_id>/<int:curso_id>/", views.verificarCertificado),
    path("eliminarCurso/<int:id>/", views.eliminarCurso),
    path("editarCurso/<int:id>/", views.editarCurso),
    path("editarTecnico/<int:id>/", views.editarTecnico),
    path("eliminarTecnico/<int:id>/", views.eliminarTecnico),
    path("editarInscripcion/<int:tecnico_id>/<int:curso_id>/", views.editarInscripcion),
    path("eliminarInscripcion/<int:tecnico_id>/<int:curso_id>/", views.eliminarInscripcion),
]