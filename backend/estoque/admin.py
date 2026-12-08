from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('prioridade', 'nome', 'categoria', 'quantidade', 'validade', 'concluido')
    list_display_links = ('nome',)
    list_editable = ('prioridade', 'quantidade', 'concluido')
    search_fields = ('nome', 'categoria')