"""مولّد تلقائياً — مكتبة mkdocs_minify_plugin لـ APL.

مكتبة mkdocs_minify_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_minify_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_MINIFY_PLUGIN_FUNCS = {
    "مكدوكس_مينيفي_بلوجين_بلوجين_مي_جديد_بريسيرف_استدعاء_توكينس": "mkdocs_minify_plugin.plugin.my_new_preserve_call_tokens",
    "مكدوكس_مينيفي_بلوجين_بلوجين_مينيفي_بلوجين": "mkdocs_minify_plugin.plugin.MinifyPlugin",
    "مكدوكس_مينيفي_بلوجين_بلوجين_مينيفي_بلوجين_عند_بر_بويلد": "mkdocs_minify_plugin.plugin.MinifyPlugin.on_pre_build",
    "مكدوكس_مينيفي_بلوجين_بلوجين_مينيفي_بلوجين_عند_بوست_باج": "mkdocs_minify_plugin.plugin.MinifyPlugin.on_post_page",
    "مكدوكس_مينيفي_بلوجين_بلوجين_مينيفي_بلوجين_عند_بوست_بويلد": "mkdocs_minify_plugin.plugin.MinifyPlugin.on_post_build",
    "مكدوكس_مينيفي_بلوجين_بلوجين_مينيفي_بلوجين_عند_بوست_تيمبلات": "mkdocs_minify_plugin.plugin.MinifyPlugin.on_post_template",
}

MKDOCS_MINIFY_PLUGIN_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_minify_plugin', 'mkdocs_minify_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_minify_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_MINIFY_PLUGIN_HELP = [
    "# mkdocs_minify_plugin - مكتبة mkdocs_minify_plugin للغة APL",
]

_MKDOCS_MINIFY_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_minify_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_MINIFY_PLUGIN_CONSTS:
        return MKDOCS_MINIFY_PLUGIN_CONSTS[word]
    if word in MKDOCS_MINIFY_PLUGIN_FUNCS:
        return MKDOCS_MINIFY_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_MINIFY_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_MINIFY_PLUGIN_TOKEN.sub(_mkdocs_minify_plugin_replace, text)
