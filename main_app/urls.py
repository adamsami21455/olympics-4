# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('/', views.home),
    path('/zaids/', views.all_zaids),
    path('/zaids/create/', views.zaid_create),
    path('/zaids/<int:id>/', views.ZaidDetailView),
    path('/zaids/<int:id>/edit/', views.ZaidUpdateView),
    path('/zaids/<int:id>/delete/', views.ZaidDeleteView),
]
