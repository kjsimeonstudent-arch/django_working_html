from django.urls import path
from . import views


app_name = 'registration'  #7 add this line to set the app namespace

urlpatterns = [
    path('api/registration', views.register_user, name='register_user'),
    path('api/users', views.register_user, name='users'),

    # New endpoint for user detail (GET, PUT, DELETE)
    path('api/users/<int:pk>/', views.user_detail, name='user_detail'),

    #6 add path for login page
    path('login/', views.login_view, name='login_page'),

]


