from django.contrib.auth.forms import UserCreationForm
from .models import Record
from django import forms


class BirthForm(forms.ModelForm):
    class Meta:
        model = Record
        fields = ['name', 'description']
