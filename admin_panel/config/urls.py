from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Управление магазином"

admin.site.site_title = "Админ панель магазинаы"

admin.site.index_title = "добро пожаловать в админ панель магазина"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('store.urls')),
]
