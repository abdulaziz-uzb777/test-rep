from django.shortcuts import render, redirect
from django.views import View
from app.models import Lesson
from app.serializers import LessonSerializer
from app.forms import LessonForm
from rest_framework.viewsets import ModelViewSet

from django.shortcuts import render, redirect
from .forms import LessonForm
from .models import Lesson

class View1(View):
    def get(self, request):
        form = LessonForm()
        return render(request, 'index.html', {'form': form})
    def post(self, request):
        if request.method == 'POST':
            form = LessonForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('page2')
        else:
            form = LessonForm()
        return render(request, 'index.html', {'form': form})

class View2(View):
    def get(self, request):
        lessons = Lesson.objects.all()
        return render(request, 'page2.html', {'lessons': lessons})
    
class View3(View):
    def get(self, request):
        return render(request, 'page3.html')

class LessonViewSet(ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

# Create your views here.
