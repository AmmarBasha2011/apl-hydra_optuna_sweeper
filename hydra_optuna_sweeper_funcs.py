"""مولّد تلقائياً — مكتبة hydra_optuna_sweeper لـ APL.

مكتبة hydra_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hydra_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYDRA_OPTUNA_SWEEPER_FUNCS = {
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_MOTPE_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.MOTPESamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_TPE_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.TPESamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_جريد_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.GridSamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_ديريكتيون": "hydra_plugins.hydra_optuna_sweeper.config.Direction",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_ديستريبوتيون_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.DistributionConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_ديستريبوتيون_نوع": "hydra_plugins.hydra_optuna_sweeper.config.DistributionType",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.SamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_عشوائي_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.RandomSamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_كما_يس_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.CmaEsSamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_نسجي_سامبلير_إعداد": "hydra_plugins.hydra_optuna_sweeper.config.NSGAIISamplerConfig",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_وبتونا_سويبير_كونف": "hydra_plugins.hydra_optuna_sweeper.config.OptunaSweeperConf",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_وبتونا_سويبير_وبتونا_سويبير": "hydra_plugins.hydra_optuna_sweeper.optuna_sweeper.OptunaSweeper",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_وبتونا_سويبير_وبتونا_سويبير_سويب": "hydra_plugins.hydra_optuna_sweeper.optuna_sweeper.OptunaSweeper.sweep",
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_وبتونا_سويبير_وبتونا_سويبير_سيتوب": "hydra_plugins.hydra_optuna_sweeper.optuna_sweeper.OptunaSweeper.setup",
}

HYDRA_OPTUNA_SWEEPER_CONSTS = {
    "هيدرا_بلوجينس_هيدرا_وبتونا_سويبير_إعداد_ميسينج": "hydra_plugins.hydra_optuna_sweeper.config.MISSING",
}

IMPORT_MODULES = ['hydra_plugins', 'hydra_plugins.hydra_optuna_sweeper.config', 'hydra_plugins.hydra_optuna_sweeper.optuna_sweeper']
IMPORT_CHECK = r"(?<![\w.])(?:hydra_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYDRA_OPTUNA_SWEEPER_HELP = [
    "# hydra_optuna_sweeper - مكتبة hydra_plugins للغة APL",
]

_HYDRA_OPTUNA_SWEEPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hydra_optuna_sweeper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYDRA_OPTUNA_SWEEPER_CONSTS:
        return HYDRA_OPTUNA_SWEEPER_CONSTS[word]
    if word in HYDRA_OPTUNA_SWEEPER_FUNCS:
        return HYDRA_OPTUNA_SWEEPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYDRA_OPTUNA_SWEEPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYDRA_OPTUNA_SWEEPER_TOKEN.sub(_hydra_optuna_sweeper_replace, text)
