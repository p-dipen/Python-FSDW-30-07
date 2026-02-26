from django.urls import path

from . import views

urlpatterns = [
    path('',views.home),
    path('hello/<str:name>/', views.hello)
]