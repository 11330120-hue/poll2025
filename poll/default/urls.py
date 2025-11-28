from django.urls import path
from .views import poll_list , Polllist

urlpatterns = [
    path('', poll_list),
    path("list", Polllist.as_view())
]
