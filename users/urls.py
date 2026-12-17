from django.urls import path
from . import views

app_name = 'users'   # ← вот эта строка даёт namespace='users'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('list/', views.participants, name='participants'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('change_password/', views.change_password, name='change_password'),
    path('<int:user_id>/', views.user_details, name='user_details'),
]