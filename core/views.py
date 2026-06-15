from django.shortcuts import render
from canchas.models import Cancha


def home(request):
    """Vista de la página de inicio del polideportivo."""
    canchas_activas = Cancha.objects.filter(estado=True).count()
    context = {
        'canchas_activas': canchas_activas,
    }
    return render(request, 'core/home.html', context)
