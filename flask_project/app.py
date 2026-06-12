import datetime
from flask import Flask, render_template, redirect, url_for, flash, request
from forms import EventRegistrationForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'flask-lb5-kachorovskyi-secret-key-2024'
app.config['WTF_CSRF_ENABLED'] = True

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


def get_current_year():
    return datetime.date.today().year


@app.context_processor
def inject_year():
    return {'current_year': get_current_year()}


@app.route('/')
def index():
    return render_template(
        'index.html',
        page_title='Головна',
        site_name='EventHub',
        total_events=len(SAMPLE_EVENTS),
        events=SAMPLE_EVENTS[:3],
        welcome_text=(
            'Ласкаво просимо до платформи реєстрації на IT-події України. '
            'Знаходьте цікаві конференції, воркшопи та мітапи.'
        ),
    )


@app.route('/events/')
def events_list():
    return render_template(
        'events_list.html',
        page_title='Список подій',
        events=SAMPLE_EVENTS,
        total=len(SAMPLE_EVENTS),
        # Демонстрація Jinja2: арифметичний вираз у шаблоні
        avg_seats=sum(e['seats'] for e in SAMPLE_EVENTS) // len(SAMPLE_EVENTS),
    )


@app.route('/register/', methods=['GET', 'POST'])
def register():
    form = EventRegistrationForm()
    if form.validate_on_submit():
        name = form.name.data
        category = dict(form.category.choices).get(form.category.data, '')
        flash(
            f'✔ Реєстрацію успішно завершено! Вітаємо, {name}! '
            f'Вас зареєстровано на подію категорії «{category}».',
            'success'
        )
        return redirect(url_for('index'))

    if request.method == 'POST':
        flash('⚠ Будь ласка, виправте помилки у формі.', 'error')

    return render_template(
        'register.html',
        page_title='Реєстрація на подію',
        form=form,
    )


@app.route('/success/')
def success():
    return render_template('success.html', page_title='Реєстрацію завершено')


if __name__ == '__main__':
    app.run(debug=True, port=5000)