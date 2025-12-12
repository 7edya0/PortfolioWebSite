from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView

from app.form import GeeksForm
from app.models import Portfolio, Comment, Service


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['portfolios'] = Portfolio.objects.all()
        context['comments'] = Comment.objects.all()
        context['services'] = Service.objects.all()
        # context['contacts'] = CreateContact.objects.all()
        return context

class CreateContact(CreateView):
    template_name = "create_contact.html"
    form_class = GeeksForm
    success_url = reverse_lazy('index')

class ContactView(TemplateView):
    template_name = 'create_contact.html'