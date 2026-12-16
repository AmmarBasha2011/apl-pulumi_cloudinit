"""مولّد تلقائياً — مكتبة pulumi_cloudinit لـ APL.

مكتبة pulumi_cloudinit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulumi_cloudinit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULUMI_CLOUDINIT_FUNCS = {
    "بولومي_كلاودينيت_إعداد_إعداد": "pulumi_cloudinit.config.Config",
    "بولومي_كلاودينيت_إعداد_إعداد_ارجس": "pulumi_cloudinit.config.ConfigArgs",
    "بولومي_كلاودينيت_إعداد_إعداد_جلب": "pulumi_cloudinit.config.Config.get",
    "بولومي_كلاودينيت_اوتبوتس_إعداد_جزء": "pulumi_cloudinit.outputs.ConfigPart",
    "بولومي_كلاودينيت_اوتبوتس_إعداد_جزء_جلب": "pulumi_cloudinit.outputs.ConfigPart.get",
    "بولومي_كلاودينيت_اوتبوتس_جلب_إعداد_جزء_نتيجة": "pulumi_cloudinit.outputs.GetConfigPartResult",
    "بولومي_كلاودينيت_بروفيدير_بروفيدير": "pulumi_cloudinit.provider.Provider",
    "بولومي_كلاودينيت_بروفيدير_بروفيدير_ارجس": "pulumi_cloudinit.provider.ProviderArgs",
    "بولومي_كلاودينيت_بروفيدير_بروفيدير_تيرافورم_إعداد": "pulumi_cloudinit.provider.Provider.terraform_config",
}

PULUMI_CLOUDINIT_CONSTS = {
}

IMPORT_MODULES = ['pulumi_cloudinit', 'pulumi_cloudinit.config', 'pulumi_cloudinit.get_config', 'pulumi_cloudinit.outputs', 'pulumi_cloudinit.provider']
IMPORT_CHECK = r"(?<![\w.])(?:pulumi_cloudinit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULUMI_CLOUDINIT_HELP = [
    "# pulumi_cloudinit - مكتبة pulumi_cloudinit للغة APL",
]

_PULUMI_CLOUDINIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulumi_cloudinit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULUMI_CLOUDINIT_CONSTS:
        return PULUMI_CLOUDINIT_CONSTS[word]
    if word in PULUMI_CLOUDINIT_FUNCS:
        return PULUMI_CLOUDINIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULUMI_CLOUDINIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULUMI_CLOUDINIT_TOKEN.sub(_pulumi_cloudinit_replace, text)
