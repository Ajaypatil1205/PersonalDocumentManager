from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Document


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class DocumentForm(forms.ModelForm):

    class Meta:
        model = Document
        fields = [
            'title',
            'category',
            'file',
            'description',
            'expiry_date'
        ]

    def clean_file(self):

        file = self.cleaned_data.get('file')

        if file:

            if not file.name.lower().endswith('.pdf'):

                raise forms.ValidationError("Only PDF files are allowed.")

            if file.size > 5 * 1024 * 1024 : 

                raise forms.ValidationError("File size must be under 5MB.")
            
            return file