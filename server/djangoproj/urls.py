from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings

react_app = TemplateView.as_view(template_name="index.html")

urlpatterns = [
    path('admin/', admin.site.urls),

    # Django API
    path('djangoapp/', include('djangoapp.urls')),

    # React pages
    path('', react_app),
    path('login', react_app),
    path('register', react_app),
    path('dealer/<int:dealer_id>', react_app),
    path('postreview/<int:dealer_id>', react_app),

] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)