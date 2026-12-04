"""مولّد تلقائياً — مكتبة fast_depends لـ APL.

مكتبة fast_depends للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fast_depends، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAST_DEPENDS_FUNCS = {
    "فاست_ديبيندس_بيدانتيك_ستشيما_جلب_ستشيما": "fast_depends.pydantic.schema.get_schema",
    "فاست_ديبيندس_بيدانتيك_سيرياليزير_بيدانتيك_سيرياليزير": "fast_depends.pydantic.serializer.PydanticSerializer",
    "فاست_ديبيندس_بيدانتيك_سيرياليزير_بيدانتيك_سيرياليزير_ينكود": "fast_depends.pydantic.serializer.PydanticSerializer.encode",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير": "fast_depends.dependencies.provider.Provider",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_أضف_ديبيندانت": "fast_depends.dependencies.provider.Provider.add_dependant",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_امسح": "fast_depends.dependencies.provider.Provider.clear",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_جلب_ديبيندانت": "fast_depends.dependencies.provider.Provider.get_dependant",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_سكوب": "fast_depends.dependencies.provider.Provider.scope",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_ميرج": "fast_depends.dependencies.provider.Provider.merge",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_بروفيدير_وفيريد": "fast_depends.dependencies.provider.Provider.override",
    "فاست_ديبيندس_ديبيندينسيس_موديل_ديبيندانت": "fast_depends.dependencies.model.Dependant",
    "فاست_ديبيندس_كور_بويلدير_بويلد_استدعاء_موديل": "fast_depends.core.builder.build_call_model",
    "فاست_ديبيندس_كور_موديل_استدعاء_موديل": "fast_depends.core.model.CallModel",
    "فاست_ديبيندس_كور_موديل_استدعاء_موديل_اسولف": "fast_depends.core.model.CallModel.asolve",
    "فاست_ديبيندس_كور_موديل_استدعاء_موديل_سولف": "fast_depends.core.model.CallModel.solve",
    "فاست_ديبيندس_ليبراري_سيرياليزير_خيار_عنصر": "fast_depends.library.serializer.OptionItem",
    "فاست_ديبيندس_ليبراري_سيرياليزير_سيرياليزير": "fast_depends.library.serializer.Serializer",
    "فاست_ديبيندس_ليبراري_سيرياليزير_سيرياليزير_بروتو": "fast_depends.library.serializer.SerializerProto",
    "فاست_ديبيندس_ليبراري_سيرياليزير_سيرياليزير_بروتو_ينكود": "fast_depends.library.serializer.SerializerProto.encode",
    "فاست_ديبيندس_ليبراري_سيرياليزير_سيرياليزير_جلب_الياسيس": "fast_depends.library.serializer.Serializer.get_aliases",
    "فاست_ديبيندس_ليبراري_سيرياليزير_سيرياليزير_ريسبونس": "fast_depends.library.serializer.Serializer.response",
    "فاست_ديبيندس_ليبراري_موديل_كوستوم_فيلد": "fast_depends.library.model.CustomField",
    "فاست_ديبيندس_ليبراري_موديل_كوستوم_فيلد_ضبط_بارام_اسم": "fast_depends.library.model.CustomField.set_param_name",
    "فاست_ديبيندس_ليبراري_موديل_كوستوم_فيلد_وس": "fast_depends.library.model.CustomField.use",
    "فاست_ديبيندس_ليبراري_موديل_كوستوم_فيلد_وس_فيلد": "fast_depends.library.model.CustomField.use_field",
    "فاست_ديبيندس_مسجسبيك_سيرياليزير_مسج_سبيك_سيرياليزير": "fast_depends.msgspec.serializer.MsgSpecSerializer",
    "فاست_ديبيندس_مسجسبيك_سيرياليزير_مسج_سبيك_سيرياليزير_ينكود": "fast_depends.msgspec.serializer.MsgSpecSerializer.encode",
    "فاست_ديبيندس_وتيلس_اسينك_طبّق": "fast_depends.utils.async_map",
    "فاست_ديبيندس_وتيلس_جلب_تيبيد_انوتاتيون": "fast_depends.utils.get_typed_annotation",
    "فاست_ديبيندس_وتيلس_جلب_تيبيد_سيجناتور": "fast_depends.utils.get_typed_signature",
    "فاست_ديبيندس_وتيلس_سولف_جينيراتور_اسينك": "fast_depends.utils.solve_generator_async",
    "فاست_ديبيندس_وتيلس_سولف_جينيراتور_تزامن": "fast_depends.utils.solve_generator_sync",
    "فاست_ديبيندس_وتيلس_شغّل_اسينك": "fast_depends.utils.run_async",
    "فاست_ديبيندس_وتيلس_شغّل_ين_ثريدبول": "fast_depends.utils.run_in_threadpool",
    "فاست_ديبيندس_وتيلس_كوليكت_اوتير_ستاك_لوكالس": "fast_depends.utils.collect_outer_stack_locals",
    "فاست_ديبيندس_وتيلس_كونتيكستماناجير_ين_ثريدبول": "fast_depends.utils.contextmanager_in_threadpool",
    "فاست_ديبيندس_وتيلس_هل_اسينك_جين_كالابل": "fast_depends.utils.is_async_gen_callable",
    "فاست_ديبيندس_وتيلس_هل_جين_كالابل": "fast_depends.utils.is_gen_callable",
    "فاست_ديبيندس_وتيلس_هل_كوراوتين_كالابل": "fast_depends.utils.is_coroutine_callable",
    "فاست_ديبيندس_وس_ديبيندس": "fast_depends.use.Depends",
    "فاست_ديبيندس_وس_سولف_اسينك_جين": "fast_depends.use.solve_async_gen",
    "فاست_ديبيندس_وس_سولف_جين": "fast_depends.use.solve_gen",
    "فاست_ديبيندس_وس_ينجيكت": "fast_depends.use.inject",
    "فاست_ديبيندس_يكسيبتيونس_فاست_ديبيندس_خطأ": "fast_depends.exceptions.FastDependsError",
    "فاست_ديبيندس_يكسيبتيونس_فاليداتيون_خطأ": "fast_depends.exceptions.ValidationError",
}

FAST_DEPENDS_CONSTS = {
    "فاست_ديبيندس_بيدانتيك_ستشيما_بيدانتيك_V2": "fast_depends.pydantic.schema.PYDANTIC_V2",
    "فاست_ديبيندس_بيدانتيك_سيرياليزير_بيدانتيك_V2": "fast_depends.pydantic.serializer.PYDANTIC_V2",
    "فاست_ديبيندس_ديبيندينسيس_بروفيدير_TYPE_تشيكينج": "fast_depends.dependencies.provider.TYPE_CHECKING",
    "فاست_ديبيندس_كور_بويلدير_TYPE_تشيكينج": "fast_depends.core.builder.TYPE_CHECKING",
    "فاست_ديبيندس_كور_موديل_TYPE_تشيكينج": "fast_depends.core.model.TYPE_CHECKING",
    "فاست_ديبيندس_وتيلس_TYPE_تشيكينج": "fast_depends.utils.TYPE_CHECKING",
    "فاست_ديبيندس_وس_TYPE_تشيكينج": "fast_depends.use.TYPE_CHECKING",
}

IMPORT_MODULES = ['fast_depends', 'fast_depends.core.builder', 'fast_depends.core.model', 'fast_depends.dependencies.model', 'fast_depends.dependencies.provider', 'fast_depends.exceptions', 'fast_depends.library.model', 'fast_depends.library.serializer', 'fast_depends.msgspec.serializer', 'fast_depends.pydantic.schema', 'fast_depends.pydantic.serializer', 'fast_depends.use', 'fast_depends.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fast_depends)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAST_DEPENDS_HELP = [
    "# fast_depends - مكتبة fast_depends للغة APL",
]

_FAST_DEPENDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fast_depends_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAST_DEPENDS_CONSTS:
        return FAST_DEPENDS_CONSTS[word]
    if word in FAST_DEPENDS_FUNCS:
        return FAST_DEPENDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAST_DEPENDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAST_DEPENDS_TOKEN.sub(_fast_depends_replace, text)
