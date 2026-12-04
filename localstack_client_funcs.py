"""مولّد تلقائياً — مكتبة localstack_client لـ APL.

مكتبة localstack_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية localstack_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOCALSTACK_CLIENT_FUNCS = {
    "لوكالستاك_كلينت_إعداد_بارس_لوكالستاك_هوست": "localstack_client.config.parse_localstack_host",
    "لوكالستاك_كلينت_إعداد_جلب_سيرفيك_بورت": "localstack_client.config.get_service_port",
    "لوكالستاك_كلينت_إعداد_جلب_سيرفيك_بورتس": "localstack_client.config.get_service_ports",
    "لوكالستاك_كلينت_إعداد_جلب_سيرفيك_يندبوينت": "localstack_client.config.get_service_endpoint",
    "لوكالستاك_كلينت_إعداد_جلب_سيرفيك_يندبوينتس": "localstack_client.config.get_service_endpoints",
    "لوكالستاك_كلينت_باتش_باتش_يكسباند_هوست_بريفيكس": "localstack_client.patch.patch_expand_host_prefix",
    "لوكالستاك_كلينت_باتش_ديسابل_لوكال_يندبوينتس": "localstack_client.patch.disable_local_endpoints",
    "لوكالستاك_كلينت_باتش_ينابل_لوكال_يندبوينتس": "localstack_client.patch.enable_local_endpoints",
    "لوكالستاك_كلينت_سيسيون_ريساورك": "localstack_client.session.resource",
    "لوكالستاك_كلينت_سيسيون_سيسيون": "localstack_client.session.Session",
    "لوكالستاك_كلينت_سيسيون_سيسيون_جلب_كريدينتيالس": "localstack_client.session.Session.get_credentials",
    "لوكالستاك_كلينت_سيسيون_سيسيون_ريساورك": "localstack_client.session.Session.resource",
    "لوكالستاك_كلينت_سيسيون_سيسيون_كلينت": "localstack_client.session.Session.client",
    "لوكالستاك_كلينت_سيسيون_كلينت": "localstack_client.session.client",
}

LOCALSTACK_CLIENT_CONSTS = {
    "لوكالستاك_كلينت_إعداد_افتراضي_EDGE_PORT": "localstack_client.config.DEFAULT_EDGE_PORT",
    "لوكالستاك_كلينت_باتش_افتراضي_اكسيس_KEY_ID": "localstack_client.patch.DEFAULT_ACCESS_KEY_ID",
    "لوكالستاك_كلينت_باتش_افتراضي_سيكريت_اكسيس_KEY": "localstack_client.patch.DEFAULT_SECRET_ACCESS_KEY",
}

IMPORT_MODULES = ['localstack_client', 'localstack_client.config', 'localstack_client.patch', 'localstack_client.session']
IMPORT_CHECK = r"(?<![\w.])(?:localstack_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOCALSTACK_CLIENT_HELP = [
    "# localstack_client - مكتبة localstack_client للغة APL",
]

_LOCALSTACK_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _localstack_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOCALSTACK_CLIENT_CONSTS:
        return LOCALSTACK_CLIENT_CONSTS[word]
    if word in LOCALSTACK_CLIENT_FUNCS:
        return LOCALSTACK_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOCALSTACK_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOCALSTACK_CLIENT_TOKEN.sub(_localstack_client_replace, text)
