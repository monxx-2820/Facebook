from django import forms
class RegisterForm(forms.Form):
    username=forms.CharField(max_length=15)
    password=forms.CharField(max_length=10)
    email=forms.EmailField()
    address=forms.CharField(max_length=50)
