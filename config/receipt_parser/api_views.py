from rest_framework import generics
from receipt_parser.models import Receipt
from receipt_parser.serializers import ReceiptSerializer


class ReceiptListAPIView(generics.ListAPIView):
    queryset = Receipt.objects.all()
    serializer_class = ReceiptSerializer