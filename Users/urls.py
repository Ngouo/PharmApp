from django.urls import path
from .views import *


urlpatterns = [
    path("", Test_view, name="test_view"),
]