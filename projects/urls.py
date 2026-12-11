from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('projects/<int:project_id>/', views.project_detail, name='project_detail'),
    path('projects/create-project/', views.create_project, name='create_project'),
    path('projects/<int:project_id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]