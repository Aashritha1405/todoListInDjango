from django.shortcuts import render
from django.http import HttpResponse 

def Show(request):
    
    return HttpResponse("Show all Todos")
def Add(request):
    return HttpResponse("Add")
def Update(request):
    return HttpResponse("Update")
def Delete(request):
    return HttpResponse("Delete")
