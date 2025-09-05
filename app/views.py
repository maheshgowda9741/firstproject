from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def f1(request):
    return  render(request,'f1.html')

def f2(request):
       return  render(request,'f2.html')


def f3(request):
       return  render(request,'f3.html')


def f4(request):
       return  render(request,'f4.html')
