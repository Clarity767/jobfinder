from django.urls import path
from .views import (
    home,
    vacancies,
    vacancy_create,
    VacancyDetailView,
    VacancyUpdateView,
    VacancyDeleteView,
    parse_jooble_view,
)

urlpatterns = [
    path('', vacancies, name='vacancies'),

    path('add/', vacancy_create, name='add_vacancy'),

    path('<int:pk>/', VacancyDetailView.as_view(), name='detail'),

    path('delete/<int:pk>/', VacancyDeleteView.as_view(), name='delete'),
    path('update/<int:pk>/', VacancyUpdateView.as_view(), name='update'),

    path('parse/', parse_jooble_view, name='parse_job'),
]