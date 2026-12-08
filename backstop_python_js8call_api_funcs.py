"""مولّد تلقائياً — مكتبة backstop_python_js8call_api لـ APL.

مكتبة JS8CallAPI للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية JS8CallAPI، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BACKSTOP_PYTHON_JS8CALL_API_FUNCS = {
    "JS_8_استدعاء_API_جريد_وتيلس_لات_لون_إلى_جريد_سكوار": "JS8CallAPI.grid_utils.lat_lon_to_grid_square",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API": "JS8CallAPI.core.JS8CallAPI",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_أغلق": "JS8CallAPI.core.JS8CallAPI.close",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_بينج": "JS8CallAPI.core.JS8CallAPI.ping",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_استدعاء_اكتيفيتي": "JS8CallAPI.core.JS8CallAPI.get_call_activity",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_باند_اكتيفيتي": "JS8CallAPI.core.JS8CallAPI.get_band_activity",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_تكس_نص": "JS8CallAPI.core.JS8CallAPI.get_tx_text",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_جبس_جريد_سكوار": "JS8CallAPI.core.JS8CallAPI.get_gps_grid_square",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_جريد": "JS8CallAPI.core.JS8CallAPI.get_grid",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_ركس_نص": "JS8CallAPI.core.JS8CallAPI.get_rx_text",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_سبيد": "JS8CallAPI.core.JS8CallAPI.get_speed",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_ستاتوس": "JS8CallAPI.core.JS8CallAPI.get_status",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_ستاتيون_معلومات": "JS8CallAPI.core.JS8CallAPI.get_station_info",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_سيليكتيد_استدعاء": "JS8CallAPI.core.JS8CallAPI.get_selected_call",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_فريكوينسي": "JS8CallAPI.core.JS8CallAPI.get_frequency",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_كالسيجن": "JS8CallAPI.core.JS8CallAPI.get_callsign",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_جلب_ينبوكس_ميساجيس": "JS8CallAPI.core.JS8CallAPI.get_inbox_messages",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ريس_نافذة": "JS8CallAPI.core.JS8CallAPI.raise_window",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ستور_ميساج": "JS8CallAPI.core.JS8CallAPI.store_message",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_سيند_ميساج": "JS8CallAPI.core.JS8CallAPI.send_message",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_سيند_ميساج_نص": "JS8CallAPI.core.JS8CallAPI.send_message_text",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_تكس_نص": "JS8CallAPI.core.JS8CallAPI.set_tx_text",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_جريد": "JS8CallAPI.core.JS8CallAPI.set_grid",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_سبيد": "JS8CallAPI.core.JS8CallAPI.set_speed",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_ستاتوس": "JS8CallAPI.core.JS8CallAPI.set_status",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_ستاتيون_معلومات": "JS8CallAPI.core.JS8CallAPI.set_station_info",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_ضبط_فريكوينسي": "JS8CallAPI.core.JS8CallAPI.set_frequency",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_كونيكت": "JS8CallAPI.core.JS8CallAPI.connect",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_كونيكت_جبس": "JS8CallAPI.core.JS8CallAPI.connect_gps",
}

BACKSTOP_PYTHON_JS8CALL_API_CONSTS = {
    "JS_8_استدعاء_API_JS8_FAST": "JS8CallAPI.JS8_FAST",
    "JS_8_استدعاء_API_JS8_SLOW": "JS8CallAPI.JS8_SLOW",
    "JS_8_استدعاء_API_JS8_TURBO": "JS8CallAPI.JS8_TURBO",
    "JS_8_استدعاء_API_JS8_ULTRA": "JS8CallAPI.JS8_ULTRA",
    "JS_8_استدعاء_API_JS8_نورمال": "JS8CallAPI.JS8_NORMAL",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_JS8_FAST": "JS8CallAPI.core.JS8CallAPI.JS8_FAST",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_JS8_SLOW": "JS8CallAPI.core.JS8CallAPI.JS8_SLOW",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_JS8_TURBO": "JS8CallAPI.core.JS8CallAPI.JS8_TURBO",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_JS8_ULTRA": "JS8CallAPI.core.JS8CallAPI.JS8_ULTRA",
    "JS_8_استدعاء_API_كور_JS_8_استدعاء_API_JS8_نورمال": "JS8CallAPI.core.JS8CallAPI.JS8_NORMAL",
}

IMPORT_MODULES = ['JS8CallAPI', 'JS8CallAPI.core', 'JS8CallAPI.grid_utils']
IMPORT_CHECK = r"(?<![\w.])(?:JS8CallAPI)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BACKSTOP_PYTHON_JS8CALL_API_HELP = [
    "# backstop_python_js8call_api - مكتبة JS8CallAPI للغة APL",
]

_BACKSTOP_PYTHON_JS8CALL_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _backstop_python_js8call_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BACKSTOP_PYTHON_JS8CALL_API_CONSTS:
        return BACKSTOP_PYTHON_JS8CALL_API_CONSTS[word]
    if word in BACKSTOP_PYTHON_JS8CALL_API_FUNCS:
        return BACKSTOP_PYTHON_JS8CALL_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BACKSTOP_PYTHON_JS8CALL_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BACKSTOP_PYTHON_JS8CALL_API_TOKEN.sub(_backstop_python_js8call_api_replace, text)
