from django import forms
from .models import Post
from .models import Perfil

class PostForm(forms.ModelForm):

    class Meta:
        model = Post

        fields = ['titulo', 'contenido', 'imagen']

        widgets = {
            'titulo': forms.TextInput(attrs={
                'placeholder': 'Escribí el título'
            }),

            'contenido': forms.Textarea(attrs={
                'placeholder': 'Escribí el contenido',
                'rows': 8
            }),
        }

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['avatar']
        