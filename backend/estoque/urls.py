from django.urls import path, include
from rest_framework.routers import DefaultRouter
from estoque import views

router = DefaultRouter()
router.register(r'produtos', views.ProdutoViewSet, basename='produto')

urlpatterns = [
    path('', include(router.urls)),
    path('concluir/<int:produto_id>/', views.alternar_concluido, name='alternar_concluido'),
    path('sair/', views.fazer_logout, name='logout'),  # <-- Rota para o botão Sair
]