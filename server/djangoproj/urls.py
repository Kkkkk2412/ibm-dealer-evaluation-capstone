from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import TemplateView, RedirectView
from django.conf.urls.static import static
from django.conf import settings

react_app = TemplateView.as_view(template_name="index.html")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),

    # About Us page
    path(
        'about',
        RedirectView.as_view(
            url='/static/About.html',
            permanent=False
        ),
        name='about'
    ),

    # Contact Us page
    path(
        'contact',
        RedirectView.as_view(
            url='/static/Contact.html',
            permanent=False
        ),
        name='contact'
    ),

    # React frontend
    path('', react_app),

    re_path(
        r'^(?!admin/|djangoapp/|static/|media/).*$',
        react_app
    ),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)