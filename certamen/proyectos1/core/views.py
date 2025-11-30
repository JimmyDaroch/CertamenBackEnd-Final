# core/views.py

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from .forms import ContactForm  # Asegúrate de que el formulario esté importado

def home(request):
    return render(request, "core/home.html")

def q_somos(request):
    """
    Vista de 'Quienes somos': Muestra la página de historia o presentación
    """
    return render(request, "core/Qsomos.html")

def faq(request):
    return render(request, "core/faq.html")

def galeria(request):
    """
    Vista de la galería: Muestra las imágenes o productos
    """
    return render(request, "core/galeria.html")  # Verifica que este archivo exista en 'templates/core/galeria.html'

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            asunto = form.cleaned_data['asunto']
            mensaje = form.cleaned_data['mensaje']
            cuerpo = f"Nombre: {nombre}\nEmail: {email}\nAsunto: {asunto}\n\nMensaje:\n{mensaje}"
            try:
                send_mail(
                    subject=f"[Contacto Web] {asunto}",
                    message=cuerpo,
                    from_email=email,
                    recipient_list=["tu_correo_de_mailtrap@mailtrap.io"],  # Tu correo de Mailtrap
                    fail_silently=False,
                )
                messages.success(request, "¡Tu mensaje ha sido enviado con éxito!")
                return redirect("core:contact")
            except Exception as e:
                messages.error(request, f"Hubo un problema al enviar el mensaje: {str(e)}")
        else:
            messages.error(request, "Por favor, corrige los errores del formulario.")
    else:
        form = ContactForm()

    return render(request, "core/contacto.html", {"form": form})

# Vista personalizada para error 404
def custom_404(request, exception):
    return render(request, "core/404.html", status=404)

# Vista para previsualizar el error 404
def preview_404(request):
    return render(request, "core/404.html", status=404)
