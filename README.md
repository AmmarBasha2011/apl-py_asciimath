Last updated: 2026-12-04

# مكتبة py_asciimath للغة APL

مكتبة py_asciimath للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_asciimath`.

## التثبيت

```
عمار مكتبة تحميل py_asciimath
```

أو من داخل مشروعك:

```apl
استورد py_asciimath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py_asciimath`، فلازم تكون متسطبة:

```
pip install py-asciimath
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 98، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_اسيماث_اسيماث_جلب_سيمبولس_فور` | `py_asciimath.asciimath.get_symbols_for` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير` | `py_asciimath.parser.parse_lists.Transformer` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_جلب_ليفيل` | `py_asciimath.parser.parse_lists.Transformer.get_level` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_ريكورسيف_اربط` | `py_asciimath.parser.parse_lists.Transformer.recursive_join` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_ستمت` | `py_asciimath.parser.parse_lists.Transformer.stmt` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_فيسيت` | `py_asciimath.parser.parse_lists.Transformer.visit` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_قائمة` | `py_asciimath.parser.parse_lists.Transformer.list` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_مات` | `py_asciimath.parser.parse_lists.Transformer.mat` | دالة |
| `بي_اسيماث_بارسير_بارس_ليستس_ترانسفورمير_يكسب` | `py_asciimath.parser.parse_lists.Transformer.exp` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير` | `py_asciimath.parser.parser.MathMLParser` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_بارس` | `py_asciimath.parser.parser.MathMLParser.parse` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_بارسير` | `py_asciimath.parser.parser.MathMLParser.get_parser` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_دوكتيب` | `py_asciimath.parser.parser.MathMLParser.get_doctype` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_دوكتيب_فيرسيون` | `py_asciimath.parser.parser.MathMLParser.get_doctype_version` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_جلب_ينكودينج` | `py_asciimath.parser.parser.MathMLParser.get_encoding` | دالة |
| `بي_اسيماث_بارسير_بارسير_ماث_ML_بارسير_ضبط_دوكتيب` | `py_asciimath.parser.parser.MathMLParser.set_doctype` | دالة |
| `بي_اسيماث_بي_اسيماث_مين` | `py_asciimath.py_asciimath.main` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_سيمبول` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.symbol` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_ق_نص` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.q_str` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_كونست` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.const` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_بار` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_par` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_بيناري` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_binary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_سوبير` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_فراك` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_frac` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وناري` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_unary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وندير` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_under` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_وندير_سوبير` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_under_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_تيكس_ترانسفورمير_يكسب_ينتيرم` | `py_asciimath.transformer.transformer.ASCIIMath2TexTransformer.exp_interm` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_سيمبول` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.symbol` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_ق_نص` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.q_str` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_كونست` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.const` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_بار` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_par` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_بيناري` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_binary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_سوبير` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_فراك` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_frac` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وناري` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_unary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وندير` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_under` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_وندير_سوبير` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_under_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ASCII_ماث_2_ماث_ML_ترانسفورمير_يكسب_ينتيرم` | `py_asciimath.transformer.transformer.ASCIIMath2MathMLTransformer.exp_interm` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_رو_مات` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.row_mat` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_سجل` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.log` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_سيمبول` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.symbol` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_ق_نص` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.q_str` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_كونست` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.const` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_بار` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_par` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_بيناري` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_binary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_سوبير` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_فراك` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_frac` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_مات` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_mat` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وناري` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_unary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وندير` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_under` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_وندير_سوبير` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_under_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_تيكس_2_ASCII_ماث_ترانسفورمير_يكسب_ينتيرم` | `py_asciimath.transformer.transformer.Tex2ASCIIMathTransformer.exp_interm` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير` | `py_asciimath.transformer.transformer.MathTransformer` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_احذف_بارينثيسيس` | `py_asciimath.transformer.transformer.MathTransformer.remove_parenthesis` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_سجل` | `py_asciimath.transformer.transformer.MathTransformer.log` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_سيمبول` | `py_asciimath.transformer.transformer.MathTransformer.symbol` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_ق_نص` | `py_asciimath.transformer.transformer.MathTransformer.q_str` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_كونست` | `py_asciimath.transformer.transformer.MathTransformer.const` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب` | `py_asciimath.transformer.transformer.MathTransformer.exp` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_بار` | `py_asciimath.transformer.transformer.MathTransformer.exp_par` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_بيناري` | `py_asciimath.transformer.transformer.MathTransformer.exp_binary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_سوبير` | `py_asciimath.transformer.transformer.MathTransformer.exp_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_فراك` | `py_asciimath.transformer.transformer.MathTransformer.exp_frac` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وناري` | `py_asciimath.transformer.transformer.MathTransformer.exp_unary` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وندير` | `py_asciimath.transformer.transformer.MathTransformer.exp_under` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_وندير_سوبير` | `py_asciimath.transformer.transformer.MathTransformer.exp_under_super` | دالة |
| `بي_اسيماث_ترانسفورمير_ترانسفورمير_ماث_ترانسفورمير_يكسب_ينتيرم` | `py_asciimath.transformer.transformer.MathTransformer.exp_interm` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_تيكس` | `py_asciimath.translator.translator.ASCIIMath2Tex` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_تيكس_ترانسلات` | `py_asciimath.translator.translator.ASCIIMath2Tex.translate` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_ماث_ML` | `py_asciimath.translator.translator.ASCIIMath2MathML` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ASCII_ماث_2_ماث_ML_ترانسلات` | `py_asciimath.translator.translator.ASCIIMath2MathML.translate` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ترانسلاتور` | `py_asciimath.translator.translator.Translator` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ترانسلاتور_ترانسلات` | `py_asciimath.translator.translator.Translator.translate` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_تيكس_2_ASCII_ماث` | `py_asciimath.translator.translator.Tex2ASCIIMath` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_تيكس_2_ASCII_ماث_ترانسلات` | `py_asciimath.translator.translator.Tex2ASCIIMath.translate` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_لارك_ترانسلاتور` | `py_asciimath.translator.translator.LarkTranslator` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_لارك_ترانسلاتور_ترانسلات` | `py_asciimath.translator.translator.LarkTranslator.translate` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ماث_ML_2_تيكس` | `py_asciimath.translator.translator.MathML2Tex` | دالة |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_ماث_ML_2_تيكس_ترانسلات` | `py_asciimath.translator.translator.MathML2Tex.translate` | دالة |
| `بي_اسيماث_لاتيكس_جلب_سيمبولس_فور` | `py_asciimath.latex.get_symbols_for` | دالة |
| `بي_اسيماث_وتيلس_سجل_سجل` | `py_asciimath.utils.log.Log` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_الياس_نص` | `py_asciimath.utils.utils.alias_string` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_تشيك_كونيكتيون` | `py_asciimath.utils.utils.check_connection` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_سطّح` | `py_asciimath.utils.utils.flatten` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_كونكات` | `py_asciimath.utils.utils.concat` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_وتيلس_مات` | `py_asciimath.utils.utils.UtilsMat` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_تشيك_مات` | `py_asciimath.utils.utils.UtilsMat.check_mat` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_رو_بار` | `py_asciimath.utils.utils.UtilsMat.get_row_par` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_لاتيكس_مات` | `py_asciimath.utils.utils.UtilsMat.get_latex_mat` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_وتيلس_مات_جلب_ماثمل_مات` | `py_asciimath.utils.utils.UtilsMat.get_mathml_mat` | دالة |
| `بي_اسيماث_وتيلس_وتيلس_ينكابسولات_مرو` | `py_asciimath.utils.utils.encapsulate_mrow` | دالة |
| `بي_اسيماث_بارسير_بارسير_بروجيكت_ROOT` | `py_asciimath.parser.parser.PROJECT_ROOT` | ثابت |
| `بي_اسيماث_بروجيكت_ROOT` | `py_asciimath.PROJECT_ROOT` | ثابت |
| `بي_اسيماث_ترانسلاتور_ترانسلاتور_بروجيكت_ROOT` | `py_asciimath.translator.translator.PROJECT_ROOT` | ثابت |
