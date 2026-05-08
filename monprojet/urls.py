from django.contrib import admin
from django.urls import path
from blog.views import home  # Vérifie bien cette ligne

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Vérifie que les guillemets sont vides
]