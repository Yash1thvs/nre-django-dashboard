from django.shortcuts import render
from django.core.paginator import Paginator

from dashboard.utils.devices import fetch_devices_from_flask, aggregate_device_stats


def index(request):
    """Render the dashboard page with device stats."""
    flask_api_url = "http://127.0.0.1:5000/devices"
    devices = fetch_devices_from_flask(flask_api_url)

    # filters
    status_filter = request.GET.get('status')
    date_filter = request.GET.get('date')

    if status_filter:
        devices = [d for d in devices if d['status'].lower() == status_filter.lower()]

    if date_filter:
        devices = [d for d in devices if d['date'] == date_filter]

    stats = aggregate_device_stats(devices)

    # Pagination: 5 devices per page
    paginator = Paginator(devices, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "devices": page_obj,  # contains only current page devices
        "page_obj": page_obj,  # for pagination controls
        "status_filter": status_filter,
        "date_filter": date_filter,
        **stats,
    }
    return render(request, "dashboard/index.html", context)
