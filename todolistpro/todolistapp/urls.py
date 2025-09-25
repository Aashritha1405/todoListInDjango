from django.urls import path 
from .views import Show,Add,Update,Delete 
urlpatterns=[
    path("Show/",Show),
    path("Add/",Add),
    path("Update/",Update),
    path("Delete/",Delete),
]
