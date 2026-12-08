from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Produto
from .serializers import ProdutoSerializer
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

def fazer_logout(request):
    logout(request)
    return redirect('/admin/login/')

@login_required(login_url='/admin/login/')
def pagina_inicial(request):
    produtos = Produto.objects.all()
    return render(request, 'index.html', {'produtos': produtos})

def alternar_concluido(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    produto.concluido = not produto.concluido
    produto.save()
    return redirect('/')

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [AllowAny]