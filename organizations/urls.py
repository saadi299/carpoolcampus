from django.urls import path

from . import views

app_name = "organizations"

urlpatterns = [
    path("", views.organization_list, name="list"),
    path("request/", views.organization_request, name="request"),
    path("<str:code>/", views.organization_detail, name="detail"),
]
