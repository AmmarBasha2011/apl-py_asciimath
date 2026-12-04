"""مولّد تلقائياً — مكتبة py_asciimath لـ APL.

مكتبة py_asciimath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_asciimath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_ASCIIMATH_FUNCS = {
    "بي_اسيماث_اسيماث_جلب_سيمبولس_فور": "py_asciimath.asciimath.get_symbols_for",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير": "py_asciimath.parser.parse_lists.Transformer",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_جلب_ليفيل": "py_asciimath.parser.parse_lists.Transformer.get_level",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_ريكورسيف_اربط": "py_asciimath.parser.parse_lists.Transformer.recursive_join",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_ستمت": "py_asciimath.parser.parse_lists.Transformer.stmt",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_فيسيت": "py_asciimath.parser.parse_lists.Transformer.visit",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_قائمة": "py_asciimath.parser.parse_lists.Transformer.list",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_مات": "py_asciimath.parser.parse_lists.Transformer.mat",
    "بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_يكسب": "py_asciimath.parser.parse_lists.Transformer.exp",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير": "py_asciimath.parser.parser.MathMLParser",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_بارس": "py_asciimath.parser.parser.MathMLParser.parse",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_بارسير": "py_asciimath.parser.parser.MathMLParser.get_parser",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_دوكتيب": "py_asciimath.parser.parser.MathMLParser.get_doctype",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_دوكتيب_فيرسيون": "py_asciimath.parser.parser.MathMLParser.get_doctype_version",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_ينكودينج": "py_asciimath.parser.parser.MathMLParser.get_encoding",
    "بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_ضبط_دوكتيب": "py_asciimath.parser.parser.MathMLParser.set_doctype",
    "بي_اسيماث_بي_اسيماث_مين": "py_asciimath.py_asciimath.main",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_سيمبول": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.symbol",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_ق_نص": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.q_str",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_كونست": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.const",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_بار": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_par",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_بيناري": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_binary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_سوبير": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_فراك": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_frac",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وناري": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_unary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وندير": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_under",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وندير_سوبير": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_under_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_ينتيرم": "py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_interm",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_سيمبول": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.symbol",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_ق_نص": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.q_str",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_كونست": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.const",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_بار": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_par",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_بيناري": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_binary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_سوبير": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_فراك": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_frac",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وناري": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_unary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وندير": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_under",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وندير_سوبير": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_under_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_ينتيرم": "py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_interm",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_رو_مات": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.row_mat",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_سجل": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.log",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_سيمبول": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.symbol",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_ق_نص": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.q_str",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_كونست": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.const",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_بار": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_par",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_بيناري": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_binary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_سوبير": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_فراك": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_frac",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_مات": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_mat",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وناري": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_unary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وندير": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_under",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وندير_سوبير": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_under_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_ينتيرم": "py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_interm",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير": "py_asciimath.transformer.transformer.MathTransformer",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_احذف_بارينثيسيس": "py_asciimath.transformer.transformer.MathTransformer.remove_parenthesis",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_سجل": "py_asciimath.transformer.transformer.MathTransformer.log",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_سيمبول": "py_asciimath.transformer.transformer.MathTransformer.symbol",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_ق_نص": "py_asciimath.transformer.transformer.MathTransformer.q_str",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_كونست": "py_asciimath.transformer.transformer.MathTransformer.const",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب": "py_asciimath.transformer.transformer.MathTransformer.exp",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_بار": "py_asciimath.transformer.transformer.MathTransformer.exp_par",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_بيناري": "py_asciimath.transformer.transformer.MathTransformer.exp_binary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_سوبير": "py_asciimath.transformer.transformer.MathTransformer.exp_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_فراك": "py_asciimath.transformer.transformer.MathTransformer.exp_frac",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وناري": "py_asciimath.transformer.transformer.MathTransformer.exp_unary",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وندير": "py_asciimath.transformer.transformer.MathTransformer.exp_under",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وندير_سوبير": "py_asciimath.transformer.transformer.MathTransformer.exp_under_super",
    "بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_ينتيرم": "py_asciimath.transformer.transformer.MathTransformer.exp_interm",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_تيكس": "py_asciimath.translator.translator.ASCIIMath2Tex",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_تيكس_ترانسلات": "py_asciimath.translator.translator.ASCIIMath2Tex.translate",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_ماث_ML": "py_asciimath.translator.translator.ASCIIMath2MathML",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_ماث_ML_ترانسلات": "py_asciimath.translator.translator.ASCIIMath2MathML.translate",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ترانسلاتور": "py_asciimath.translator.translator.Translator",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ترانسلاتور_ترانسلات": "py_asciimath.translator.translator.Translator.translate",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_تيكس_2_ASCII_ماث": "py_asciimath.translator.translator.Tex2ASCIIMath",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_تيكس_2_ASCII_ماث_ترانسلات": "py_asciimath.translator.translator.Tex2ASCIIMath.translate",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_لارك_ترانسلاتور": "py_asciimath.translator.translator.LarkTranslator",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_لارك_ترانسلاتور_ترانسلات": "py_asciimath.translator.translator.LarkTranslator.translate",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ماث_ML_2_تيكس": "py_asciimath.translator.translator.MathML2Tex",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_ماث_ML_2_تيكس_ترانسلات": "py_asciimath.translator.translator.MathML2Tex.translate",
    "بي_اسيماث_لاتيكس_جلب_سيمبولس_فور": "py_asciimath.latex.get_symbols_for",
    "بي_اسيماث_وتيلس_سجل_سجل": "py_asciimath.utils.log.Log",
    "بي_اسيماث_وتيلس_وتيلس_الياس_نص": "py_asciimath.utils.utils.alias_string",
    "بي_اسيماث_وتيلس_وتيلس_تشيك_كونيكتيون": "py_asciimath.utils.utils.check_connection",
    "بي_اسيماث_وتيلس_وتيلس_سطّح": "py_asciimath.utils.utils.flatten",
    "بي_اسيماث_وتيلس_وتيلس_كونكات": "py_asciimath.utils.utils.concat",
    "بي_اسيماث_وتيلس_وتيلس_وتيلس_مات": "py_asciimath.utils.utils.UtilsMat",
    "بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_تشيك_مات": "py_asciimath.utils.utils.UtilsMat.check_mat",
    "بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_رو_بار": "py_asciimath.utils.utils.UtilsMat.get_row_par",
    "بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_لاتيكس_مات": "py_asciimath.utils.utils.UtilsMat.get_latex_mat",
    "بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_ماثمل_مات": "py_asciimath.utils.utils.UtilsMat.get_mathml_mat",
    "بي_اسيماث_وتيلس_وتيلس_ينكابسولات_مرو": "py_asciimath.utils.utils.encapsulate_mrow",
}

PY_ASCIIMATH_CONSTS = {
    "بي_اسيماث_بارسير_بارسير_بروجيكت_ROOT": "py_asciimath.parser.parser.PROJECT_ROOT",
    "بي_اسيماث_بروجيكت_ROOT": "py_asciimath.PROJECT_ROOT",
    "بي_اسيماث_ترانسلاتور_ترانسلاتور_بروجيكت_ROOT": "py_asciimath.translator.translator.PROJECT_ROOT",
}

IMPORT_MODULES = ['py_asciimath', 'py_asciimath.asciimath', 'py_asciimath.latex', 'py_asciimath.parser.parse_lists', 'py_asciimath.parser.parser', 'py_asciimath.py_asciimath', 'py_asciimath.transformer.transformer', 'py_asciimath.translator.translator', 'py_asciimath.utils.log', 'py_asciimath.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:py_asciimath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_ASCIIMATH_HELP = [
    "# py_asciimath - مكتبة py_asciimath للغة APL",
]

_PY_ASCIIMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_asciimath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_ASCIIMATH_CONSTS:
        return PY_ASCIIMATH_CONSTS[word]
    if word in PY_ASCIIMATH_FUNCS:
        return PY_ASCIIMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_ASCIIMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_ASCIIMATH_TOKEN.sub(_py_asciimath_replace, text)
