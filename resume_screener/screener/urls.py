from django.urls import path
from screener.views import upload_view, results_view, dashboard, all_resumes, jobs, reports

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('resumes/', all_resumes, name='resumes'),
    path('jobs/', jobs, name='jobs'),
    path('reports/', reports, name='reports'),
]