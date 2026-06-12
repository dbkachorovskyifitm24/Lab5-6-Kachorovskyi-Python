from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EventRegistrationForm
import datetime


SAMPLE_EVENTS = [
    {
        'id': 1,
        'title': 'PyCon Ukraine 2025',
        'category': 'Конференція',
        'date': '2025-09-15',
        'location': 'Київ',
        'seats': 300,
        'description': 'Найбільша Python-конференція в Україні.',
    },
    {
        'id': 2,
        'title': 'Django Workshop для початківців',
        'category': 'Воркшоп',
        'date': '2025-07-20',
        'location': 'Харків',
        'seats': 30,
        'description': 'Практичний воркшоп з Django для початківців.',
    },
    {
        'id': 3,
        'title': 'Flask Meetup Kyiv',
        'category': 'Мітап',
        'date': '2025-08-05',
        'location': 'Київ',
        'seats': 50,
        'description': 'Щомісячний мітап Flask-спільноти.',
    },
    {
        'id': 4,
        'title': 'AI Hackathon Ukraine',
        'category': 'Хакатон',
        'date': '2025-10-01',
        'location': 'Дніпро',
        'seats': 120,
        'description': '48-годинний хакатон зі штучного інтелекту.',
    },
]


def index(request):
    context = {
        'page_title': 'Головна сторінка',
        'site_name': 'EventHub',
        'total_events': len(SAMPLE_EVENTS),
        'events': SAMPLE_EVENTS[:3],
        'current_year': datetime.date.today().year,
        'welcome_text': (
            'Ласкаво просимо до платформи реєстрації на IT-події України. '
            'Знаходьте цікаві конференції, воркшопи та мітапи.'
        ),
    }
    return render(request, 'events/index.html', context)


def events_list(request):
    context = {
        'page_title': 'Список подій',
        'events': SAMPLE_EVENTS,
        'total': len(SAMPLE_EVENTS),
        'current_year': datetime.date.today().year,
    }
    return render(request, 'events/events_list.html', context)


def register(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            category = form.cleaned_data['category']
            messages.success(
                request,
                f'✔ Реєстрацію успішно завершено! Вітаємо, {name}! '
                f'Вас зареєстровано на подію категорії «{category}».'
            )
            return redirect('index')
        else:
            messages.error(request, '⚠ Будь ласка, виправте помилки у формі.')
    else:
        form = EventRegistrationForm()

    context = {
        'page_title': 'Реєстрація на подію',
        'form': form,
        'current_year': datetime.date.today().year,
    }
    return render(request, 'events/register.html', context)


def success(request):
    context = {
        'page_title': 'Реєстрацію завершено',
        'current_year': datetime.date.today().year,
    }
    return render(request, 'events/success.html', context)