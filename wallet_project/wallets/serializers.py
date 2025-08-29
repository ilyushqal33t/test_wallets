from rest_framework import serializers
from .models import Wallet
from decimal import Decimal


class OperationSerializer(serializers.Serializer):
    operation_type = serializers.ChoiceField(choices=['DEPOSIT', 'WITHDRAW'])
    amount = serializers.DecimalField(max_digits=20, decimal_places=2, min_value=Decimal('0.01'))


class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = ('id', 'balance')
