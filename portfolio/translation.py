from modeltranslation.translator import register, TranslationOptions
from .models import Project, ProjectContent


@register(Project)
class ProjectTranslationOptions(TranslationOptions):
    fields = ('short_description', 'description')


@register(ProjectContent)
class ProjectContentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')
