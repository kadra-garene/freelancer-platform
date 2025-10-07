from django.urls import path
from. import views
app_name = 'freelancer'
urlpatterns = [
    path('freelancer_dashboard/', views.freelancer_dashboard, name='freelancer_dashboard'),
    path('profile/', views.edit_profile, name='edit_profile'),
    path('browse-jobs/', views.browse_jobs, name='browse_jobs'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/', views.jobs_list, name="jobs_list"),
    path('apply_jobs/<int:job_id>/', views.apply_jobs, name='apply_jobs'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('search/', views.search_jobs, name='search_jobs'),
 ]