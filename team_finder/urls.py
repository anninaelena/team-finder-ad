from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from users import views as users_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('projects.urls')),
    path('users/', include('users.urls', namespace='users')),

    # Алиасы без namespace — для {% url 'login' %} и т.п. в стартовых шаблонах
    path('register/', users_views.register, name='register'),
    path('login/', users_views.login_view, name='login'),
    path('logout/', users_views.logout_view, name='logout'),
    path('users/list/', users_views.participants, name='participants'),
    path('users/edit_profile/', users_views.edit_profile, name='edit_profile'),
    path('users/change_password/', users_views.change_password, name='change_password'),
    path('users/<int:user_id>/', users_views.user_details, name='user_details'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)