from django.urls import path
from .views import upload_sequence
from .views import home_redirect

urlpatterns = [
    path('upload/', upload_sequence, name='upload_sequence'),
    path('', home_redirect),
]
