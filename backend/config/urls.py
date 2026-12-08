from django.contrib import admin
from django.urls import path, include
from estoque.views import pagina_inicial  # Importa a função que criamos no passo 1

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('estoque.urls')),
    path('', pagina_inicial),  # <--- Esta linha faz o seu HTML abrir na página principal (http://127.0.0.1:8000/)
]