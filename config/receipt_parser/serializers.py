from rest_framework import serializers
from .models import Receipt


class ReceiptSerializer(serializers.ModelSerializer):

    store_name = serializers.CharField(
        source="store_id_fk.store_name_id_fk.store_name",
        read_only=True,
    )

    payment_method = serializers.CharField(
        source="payment_method_id_fk.payment_method_name",
        read_only=True,
    )

    class Meta:
        model = Receipt
        fields = [
            "receipt_id",
            "receipt_reference",
            "receipt_datetime",
            "receipt_description",
            "store_name",
            "payment_method",
        ]