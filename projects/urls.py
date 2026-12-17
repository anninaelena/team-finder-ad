from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='project_list')),
    path('project/list/', views.project_list, name='project_list'),
    path('projects/favorites/', views.favorite_projects, name='favorite_projects'),
    path('projects/create-project/', views.create_project, name='create_project'),
    path('projects/<int:project_id>/', views.project_details, name='project_details'),
    path('projects/<int:project_id>/edit/', views.edit_project, name='edit_project'),
    path('projects/<int:project_id>/complete/', views.complete_project, name='complete_project'),
    path('projects/<int:project_id>/toggle-participate/', views.toggle_participate, name='toggle_participate'),
    path('projects/<int:project_id>/toggle-favorite/', views.toggle_favorite, name='toggle_favorite'),
]