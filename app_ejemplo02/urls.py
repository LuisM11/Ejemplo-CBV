from django.urls import path
from .views import LibroListView, LibroDetailView

app_name = 'app_ejemplo02'

urlpatterns = [
    path('ejemplo02/', LibroListView.as_view(), name='index'),
    path('ejemplo02/<int:pk>/', LibroDetailView.as_view(), name='detalle'),
]
