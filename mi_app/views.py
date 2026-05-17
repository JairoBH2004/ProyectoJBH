from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from .models import Estudiante, Carrera
from .forms import EstudianteForm, CarreraForm



# Create your views here.

class Lista(ListView):
    template_name = 'mi_app/lista.html'
    queryset = ['Jairo', 'Bayona', 'Hernandez']
    context_object_name = 'lista'
    
def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'mi_app/lista_estudiantes.html', {'estudiantes': estudiantes})

def detalle_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    return render(request, 'mi_app/detalle_estudiante.html', {'estudiante': estudiante})

def crear_estudiante(request):
    if request.method == 'POST':
        estudiante_Form = EstudianteForm(request.POST, request.FILES)
        if estudiante_Form.is_valid():
            #Se guarda el nuevo estudiante en la base de datos
            estudiante_Form.save()
            return redirect('lista_estudiantes') #Redirige a la lista de estudiantes después de crear uno nuevo
    else:
        estudiante_Form = EstudianteForm()
    return render(request, 'mi_app/crear_estudiante.html', {'form': estudiante_Form})

def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, request.FILES, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('detalle_estudiante', pk=estudiante.pk) #Redirige al detalle del estudiante después de editarlo
    else:
        form = EstudianteForm(instance=estudiante)
    return render(request, 'mi_app/editar_estudiante.html', {'form': form})

def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        return redirect('lista_estudiantes') #Redirige a la lista de estudiantes después de eliminar uno
    return render(request, 'mi_app/eliminar_estudiante.html', {'estudiante': estudiante})

def crear_carrera(request):
    if request.method == 'POST':
        form = CarreraForm(request.POST)
        if form.is_valid():
            #Se guarda la nueva carrera en la base de datos
            form.save()
            return redirect('lista_carreras') #Redirige a la lista de carreras después de crear una nueva carrera
    else:
        form = CarreraForm()
    return render(request, 'mi_app/crear_carrera.html', {'form': form})

def lista_carreras(request):
    carreras = Carrera.objects.all()
    return render(request, 'mi_app/lista_carreras.html', {'carreras': carreras})
    
    
