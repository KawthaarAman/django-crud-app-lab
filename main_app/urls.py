from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage),

    path('flowers/', views.flower_list),
    path('flowers/<int:id>/', views.flower_details),
    path('flowers/<int:id>/edit/', views.update_flower),
    path('flowers/<int:id>/delete/', views.delete_flower),
    path('flowers/create/', views.FlowerCreateView.as_view()),

    path('gifts/', views.gift_list),
    path('gifts/<int:id>/', views.gift_details),
    path('gifts/<int:id>/edit/', views.update_gift),
    path('gifts/<int:id>/delete/', views.delete_gift),
    path('gifts/create/', views.GiftCreateView.as_view()),

    path('auth/sign-up/', views.SignUpView.as_view()),
]
