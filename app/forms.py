from django import forms
from .models import Lesson

class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = '__all__'
        widgets = {
            'time': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time',
            }),
            'end': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time',
            }),
        }
