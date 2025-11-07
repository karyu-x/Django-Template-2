from django.urls import path
from .views import index, project_detail

app_name = "portfolio"

urlpatterns = [
    path("p/<slug:slug>/", project_detail, name="project_detail"),
]