# location_app/views.py
import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.shortcuts import render

@require_POST
def save_location(request):
    """
    Accepts POST with JSON body: {"latitude": <float>, "longitude": <float>}
    Prints coords to server console and returns JSON response.
    """
    try:
        # request.body is bytes; decode & load JSON
        data = json.loads(request.body.decode("utf-8"))
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        # Basic validation
        if latitude is None or longitude is None:
            return JsonResponse({"success": False, "message": "Missing latitude/longitude"}, status=400)

        # For demo: print to server console
        print("=== Received geolocation ===")
        print("Latitude:", latitude)
        print("Longitude:", longitude)
        print("============================")

        # Respond to client
        return JsonResponse({"success": True, "message": "Location received", "data": {"latitude": latitude, "longitude": longitude}})

    except json.JSONDecodeError:
        return JsonResponse({"success": False, "message": "Invalid JSON"}, status=400)
    except Exception as e:
        # Log exception (print for demo)
        print("Error in save_location:", str(e))
        return JsonResponse({"success": False, "message": "Server error", "error": str(e)}, status=500)

import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from shapely.geometry import Point, Polygon
from .models import OfficeLocation
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
@require_POST
def check_attendance(request):
    try:
        data = json.loads(request.body)
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is None or longitude is None:
            return JsonResponse({"status": "error", "message": "Latitude and Longitude required"}, status=400)

        print("=== Received geolocation ===")
        print("Latitude:", str(latitude)+', '+str(longitude))
        print("============================")

        # Fetch office boundary
        office = OfficeLocation.objects.first()
        if not office or not office.boundary.get("corners"):
            return JsonResponse({"status": "error", "message": "Office boundary not configured"}, status=500)

        corners = office.boundary["corners"]

        staff_point = Point(float(longitude), float(latitude))
        office_polygon = Polygon(corners)

        buffered_polygon = office_polygon.buffer(0.00015)

        is_inside = buffered_polygon.contains(staff_point)

        if is_inside:
            message = "Attendance marked: Present ✅"
        else:
            message = "Attendance denied: You are outside the office ❌"

        return JsonResponse({
            "status": "success",
            "is_inside": is_inside,
            "message": message
        })

    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)

def attendance_page(request):
    return render(request, "attendance.html")