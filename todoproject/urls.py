from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Todo app
    path('', include('todoapp.urls')),

    # Profiles app
    path('', include('profiles.urls')),

    # Authentication (login/logout/password reset etc.)
    path('accounts/', include('django.contrib.auth.urls')),

    # Logout (explicit fix for your error)
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

# Media files (profile images)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)