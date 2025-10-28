from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Filme

class FilmeListView(ListView):
    model = Filme
    template_name = 'filmes/listar.html'
    context_object_name = 'filmes'

class FilmeDetailView(DetailView):
    model = Filme
    template_name = 'filmes/detalhe.html'

class FilmeCreateView(CreateView):
    model = Filme
    fields = ['titulo', 'diretor', 'ano_lancamento', 'genero', 'sinopse']
    template_name = 'filmes/form.html'

class FilmeUpdateView(UpdateView):
    model = Filme
    fields = ['titulo', 'diretor', 'ano_lancamento', 'genero', 'sinopse']
    template_name = 'filmes/form.html'

class FilmeDeleteView(DeleteView):
    model = Filme
    template_name = 'filmes/confirm_delete.html'
    success_url = reverse_lazy('listar_filmes')
