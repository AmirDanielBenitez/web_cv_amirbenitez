from django.utils.functional import SimpleLazyObject

from contact.models import ContactData
from resume.models import PersonalData


def site(request):
    """Datos de la barra, el pie y las metaetiquetas. Solo consultan la BD si se usan."""
    return {
        'personal_data': SimpleLazyObject(PersonalData.get_solo),
        'contact_data': SimpleLazyObject(ContactData.get_solo),
    }
