from django import forms
from .models import Vacancies


class VacanciesForm(forms.ModelForm):
    class Meta:
        model = Vacancies
        fields = [
            'title',
            'company',
            'location',
            'salary',
            'description',
            'source_url',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название вакансии'
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Компания'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Город / страна'
            }),
            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Зарплата'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Описание вакансии',
                'rows': 5
            }),
            'source_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ссылка на источник (необязательно)'
            }),
        }