from django.shortcuts import render
from django.core.paginator import Paginator

from dashboard.utils.devices import fetch_devices_from_flask, aggregate_device_stats


def index(request):
    """Render the dashboard page with device stats."""
    flask_api_url = "http://127.0.0.1:5000/devices"
    devices = fetch_devices_from_flask(flask_api_url)
    stats = aggregate_device_stats(devices)

    # Pagination: 10 devices per page
    paginator = Paginator(devices, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "devices": page_obj,  # contains only current page devices
        "page_obj": page_obj,  # for pagination controls
        **stats,
    }
    return render(request, "dashboard/index.html", context)
