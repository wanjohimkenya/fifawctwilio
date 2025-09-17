from django.urls import path
from .views import HomePageView

app_name = 'afcon'
urlpatterns = [
    path('', HomePageView.as_view(), name='index'),
]