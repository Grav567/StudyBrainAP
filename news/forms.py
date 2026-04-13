from .models import Artiles
from django.forms import ModelForm, Textarea, TextInput,DateTimeInput


class ArtilesForm(ModelForm):
    class Meta:
        model = Artiles
        fields = ['title','anons','full_text']

        widgets = {
            "title":TextInput(attrs={
                'class':'form-control',
                'placeholder':'Название новости'
            }),"anons":TextInput(attrs={
                'class':'form-control',
                'placeholder':'Описание новости'
            }),"full_text":Textarea(attrs={
                'class':'form-control',
                'placeholder':'Текст новости'
            })
        }