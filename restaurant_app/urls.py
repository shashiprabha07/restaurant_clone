from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),

    path('add_restaurant/', views.add_restaurant, name='add_restaurant'),
    path('display_restaurants/', views.display_restaurants, name='display_restaurants'),
    path('show_restaurants/', views.show_restaurants, name='show_restaurants'),

    path('update_restaurant/<int:id>/', views.update_restaurant, name='update_restaurant'),
    path('delete_restaurant/<int:id>/', views.delete_restaurant, name='delete_restaurant'),

    path('update_menu/', views.update_menu, name='update_menu'),
    path('customer_menu/', views.customer_menu, name='customer_menu'),
]