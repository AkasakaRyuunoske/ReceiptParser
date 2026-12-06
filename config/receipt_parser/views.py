import logging

from django.shortcuts import render, redirect
from dotenv import load_dotenv

from receipt_parser.forms import ReceiptImageForm
from receipt_parser.models import ReceiptImageView, Receipt

load_dotenv()
logger = logging.getLogger(__name__)


def home(request):
    if request.method == 'POST':
        form = ReceiptImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ReceiptImageForm()

    image_path = ReceiptImageView.objects.last().image if not ReceiptImageView.objects.last() is None else "image_path_not_found"

    return render(request, 'index.html', context={'form': form, "image_path": image_path,
                                                  "receipts": Receipt.objects.all()})
