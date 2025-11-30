# core/forms.py

from django import forms
from crispy_forms.helper import FormHelper  # Este es el import que falta
from crispy_forms.layout import Submit
class ContactForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")
    email = forms.EmailField(label="Correo electrónico")
    asunto = forms.CharField(max_length=150, label="Asunto")
    mensaje = forms.CharField(widget=forms.Textarea, label="Mensaje")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_class = 'needs-validation'
        self.helper.add_input(Submit('submit', 'Enviar mensaje'))
