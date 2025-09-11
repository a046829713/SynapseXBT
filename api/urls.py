from django.urls import path
from . import views

urlpatterns = [
    path('backtest/', views.run_backtest_view, name='run_backtest'),
]