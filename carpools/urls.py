from django.urls import path

from . import views

app_name = "carpools"

urlpatterns = [
    path("", views.my_carpools, name="list"),
    path("requests/", views.inbox, name="inbox"),
    path("requests/<int:pk>/<str:action>/", views.respond, name="respond"),
    path("request/<int:profile_id>/", views.send_request, name="send_request"),
]
