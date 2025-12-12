from django import forms
from .models import Contact

class GeeksForm (forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']