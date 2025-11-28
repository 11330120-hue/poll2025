from django.urls import path
from .views import poll_list , PollList

urlpatterns = [
    path('', poll_list),
    path("list", PollList.as_view())
]
