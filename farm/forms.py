from django import forms
from .models import Cattle

class CattleForm(forms.ModelForm):
    class Meta:
        model = Cattle
        fields = ['name', 'age', 'breed', 'health_status', 'weight']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter cow name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter age in years', 'min': '0', 'max': '30'}),
            'breed': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter breed'}),
            'health_status': forms.Select(attrs={'class': 'form-control'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Weight in kg', 'step': '0.01'}),
        }
    
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 0 or age > 30:
            raise forms.ValidationError("Age must be between 0 and 30 years.")
        return age