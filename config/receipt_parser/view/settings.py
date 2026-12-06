import logging

from django.shortcuts import render
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)


def settings_page(request):
    return render(request, 'settings.html', {"page_name": "settings"})
