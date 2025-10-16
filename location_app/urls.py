# location_app/urls.py
from django.urls import path
from .views import *
from django.views.generic import TemplateView

urlpatterns = [
    # Home page that serves the template with the geolocation button
    path("", TemplateView.as_view(template_name="attendance.html"), name="home"),
#attendance
#template
    # Endpoint that receives POSTed JSON with coords
    path("save-location/", save_location, name="save_location"),
    path('check-attendance/', check_attendance, name='check_attendance'),
]
