import uuid
from decimal import Decimal
from django.db import models
from django.core.validators import MinValueValidator


class Wallet(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    balance = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(Decimal('0.00'))])

    def __str__(self):
        return f'{self.id} - {self.balance}'


