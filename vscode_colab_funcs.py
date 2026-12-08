"""مولّد تلقائياً — مكتبة vscode_colab لـ APL.

مكتبة vscode_colab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vscode_colab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VSCODE_COLAB_FUNCS = {
    "فسكود_كولاب_تيمبلاتينج_ريندير_جيثوب_اوث_تيمبلات": "vscode_colab.templating.render_github_auth_template",
    "فسكود_كولاب_تيمبلاتينج_ريندير_فسكود_كونيكتيون_تيمبلات": "vscode_colab.templating.render_vscode_connection_template",
    "فسكود_كولاب_سيرفير_دونلود_فسكود_كلي": "vscode_colab.server.download_vscode_cli",
    "فسكود_كولاب_سيرفير_ديسبلي_جيثوب_اوث_لينك": "vscode_colab.server.display_github_auth_link",
    "فسكود_كولاب_سيرفير_ديسبلي_فسكود_كونيكتيون_خيارات": "vscode_colab.server.display_vscode_connection_options",
    "فسكود_كولاب_سيرفير_كونيكت": "vscode_colab.server.connect",
    "فسكود_كولاب_سيرفير_لوجين": "vscode_colab.server.login",
    "فسكود_كولاب_سيستيم_سيستيم": "vscode_colab.system.System",
    "فسكود_كولاب_سيستيم_سيستيم_احذف_دير": "vscode_colab.system.System.remove_dir",
    "فسكود_كولاب_سيستيم_سيستيم_احذف_ملف": "vscode_colab.system.System.remove_file",
    "فسكود_كولاب_سيستيم_سيستيم_اقرأ_باكاج_اسيت": "vscode_colab.system.System.read_package_asset",
    "فسكود_كولاب_سيستيم_سيستيم_اقرأ_ملف": "vscode_colab.system.System.read_file",
    "فسكود_كولاب_سيستيم_سيستيم_اكتب_ملف": "vscode_colab.system.System.write_file",
    "فسكود_كولاب_سيستيم_سيستيم_تشانج_بيرميسيونس": "vscode_colab.system.System.change_permissions",
    "فسكود_كولاب_سيستيم_سيستيم_تشانج_كود": "vscode_colab.system.System.change_cwd",
    "فسكود_كولاب_سيستيم_سيستيم_جلب_ابسولوت_مسار": "vscode_colab.system.System.get_absolute_path",
    "فسكود_كولاب_سيستيم_سيستيم_جلب_بيرميسيونس": "vscode_colab.system.System.get_permissions",
    "فسكود_كولاب_سيستيم_سيستيم_جلب_كود": "vscode_colab.system.System.get_cwd",
    "فسكود_كولاب_سيستيم_سيستيم_جلب_وسير_هوم_دير": "vscode_colab.system.System.get_user_home_dir",
    "فسكود_كولاب_سيستيم_سيستيم_جلب_ينف_فار": "vscode_colab.system.System.get_env_var",
    "فسكود_كولاب_سيستيم_سيستيم_دونلود_ملف": "vscode_colab.system.System.download_file",
    "فسكود_كولاب_سيستيم_سيستيم_دير_يكسيستس": "vscode_colab.system.System.dir_exists",
    "فسكود_كولاب_سيستيم_سيستيم_شغّل_كوماند": "vscode_colab.system.System.run_command",
    "فسكود_كولاب_سيستيم_سيستيم_ماك_ديرس": "vscode_colab.system.System.make_dirs",
    "فسكود_كولاب_سيستيم_سيستيم_مسار_يكسيستس": "vscode_colab.system.System.path_exists",
    "فسكود_كولاب_سيستيم_سيستيم_ملف_يكسيستس": "vscode_colab.system.System.file_exists",
    "فسكود_كولاب_سيستيم_سيستيم_هل_يكسيكوتابل": "vscode_colab.system.System.is_executable",
    "فسكود_كولاب_سيستيم_سيستيم_وهيتش": "vscode_colab.system.System.which",
    "فسكود_كولاب_سيستيم_سيستيم_يكسباند_وسير_مسار": "vscode_colab.system.System.expand_user_path",
    "فسكود_كولاب_كونيكت": "vscode_colab.connect",
    "فسكود_كولاب_لوجير_إعداد_بروباجات_هاندلير": "vscode_colab.logger_config.PropagateHandler",
    "فسكود_كولاب_لوجير_إعداد_بروباجات_هاندلير_يميت": "vscode_colab.logger_config.PropagateHandler.emit",
    "فسكود_كولاب_لوجين": "vscode_colab.login",
    "فسكود_كولاب_وتيلس_سيستيم_وبيراتيون_نتيجة": "vscode_colab.utils.SystemOperationResult",
    "فسكود_كولاب_وتيلس_سيستيم_وبيراتيون_نتيجة_وك": "vscode_colab.utils.SystemOperationResult.Ok",
    "فسكود_كولاب_وتيلس_سيستيم_وبيراتيون_نتيجة_ير": "vscode_colab.utils.SystemOperationResult.Err",
    "فسكود_كولاب_ينفيرونمينت_بروجيكت_سيتوب_سيتوب_بروجيكت_ديريكتوري": "vscode_colab.environment.project_setup.setup_project_directory",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير": "vscode_colab.environment.python_env.PythonEnvManager",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_جلب_بيثون_يكسيكوتابل_مسار": "vscode_colab.environment.python_env.PythonEnvManager.get_python_executable_path",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_سيتوب_اند_جلب_بيثون_يكسيكوتابل": "vscode_colab.environment.python_env.PythonEnvManager.setup_and_get_python_executable",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_ضبط_جلوبال_بيثون_فيرسيون": "vscode_colab.environment.python_env.PythonEnvManager.set_global_python_version",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_هل_بيثون_فيرسيون_ينستاليد": "vscode_colab.environment.python_env.PythonEnvManager.is_python_version_installed",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_ينستال_بيثون_فيرسيون": "vscode_colab.environment.python_env.PythonEnvManager.install_python_version",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_ينستال_بينف": "vscode_colab.environment.python_env.PythonEnvManager.install_pyenv",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_بيثون_ينف_ماناجير_ينستال_بينف_ديبيندينسيس": "vscode_colab.environment.python_env.PythonEnvManager.install_pyenv_dependencies",
    "فسكود_كولاب_ينفيرونمينت_جيت_هاندلير_كونفيجور_جيت": "vscode_colab.environment.git_handler.configure_git",
}

VSCODE_COLAB_CONSTS = {
    "فسكود_كولاب_سيرفير_فسكود_COLAB_LOGIN_ENV_VAR": "vscode_colab.server.VSCODE_COLAB_LOGIN_ENV_VAR",
    "فسكود_كولاب_لوجير_إعداد_افتراضي_FILE_LOG_LEVEL": "vscode_colab.logger_config.DEFAULT_FILE_LOG_LEVEL",
    "فسكود_كولاب_لوجير_إعداد_افتراضي_FILE_LOG_PATH": "vscode_colab.logger_config.DEFAULT_FILE_LOG_PATH",
    "فسكود_كولاب_لوجير_إعداد_افتراضي_FILE_LOG_فورمات": "vscode_colab.logger_config.DEFAULT_FILE_LOG_FORMAT",
    "فسكود_كولاب_لوجير_إعداد_افتراضي_كونسول_LOG_LEVEL": "vscode_colab.logger_config.DEFAULT_CONSOLE_LOG_LEVEL",
    "فسكود_كولاب_لوجير_إعداد_افتراضي_كونسول_LOG_فورمات": "vscode_colab.logger_config.DEFAULT_CONSOLE_LOG_FORMAT",
    "فسكود_كولاب_لوجير_إعداد_ينابل_FILE_تسجيل_ENV_VAR": "vscode_colab.logger_config.ENABLE_FILE_LOGGING_ENV_VAR",
    "فسكود_كولاب_ينفيرونمينت_بروجيكت_سيتوب_GET_PIP_URL": "vscode_colab.environment.project_setup.GET_PIP_URL",
    "فسكود_كولاب_ينفيرونمينت_بروجيكت_سيتوب_GET_PIP_سكريبت_NAME": "vscode_colab.environment.project_setup.GET_PIP_SCRIPT_NAME",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_PYENV_ينستالير_URL": "vscode_colab.environment.python_env.PYENV_INSTALLER_URL",
    "فسكود_كولاب_ينفيرونمينت_بيثون_ينف_ينستالير_سكريبت_NAME": "vscode_colab.environment.python_env.INSTALLER_SCRIPT_NAME",
}

IMPORT_MODULES = ['vscode_colab', 'vscode_colab.environment.git_handler', 'vscode_colab.environment.project_setup', 'vscode_colab.environment.python_env', 'vscode_colab.logger_config', 'vscode_colab.server', 'vscode_colab.system', 'vscode_colab.templating', 'vscode_colab.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vscode_colab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VSCODE_COLAB_HELP = [
    "# vscode_colab - مكتبة vscode_colab للغة APL",
]

_VSCODE_COLAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vscode_colab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VSCODE_COLAB_CONSTS:
        return VSCODE_COLAB_CONSTS[word]
    if word in VSCODE_COLAB_FUNCS:
        return VSCODE_COLAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VSCODE_COLAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VSCODE_COLAB_TOKEN.sub(_vscode_colab_replace, text)
