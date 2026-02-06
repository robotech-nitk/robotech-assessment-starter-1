from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('internal-v1-secret-admin/', admin.site.urls),

    # ✅ APIs (mount each app separately)
    path('api/users/', include('users.urls')),
    path('api/projects/', include('projects.urls')),
    path('api/events/', include('events.urls')),
    path('api/core/', include('core.urls')),
    path('api/quizzes/', include('quizzes.urls')),
    path('api/recruitment/', include('recruitment.urls')),
    path('api/attendance/', include('attendance.urls')),

    # ✅ Quiz UI (NOT under /api)
    path('', include('quizzes.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
