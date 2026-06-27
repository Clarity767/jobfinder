from django.contrib import admin
from django.urls import path, include
from vacancies.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('vacancies/', include('vacancies.urls')),
]