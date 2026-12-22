import logging

from django import template
from django.core.cache import cache
from django.utils.html import format_html

logger = logging.getLogger(__name__)
register = template.Library()


@register.simple_tag
def image_size(image):
    """Atributos width y height de una imagen, para que la pagina no salte al cargar.

    Leer el tamano abre el archivo (con S3, una descarga), por eso se guarda en cache.
    """
    key = f'image-size:{image.name}'.replace(' ', '_')
    size = cache.get(key)
    if size is None:
        try:
            size = (image.width, image.height)
        except Exception:  # sin archivo o sin S3: la pagina se muestra igual
            logger.warning('No se pudo leer el tamano de %s', image.name, exc_info=True)
            return ''
        cache.set(key, size, None)
    return format_html('width="{}" height="{}"', *size)
