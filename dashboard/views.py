from sys import exception

from django.shortcuts import render

import requests

# Create your views here.
def index(request):
    flask_api_url = "http://127.0.0.1:5000/devices"
    try:
        response = requests.get(flask_api_url, timeout=5)
        if response.status_code == 200:
            devices = response.json()
        else:
            devices = []
    except exception as e:
        devices = []
        print(f"Error fetching devices: {e}")
    return render(request, 'dashboard/index.html', {'devices': devices})
