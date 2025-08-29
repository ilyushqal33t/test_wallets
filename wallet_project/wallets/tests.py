from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Wallet


class WalletTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.wallet_url = reverse('create-wallet')
        self.wallet = Wallet.objects.create()

    def test_create_wallet(self):
        response = self.client.post(self.wallet_url, {})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['balance'], '0.00')
        self.assertIn('id', response.data)

    def test_deposit_operation(self):
        operation_url = reverse('wallet-operation', args=[self.wallet.id])
        data = {'operation_type': 'DEPOSIT', 'amount': '50.00'}
        response = self.client.post(operation_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['balance'], '50.00')

    def test_withdraw_operation(self):
        operation_url = reverse('wallet-operation', args=[self.wallet.id])
        deposit_data = {'operation_type': 'DEPOSIT', 'amount': '100.00'}
        self.client.post(operation_url, deposit_data)

        withdraw_data = {'operation_type': 'WITHDRAW', 'amount': '30.00'}
        response = self.client.post(operation_url, withdraw_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['balance'], '70.00')

    def test_insufficient_founds(self):
        operation_url = reverse('wallet-operation', args=[self.wallet.id])
        data = {'operation_type': 'WITHDRAW', 'amount': '50.00'}
        response = self.client.post(operation_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertIn(response.data['error'], 'Insufficient founds')

    def test_get_balance(self):
        detail_url = reverse('wallet-detail', args=[self.wallet.id])

        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['balance'], '0.00')
