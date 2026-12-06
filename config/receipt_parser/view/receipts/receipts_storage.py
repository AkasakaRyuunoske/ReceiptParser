import logging

from django.shortcuts import render
from dotenv import load_dotenv

from receipt_parser.models import Receipt

load_dotenv()
logger = logging.getLogger(__name__)


def receipts_page(request):
    return render(request, 'receipts.html',
                  context={
                      "receipts": Receipt.objects.all(),
                      "page_name": "receipts.storage",
                  })


def receipts_storage(request):
    return render(request, 'receipts.html',
                  context={
                      "receipts": Receipt.objects.all(),
                      "page_name": "receipts.storage",
                  })
