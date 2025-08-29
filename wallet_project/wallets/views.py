from django.shortcuts import get_object_or_404
from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Wallet
from .serializers import WalletSerializer, OperationSerializer


@api_view(['GET'])
def wallet_detail(request, wallet_uuid):
    wallet = get_object_or_404(Wallet, id=wallet_uuid)
    serializer = WalletSerializer(wallet)
    return Response(serializer.data)


@api_view(['POST'])
def wallet_operation(request, wallet_uuid):
    serializer = OperationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    operation_type = serializer.validated_data['operation_type']
    amount = serializer.validated_data['amount']

    with transaction.atomic():
        wallet = get_object_or_404(Wallet.objects.select_for_update(), id=wallet_uuid)

        if operation_type == 'DEPOSIT':
            wallet.balance += amount
        elif operation_type == 'WITHDRAW':
            if wallet.balance < amount:
                return Response({'error': 'Insufficient founds'}, status=status.HTTP_400_BAD_REQUEST)
            wallet.balance -= amount
        wallet.save()

    serializer = WalletSerializer(wallet)
    return Response(serializer.data)


@api_view(['POST'])
def create_wallet(request):
    wallet = Wallet.objects.create()
    serializer = WalletSerializer(wallet)

    return Response(serializer.data, status=status.HTTP_201_CREATED)
