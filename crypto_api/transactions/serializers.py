from rest_framework import serializers
from .models import Transaction
from wallet.models import Wallet

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
        read_only_fields = ['user', 'date']

    def create(self, validated_data):
        user = self.context['request'].user
        wallet = Wallet.objects.get(user=user)
        t_type = validated_data['transaction_type']
        amount = validated_data['amount']
        price = validated_data['price_usd']

        if t_type == 'BUY':
            total_cost = amount * price
            if wallet.balance_usd < total_cost:
                raise serializers.ValidationError("Solde insuffisant")
            wallet.balance_usd -= total_cost
            wallet.save()
        elif t_type == 'SELL':
            wallet.balance_usd += amount * price
            wallet.save()
        elif t_type == 'TRANSFER':
            target = validated_data.get('target_user')
            if not target:
                raise serializers.ValidationError("Target user required")
            if wallet.balance_usd < amount * price:
                raise serializers.ValidationError("Solde insuffisant")
            wallet.balance_usd -= amount * price
            target_wallet = Wallet.objects.get(user=target)
            target_wallet.balance_usd += amount * price
            wallet.save()
            target_wallet.save()

        transaction = Transaction.objects.create(user=user, **validated_data)
        return transaction