from django import forms
from .models import Todo

class PersonForm(forms.Form):
    name = forms.CharField(max_length=100, required=True, label="Name")
    age = forms.IntegerField(label="Age")
    job = forms.CharField(max_length=100, required=False, label="Job")

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'done', 'deadline', 'importance']

        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }