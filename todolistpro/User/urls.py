from django.urls import path 
from .views import Create,Get,Post,Delete 

urlpatterns=[
    path("Create/",Create),
    path("Get/",Get),
    path("Post/",Post),
    path("Delete/",Delete),
]