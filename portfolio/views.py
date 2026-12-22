from django.views.generic import DetailView, ListView

from .models import Project


class PorfolioPage(ListView):
    template_name = 'portfolio/portfolio_page.html'
    context_object_name = 'projects'

    def get_queryset(self):
        return Project.objects.for_display()


class ProjectDetailPage(DetailView):
    template_name = 'portfolio/project_detail_page.html'
    context_object_name = 'project'
    pk_url_kwarg = 'id'

    def get_queryset(self):
        return Project.objects.for_display()
