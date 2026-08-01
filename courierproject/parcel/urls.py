from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_parcel, name='add_parcel'),
    path('view/', views.view_parcels, name='view_parcels'),
    path('edit/<int:id>/', views.edit_parcel, name='edit_parcel'),
    path('delete/<int:id>/', views.delete_parcel, name='delete_parcel'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]