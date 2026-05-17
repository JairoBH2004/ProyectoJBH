from django import forms
from .models import Estudiante, Carrera
# forms.py
class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'appat', 'apmat', 'matricula', 'curp', 'fotografia', 'carrera']
        widgets = { 
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'appat': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido Paterno'}),
            'apmat': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido Materno'}),
            'matricula': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Matrícula'}),
            'curp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CURP'}),
            'fotografia': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'carrera': forms.Select(attrs={'class': 'form-select'}), # form-select para dropdowns
        }

class CarreraForm(forms.ModelForm):
    class Meta:
        model = Carrera
        fields = ['nombre', 'clave', 'modalidad']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la carrera'}),
            'clave': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Clave de la carrera'}),
            'modalidad': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'nombre': 'Nombre de la carrera',
            'clave': 'Clave de la carrera',
            'modalidad': 'Modalidad',
        }            

