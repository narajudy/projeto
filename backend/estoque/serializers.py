
from rest_framework import serializers
from .models import Produto


class ProdutoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Produto

        fields = [
            'id',
            'nome',
            'categoria',
            'quantidade',
            'preco',
            'validade',
            'descricao',
            'data_cadastro'
        ]

        read_only_fields = ['id', 'data_cadastro']
