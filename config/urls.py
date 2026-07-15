from django.contrib import admin
from django.urls import path
from posts.views import post_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', post_list),
]