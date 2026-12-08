"""مولّد تلقائياً — مكتبة nginx_proxy_manager_sdk لـ APL.

مكتبة nginx_proxy_manager_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nginx_proxy_manager_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NGINX_PROXY_MANAGER_SDK_FUNCS = {
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_إنشاء": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.create",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_احذف": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.delete",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_جلب": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.get",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_حدّث": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.update",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_ديسابل": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.disable",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_قائمة": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.list",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_بروكسي_هوستس_API_ينابل": "nginx_proxy_manager_sdk.resources.ProxyHostsAPI.enable",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API": "nginx_proxy_manager_sdk.resources.CertificatesAPI",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_إنشاء": "nginx_proxy_manager_sdk.resources.CertificatesAPI.create",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_احذف": "nginx_proxy_manager_sdk.resources.CertificatesAPI.delete",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_تيست_هتب": "nginx_proxy_manager_sdk.resources.CertificatesAPI.test_http",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_جلب": "nginx_proxy_manager_sdk.resources.CertificatesAPI.get",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_رينيو": "nginx_proxy_manager_sdk.resources.CertificatesAPI.renew",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_سيرتيفيكاتيس_API_قائمة": "nginx_proxy_manager_sdk.resources.CertificatesAPI.list",
    "نجينكس_بروكسي_ماناجير_سدك_فاليداتيون_فاليدات_ادفانسيد_إعداد": "nginx_proxy_manager_sdk.validation.validate_advanced_config",
    "نجينكس_بروكسي_ماناجير_سدك_فاليداتيون_فاليدات_دومين_ناميس": "nginx_proxy_manager_sdk.validation.validate_domain_names",
    "نجينكس_بروكسي_ماناجير_سدك_كلينت_نجينكس_بروكسي_ماناجير_كلينت": "nginx_proxy_manager_sdk.client.NginxProxyManagerClient",
    "نجينكس_بروكسي_ماناجير_سدك_كلينت_نجينكس_بروكسي_ماناجير_كلينت_أغلق": "nginx_proxy_manager_sdk.client.NginxProxyManagerClient.close",
    "نجينكس_بروكسي_ماناجير_سدك_كلينت_نجينكس_بروكسي_ماناجير_كلينت_امسح_كريدينتيالس": "nginx_proxy_manager_sdk.client.NginxProxyManagerClient.clear_credentials",
    "نجينكس_بروكسي_ماناجير_سدك_كلينت_نجينكس_بروكسي_ماناجير_كلينت_ريفريش_توكين": "nginx_proxy_manager_sdk.client.NginxProxyManagerClient.refresh_token",
    "نجينكس_بروكسي_ماناجير_سدك_كلينت_نجينكس_بروكسي_ماناجير_كلينت_لوجين": "nginx_proxy_manager_sdk.client.NginxProxyManagerClient.login",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_اكسيس_قائمة": "nginx_proxy_manager_sdk.models.AccessList",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_بروكسي_هوست": "nginx_proxy_manager_sdk.models.ProxyHost",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_بروكسي_هوست_لوكاتيون": "nginx_proxy_manager_sdk.models.ProxyHostLocation",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_توكين_ريسبونس": "nginx_proxy_manager_sdk.models.TokenResponse",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_سيرتيفيكات": "nginx_proxy_manager_sdk.models.Certificate",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_سيرتيفيكات_ميتا": "nginx_proxy_manager_sdk.models.CertificateMeta",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_سيرتيفيكات_ميتا_إلى_قاموس": "nginx_proxy_manager_sdk.models.CertificateMeta.to_dict",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_سيرتيفيكات_ميتا_فروم_مابينج": "nginx_proxy_manager_sdk.models.CertificateMeta.from_mapping",
    "نجينكس_بروكسي_ماناجير_سدك_موديلس_ونير": "nginx_proxy_manager_sdk.models.Owner",
    "نجينكس_بروكسي_ماناجير_سدك_يكسيبتيونس_ابي_خطأ_بودي": "nginx_proxy_manager_sdk.exceptions.ApiErrorBody",
    "نجينكس_بروكسي_ماناجير_سدك_يكسيبتيونس_اوثينتيكاتيون_خطأ": "nginx_proxy_manager_sdk.exceptions.AuthenticationError",
    "نجينكس_بروكسي_ماناجير_سدك_يكسيبتيونس_تو_عامل_اوث_ريكويريد_خطأ": "nginx_proxy_manager_sdk.exceptions.TwoFactorAuthRequiredError",
    "نجينكس_بروكسي_ماناجير_سدك_يكسيبتيونس_نبم_ابي_خطأ": "nginx_proxy_manager_sdk.exceptions.NpmApiError",
    "نجينكس_بروكسي_ماناجير_سدك_يكسيبتيونس_نجينكس_بروكسي_ماناجير_خطأ": "nginx_proxy_manager_sdk.exceptions.NginxProxyManagerError",
}

NGINX_PROXY_MANAGER_SDK_CONSTS = {
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_CERT_مهلة": "nginx_proxy_manager_sdk.resources.CERT_TIMEOUT",
    "نجينكس_بروكسي_ماناجير_سدك_ريساورسيس_TYPE_تشيكينج": "nginx_proxy_manager_sdk.resources.TYPE_CHECKING",
}

IMPORT_MODULES = ['nginx_proxy_manager_sdk', 'nginx_proxy_manager_sdk.client', 'nginx_proxy_manager_sdk.exceptions', 'nginx_proxy_manager_sdk.models', 'nginx_proxy_manager_sdk.resources', 'nginx_proxy_manager_sdk.validation']
IMPORT_CHECK = r"(?<![\w.])(?:nginx_proxy_manager_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NGINX_PROXY_MANAGER_SDK_HELP = [
    "# nginx_proxy_manager_sdk - مكتبة nginx_proxy_manager_sdk للغة APL",
]

_NGINX_PROXY_MANAGER_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nginx_proxy_manager_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NGINX_PROXY_MANAGER_SDK_CONSTS:
        return NGINX_PROXY_MANAGER_SDK_CONSTS[word]
    if word in NGINX_PROXY_MANAGER_SDK_FUNCS:
        return NGINX_PROXY_MANAGER_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NGINX_PROXY_MANAGER_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NGINX_PROXY_MANAGER_SDK_TOKEN.sub(_nginx_proxy_manager_sdk_replace, text)
