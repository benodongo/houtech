from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns =[
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),
    path('projects', views.projects, name='projects'),
    path('services', views.services, name='services'),
    path('team', views.team, name='team'),
    path('gallery', views.gallery, name='gallery'),
    path('team_detail/<int:pk>/', views.team_detail, name='team_detail'),
    path('contact-success/', views.contact_success, name='contact_success'),
    path('project_detail/<int:pk>/', views.project_detail, name='project_detail'),
]
urlpatterns +=static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns +=static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)