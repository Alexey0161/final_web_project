
from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('', views.index, name='index'),
    path('average/', views.index_1, name='index_1'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


