from django import forms


EVENT_CATEGORIES = [
    ('', '--- Оберіть категорію ---'),
    ('conference', 'Конференція'),
    ('workshop', 'Воркшоп'),
    ('meetup', 'Мітап'),
    ('hackathon', 'Хакатон'),
    ('webinar', 'Вебінар'),
]


class EventRegistrationForm(forms.Form):
    name = forms.CharField(
        label="Ім'я та прізвище",
        min_length=3,
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': "Іван Петренко"}),
    )
    email = forms.EmailField(
        label='Електронна пошта',
        widget=forms.EmailInput(attrs={'placeholder': 'ivan@example.com'}),
    )
    category = forms.ChoiceField(
        label='Категорія події',
        choices=EVENT_CATEGORIES,
    )
    message = forms.CharField(
        label='Додаткове повідомлення',
        min_length=10,
        max_length=500,
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Розкажіть про себе...'}),
    )
    agree = forms.BooleanField(
        label='Погоджуюсь з умовами участі',
        error_messages={'required': 'Необхідно прийняти умови участі'},
    )

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        words = name.split()
        if len(words) < 2:
            raise forms.ValidationError(
                "Введіть ім'я та прізвище (мінімум два слова)"
            )
        if any(char.isdigit() for char in name):
            raise forms.ValidationError(
                "Ім'я не повинно містити цифри"
            )
        return name

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        word_count = len(message.split())
        if word_count < 3:
            raise forms.ValidationError(
                f'Повідомлення має містити щонайменше 3 слова (зараз: {word_count})'
            )
        return message

    def clean_category(self):
        category = self.cleaned_data.get('category')
        if not category:
            raise forms.ValidationError('Оберіть категорію події')
        return category