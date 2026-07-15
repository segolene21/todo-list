from django import forms
from todo.models import Tache

class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ['title', 'description', 'statut', 'date_echeance']

