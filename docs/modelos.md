# Modelos de FinanzAPP - API
## Modelo Category
Campos requeridos para el modelo:
- id = models.BigAutoField (automatico)
- name = models.CharField(max_length=100)
- created_at = models.DateTimeField(auto_now_add=True)
- description = models.TextField(blank=True, default='')

## Modelo Account
Campos requeridos para el modelo:
- id = models.BigAutoField (automatico)
- name = models.CharField(max_length=100)
- type = models.CharField(max_length=20, choices=AccountType.choices)
- initial_balance = models.DecimalField(max_digits=10, decimal_places=2)
- created_at = models.DateTimeField(auto_now_add=True)

Tipos de cuenta (AccountType)
- Ahorros
- Tarjeta de credito
- Billetera digital
- Efectivo

## Tener en cuenta
Una tarjeta de crédito no tiene un saldo "a favor", tiene una deuda. ¿Su initial_balance sería negativo?

## Modelo Transaction
Campos requeridos para el modelo:
- id = models.BigAutoField (automatico)
- name = models.CharField(max_length=100)
- type = models.CharField(max_length=20, choices=TransactionType.choices)
- description = models.TextField(blank=True, default='')
- date = models.DateField()
- created_at = models.DateTimeField(auto_now_add=True)
- amount = models.DecimalField(max_digits=10, decimal_places=2)
- account = models.ForeignKey(Account, on_delete=models.PROTECT)
- category = models.ForeignKey(Category, on_delete=models.PROTECT)

Tipos de transacción (TransactionType)
- Ingreso
- Gasto

El saldo se debe de calcular con el saldo inicial + ingresos - gastos, de esta manera el dato no se desincroniza y el saldo muestra la realidad por medio de este calculo