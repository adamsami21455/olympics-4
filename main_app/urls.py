# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('zaids/', views.all_zaids),
    path('zaids/create/', views.zaid_create),
    path('zaids/<int:id>/', views.ZaidDetailView.as_view()),
    path('zaids/<int:id>/edit/', views.ZaidDeleteView.as_view()),
    path('zaids/<int:id>/delete/', views.ZaidUpdateView.as_view()),
]
