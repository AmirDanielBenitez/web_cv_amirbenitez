from django.views.generic.base import TemplateView

from portfolio.models import Project
from resume.models import Education, Experience, SkillCategory


class HomePage(TemplateView):
    template_name = 'core/home_page.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['experiences'] = Experience.objects.order_by('-start_date').prefetch_related('items')
        context['projects'] = Project.objects.for_display()
        context['skill_categories'] = SkillCategory.objects.with_skills()
        context['education'] = Education.objects.all()
        return context
