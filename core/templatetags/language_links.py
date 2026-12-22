from django import template
from django.urls import translate_url

register = template.Library()


@register.simple_tag(takes_context=True)
def language_url(context, language):
    """URL de la pagina actual en otro idioma."""
    return translate_url(context['request'].get_full_path(), language)


@register.simple_tag(takes_context=True)
def absolute_url(context, url):
    """URL completa, con dominio. Las que ya la traen (S3) no cambian."""
    return context['request'].build_absolute_uri(url)
