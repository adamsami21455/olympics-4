from django import forms
from .models import Zaid

class ZaidForm(forms.ModelForm):
    model = Zaid
    fields = ['zaid_name','zaid_image','is_public']
    