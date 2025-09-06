from django.urls import path, include
from users import views

urlpatterns = [
    path('', views.home, name='home'),
    path('userd/', views.userd.as_view(), name='user'),
    # path('get_user/', views.get_user, name='get_user'),

]