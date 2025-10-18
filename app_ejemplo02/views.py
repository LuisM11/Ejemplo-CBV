from django.views.generic import ListView, DetailView
from .models import Libro

class LibroListView(ListView):
    model = Libro
    template_name = "app_ejemplo02/index.html"
    context_object_name = "libros"
    ordering = ["titulo"]

class LibroDetailView(DetailView):
    model = Libro
    template_name = "app_ejemplo02/detalle.html"
    context_object_name = "libro"
