from django.urls import path
from . import views

urlpatterns=[
    path('',views.films_view ,name='films')
]
