from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('analyze/', views.analyze_page, name='analyze'),
    path('logs/', views.logs_page, name='logs'),
    path('api/predict/', views.predict_api, name='predict_api'),
    path('api/simulate/', views.live_simulate, name='live_simulate'),
    path('api/stats/', views.get_stats, name='get_stats'),
]
