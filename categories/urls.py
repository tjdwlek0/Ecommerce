from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "categories"

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="core:home")),  # just for initialize app
]
