from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, SelectField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Length, Email, ValidationError


EVENT_CATEGORIES = [
    ('', '--- Оберіть категорію ---'),
    ('conference', 'Конференція'),
    ('workshop', 'Воркшоп'),
    ('meetup', 'Мітап'),
    ('hackathon', 'Хакатон'),
    ('webinar', 'Вебінар'),
]


class EventRegistrationForm(FlaskForm):
    name = StringField(
        "Ім'я та прізвище",
        validators=[
            DataRequired(message="Поле обов'язкове для заповнення"),
            Length(min=3, max=100, message='Від 3 до 100 символів'),
        ],
        render_kw={'placeholder': 'Іван Петренко'},
    )
    email = EmailField(
        'Електронна пошта',
        validators=[
            DataRequired(message="Поле обов'язкове для заповнення"),
            Email(message='Некоректний формат email'),
        ],
        render_kw={'placeholder': 'ivan@example.com'},
    )
    category = SelectField(
        'Категорія події',
        choices=EVENT_CATEGORIES,
        validators=[DataRequired(message='Оберіть категорію події')],
    )
    message = TextAreaField(
        'Додаткове повідомлення',
        validators=[
            DataRequired(message="Поле обов'язкове для заповнення"),
            Length(min=10, max=500, message='Від 10 до 500 символів'),
        ],
        render_kw={'rows': 4, 'placeholder': 'Розкажіть про себе...'},
    )
    agree = BooleanField(
        'Погоджуюсь з умовами участі',
        validators=[DataRequired(message='Необхідно прийняти умови участі')],
    )

    def validate_name(self, field):
        words = field.data.strip().split()
        if len(words) < 2:
            raise ValidationError("Введіть ім'я та прізвище (мінімум два слова)")
        if any(char.isdigit() for char in field.data):
            raise ValidationError("Ім'я не повинно містити цифри")

    def validate_message(self, field):
        word_count = len(field.data.strip().split())
        if word_count < 3:
            raise ValidationError(
                f'Повідомлення має містити щонайменше 3 слова (зараз: {word_count})'
            )

    def validate_category(self, field):
        if not field.data:
            raise ValidationError('Оберіть категорію події')