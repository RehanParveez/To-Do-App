from django import forms
from todo.models import Kaam
from django.contrib.auth.models import User


class KaamForm(forms.ModelForm):
    class Meta:
     model = Kaam
     fields = ['title', 'description', 'completed']
     

     
     