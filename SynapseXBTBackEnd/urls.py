from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 將所有 /api/ 路徑的請求都導向到 api app 的 urls.py
    path('api/', include('api.urls')),
]