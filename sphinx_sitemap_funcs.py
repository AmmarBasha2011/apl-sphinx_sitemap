"""مولّد تلقائياً — مكتبة sphinx_sitemap لـ APL.

مكتبة sphinx_sitemap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_sitemap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_SITEMAP_FUNCS = {
    "مكتبة_أضف_هتمل_لينك": "sphinx_sitemap.add_html_link",
    "مكتبة_إنشاء_سيتيماب": "sphinx_sitemap.create_sitemap",
    "مكتبة_جلب_لوكاليس": "sphinx_sitemap.get_locales",
    "مكتبة_ريكورد_بويلدير_نوع": "sphinx_sitemap.record_builder_type",
    "مكتبة_سيتوب": "sphinx_sitemap.setup",
    "مكتبة_هريفلانج_فورماتير": "sphinx_sitemap.hreflang_formatter",
    "مكتبة_هل_يكسكلوديد": "sphinx_sitemap.is_excluded",
}

SPHINX_SITEMAP_CONSTS = {
}

IMPORT_MODULES = ['sphinx_sitemap']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_sitemap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_SITEMAP_HELP = [
    "# sphinx_sitemap - مكتبة sphinx_sitemap للغة APL",
]

_SPHINX_SITEMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_sitemap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_SITEMAP_CONSTS:
        return SPHINX_SITEMAP_CONSTS[word]
    if word in SPHINX_SITEMAP_FUNCS:
        return SPHINX_SITEMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_SITEMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_SITEMAP_TOKEN.sub(_sphinx_sitemap_replace, text)
