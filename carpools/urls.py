from django.urls import path

from . import views

app_name = "carpools"

urlpatterns = [
    path("requests/", views.inbox, name="inbox"),
    path("request/<int:profile_id>/", views.send_request, name="send_request"),
]
