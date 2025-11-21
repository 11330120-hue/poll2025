from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def homepage(req):
    foods = ['三明治套餐', '鬆餅套餐', '漢堡套餐','素食套餐']
    return  render(req, 'index.html', {'menu':foods})

def about_me(req):
    return render(req,'hello.html')