from django.shortcuts import render
from django.http import HttpResponse
from .models import MyUser

def Create(request):
    # user=MyUser.objects.get(id=3)
    user = MyUser.objects.values()
    print(user)
    return HttpResponse(user)
def Get(request):
    return HttpResponse("Get")
def Post(request):
    return HttpResponse('Post')
def Delete(request):
    return HttpResponse("Delete")
    