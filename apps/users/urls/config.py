from django.urls import path
from apps.users.views.config import AppConfigView

urlpatterns = [
    path('app/', AppConfigView.as_view(), name='config-app'),
]
