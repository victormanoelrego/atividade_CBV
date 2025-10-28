from django.urls import path
from .views import (
    FilmeListView, FilmeDetailView, FilmeCreateView,
    FilmeUpdateView, FilmeDeleteView
)

urlpatterns = [
    path('', FilmeListView.as_view(), name='listar_filmes'),
    path('<int:pk>/', FilmeDetailView.as_view(), name='detalhe_filme'),
    path('novo/', FilmeCreateView.as_view(), name='novo_filme'),
    path('<int:pk>/editar/', FilmeUpdateView.as_view(), name='editar_filme'),
    path('<int:pk>/deletar/', FilmeDeleteView.as_view(), name='deletar_filme'),
]
