from django.urls import path
from . import views

urlpatterns = [
    path('',views.studentApi),
    path('details/<int:pk>',views.studentDetails),
]
