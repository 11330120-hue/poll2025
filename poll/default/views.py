from django.shortcuts import render
from .models import Poll, Option
from django.views.generic import ListView, DAtailView

# Create your views here.
def poll_list(req):
    polls = Poll.objects.all()
    return render(req, "default/list.html", {'poll_list' : polls, 'msg':"hellow"})

class PollList(ListView):
    model = Poll