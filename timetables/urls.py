from django.urls import path

from . import views

app_name = "timetables"

urlpatterns = [
    path("", views.timetable, name="timetable"),
    path("add/", views.add_class, name="add"),
    path("<int:pk>/edit/", views.edit_class, name="edit"),
    path("<int:pk>/delete/", views.delete_class, name="delete"),
]
