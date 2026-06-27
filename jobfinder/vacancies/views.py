from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from django.views.generic import DetailView, UpdateView, DeleteView
from django.contrib import messages

from .models import Vacancies
from .forms import VacanciesForm
from .services import parse_job


def home(request):
    return render(request, 'vacancies/index.html')


def vacancies(request):
    qs = Vacancies.objects.all().order_by('-id')

    search = request.GET.get('q')

    if search:
        qs = qs.filter(title__icontains=search)

    paginator = Paginator(qs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request, 
        'vacancies/vacancies.html', 
        {'page_obj': page_obj,}
    )



def vacancy_create(request):
    error = ''

    if request.method == 'POST':
        form = VacanciesForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('vacancies')

        error = 'Форма не валідна'

    else:
        form = VacanciesForm()

    return render(request, 'vacancies/add_vacancy.html', {
        'form': form,
        'error': error
    })


class VacancyDetailView(DetailView):
    model = Vacancies
    template_name = 'vacancies/detail.html'
    context_object_name = 'vacancy'


class VacancyUpdateView(UpdateView):
    model = Vacancies
    form_class = VacanciesForm
    template_name = 'vacancies/add_vacancy.html'
    success_url = reverse_lazy('vacancies')


class VacancyDeleteView(DeleteView):
    model = Vacancies
    template_name = 'vacancies/delete.html'
    success_url = reverse_lazy('vacancies')



def parse_jooble_view(request):
    added = parse_job()

    messages.success(
        request,
        f"Додано нових вакансій: {added}"
    )

    return redirect('vacancies')