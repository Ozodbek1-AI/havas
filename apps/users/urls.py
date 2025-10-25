from django.urls import path

from apps.users.views import SendCodeAPIView, VerifyCodeAPIView

app_name = 'users'

urlpatterns = [
    path('send-sms/',SendCodeAPIView.as_view(),name='send-sms'),
    path('verify-sms/',VerifyCodeAPIView.as_view(),name='verify-sms'),
]