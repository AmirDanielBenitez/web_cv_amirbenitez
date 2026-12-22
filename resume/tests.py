from django.test import SimpleTestCase

from .models import ExperienceItem


class ExperienceItemTextTests(SimpleTestCase):
    def test_double_asterisks_become_bold(self):
        item = ExperienceItem(text_en="Built the **mobile app** and **API**.")
        self.assertEqual(
            item.text_html(),
            "Built the <strong>mobile app</strong> and <strong>API</strong>.",
        )

    def test_html_is_escaped(self):
        item = ExperienceItem(text_en="<script>x</script> **<b>**")
        self.assertEqual(
            item.text_html(),
            "&lt;script&gt;x&lt;/script&gt; <strong>&lt;b&gt;</strong>",
        )
