from django.urls import path

from app.views import View1, View2, View3

urlpatterns = [
    path('', View1.as_view(), name='add_lesson'),
    path('page2/', View2.as_view(), name='page2'),
    path('page3/', View3.as_view(), name='page3'),
]