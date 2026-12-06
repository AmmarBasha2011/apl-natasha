"""مولّد تلقائياً — مكتبة natasha لـ APL.

مكتبة natasha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية natasha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NATASHA_FUNCS = {
    "ناتاشا_بيانات_حمّل_قاموس": "natasha.data.load_dict",
    "ناتاشا_جرامارس_ادر_ادر_جزء": "natasha.grammars.addr.AddrPart",
    "ناتاشا_جرامارس_ادر_بويلدينج": "natasha.grammars.addr.Building",
    "ناتاشا_جرامارس_ادر_روم": "natasha.grammars.addr.Room",
    "ناتاشا_جرامارس_ادر_ريجيون": "natasha.grammars.addr.Region",
    "ناتاشا_جرامارس_ادر_ريون": "natasha.grammars.addr.Raion",
    "ناتاشا_جرامارس_ادر_ستريت": "natasha.grammars.addr.Street",
    "ناتاشا_جرامارس_ادر_سيتليمينت": "natasha.grammars.addr.Settlement",
    "ناتاشا_جرامارس_ادر_فهرس": "natasha.grammars.addr.Index",
    "ناتاشا_جرامارس_ادر_قيمة": "natasha.grammars.addr.value",
    "ناتاشا_جرامارس_ادر_كاونتري": "natasha.grammars.addr.Country",
    "ناتاشا_جرامارس_اسم_اسم": "natasha.grammars.name.Name",
    "ناتاشا_جرامارس_تاريخ_تاريخ": "natasha.grammars.date.Date",
    "ناتاشا_جرامارس_موني_كورينسي": "natasha.grammars.money.Currency",
    "ناتاشا_جرامارس_موني_موني": "natasha.grammars.money.Money",
    "ناتاشا_جرامارس_موني_نورماليز_فراكتيون": "natasha.grammars.money.normalize_fraction",
    "ناتاشا_جرامارس_موني_نورماليز_ينتيجير": "natasha.grammars.money.normalize_integer",
    "ناتاشا_دوك_ادابت_توكين": "natasha.doc.adapt_token",
    "ناتاشا_دوك_ادابت_سبانس": "natasha.doc.adapt_spans",
    "ناتاشا_دوك_ادابت_سينت": "natasha.doc.adapt_sent",
    "ناتاشا_دوك_امسح_ينفيلوبيس": "natasha.doc.clear_envelopes",
    "ناتاشا_دوك_بارس_سينتاكس_دوك": "natasha.doc.parse_syntax_doc",
    "ناتاشا_دوك_تاج_مورف_دوك": "natasha.doc.tag_morph_doc",
    "ناتاشا_دوك_تاج_نير_دوك": "natasha.doc.tag_ner_doc",
    "ناتاشا_دوك_دوك": "natasha.doc.Doc",
    "ناتاشا_دوك_دوك_امسح_ينفيلوبيس": "natasha.doc.Doc.clear_envelopes",
    "ناتاشا_دوك_دوك_بارس_سينتاكس": "natasha.doc.Doc.parse_syntax",
    "ناتاشا_دوك_دوك_تاج_مورف": "natasha.doc.Doc.tag_morph",
    "ناتاشا_دوك_دوك_تاج_نير": "natasha.doc.Doc.tag_ner",
    "ناتاشا_دوك_دوك_توكين": "natasha.doc.DocToken",
    "ناتاشا_دوك_دوك_توكين_ليماتيز": "natasha.doc.DocToken.lemmatize",
    "ناتاشا_دوك_دوك_سبان": "natasha.doc.DocSpan",
    "ناتاشا_دوك_دوك_سبان_نورماليز": "natasha.doc.DocSpan.normalize",
    "ناتاشا_دوك_دوك_سبان_يكستراكت_فاكت": "natasha.doc.DocSpan.extract_fact",
    "ناتاشا_دوك_دوك_سيجمينت": "natasha.doc.Doc.segment",
    "ناتاشا_دوك_دوك_سينت": "natasha.doc.DocSent",
    "ناتاشا_دوك_دوك_فاكت": "natasha.doc.DocFact",
    "ناتاشا_دوك_دوك_ينفيلوب_سبان_توكينس": "natasha.doc.Doc.envelop_span_tokens",
    "ناتاشا_دوك_دوك_ينفيلوب_سينت_توكينس": "natasha.doc.Doc.envelop_sent_tokens",
    "ناتاشا_دوك_دوك_ينفيلوب_سينت_سبانس": "natasha.doc.Doc.envelop_sent_spans",
    "ناتاشا_دوك_ريكورد": "natasha.doc.Record",
    "ناتاشا_دوك_سيجمينت_دوك": "natasha.doc.segment_doc",
    "ناتاشا_دوك_سينت_كلمات": "natasha.doc.sent_words",
    "ناتاشا_دوك_سينتاكس_ماركوب": "natasha.doc.syntax_markup",
    "ناتاشا_دوك_فورمات_فيتس": "natasha.doc.format_feats",
    "ناتاشا_دوك_كابيد_نص": "natasha.doc.capped_str",
    "ناتاشا_دوك_كومباكت_ريبر": "natasha.doc.compact_repr",
    "ناتاشا_دوك_مورف_ماركوب": "natasha.doc.morph_markup",
    "ناتاشا_دوك_نير_ماركوب": "natasha.doc.ner_markup",
    "ناتاشا_دوك_وفسيت_سينتاكس": "natasha.doc.offset_syntax",
    "ناتاشا_دوك_ينجيكت_سينتاكس": "natasha.doc.inject_syntax",
    "ناتاشا_دوك_ينجيكت_مورف": "natasha.doc.inject_morph",
    "ناتاشا_دوك_ينفيلوب_سبان_توكينس": "natasha.doc.envelop_span_tokens",
    "ناتاشا_دوك_ينفيلوب_سينت_توكينس": "natasha.doc.envelop_sent_tokens",
    "ناتاشا_دوك_ينفيلوب_سينت_سبانس": "natasha.doc.envelop_sent_spans",
    "ناتاشا_ريكورد_بارس_انوتاتيون": "natasha.record.parse_annotation",
    "ناتاشا_ريكورد_ريكورد": "natasha.record.Record",
    "ناتاشا_ريكورد_ريكورد_فروم_جسون": "natasha.record.Record.from_json",
    "ناتاشا_سبان_ادابت_سبانس": "natasha.span.adapt_spans",
    "ناتاشا_سبان_سبان": "natasha.span.Span",
    "ناتاشا_سبان_وفسيت_سبانس": "natasha.span.offset_spans",
    "ناتاشا_سبان_ينفيلوب_سبانس": "natasha.span.envelop_spans",
    "ناتاشا_سيجمينت_ادابت_توكين": "natasha.segment.adapt_token",
    "ناتاشا_سيجمينت_ادابت_سينت": "natasha.segment.adapt_sent",
    "ناتاشا_سيجمينت_توكين": "natasha.segment.Token",
    "ناتاشا_سيجمينت_سيجمينتير": "natasha.segment.Segmenter",
    "ناتاشا_سيجمينت_سيجمينتير_توكينيز": "natasha.segment.Segmenter.tokenize",
    "ناتاشا_سيجمينت_سيجمينتير_سينتينيز": "natasha.segment.Segmenter.sentenize",
    "ناتاشا_سيجمينت_سينت": "natasha.segment.Sent",
    "ناتاشا_سينتاكس_ادابت_توكينس": "natasha.syntax.adapt_tokens",
    "ناتاشا_سينتاكس_ادابت_ماركوب": "natasha.syntax.adapt_markup",
    "ناتاشا_سينتاكس_برينت_ماركوب": "natasha.syntax.print_markup",
    "ناتاشا_سينتاكس_توكين_ديبس": "natasha.syntax.token_deps",
    "ناتاشا_سينتاكس_سينتاكس_بارسير": "natasha.syntax.SyntaxParser",
    "ناتاشا_سينتاكس_سينتاكس_بارسير_طبّق": "natasha.syntax.SyntaxParser.map",
    "ناتاشا_سينتاكس_سينتاكس_توكين": "natasha.syntax.SyntaxToken",
    "ناتاشا_سينتاكس_سينتاكس_ماركوب": "natasha.syntax.SyntaxMarkup",
    "ناتاشا_سينتاكس_سينتاكس_ماركوب_برينت": "natasha.syntax.SyntaxMarkup.print",
    "ناتاشا_سينتاكس_ماركوب_كلمات": "natasha.syntax.markup_words",
    "ناتاشا_سينتاكس_نيوس_سينتاكس_بارسير": "natasha.syntax.NewsSyntaxParser",
    "ناتاشا_شاب_ريكوفير_جزء_شاب": "natasha.shape.recover_part_shape",
    "ناتاشا_شاب_ريكوفير_شاب": "natasha.shape.recover_shape",
    "ناتاشا_شاب_ريكوفير_شاب_2": "natasha.shape.recover_shape_",
    "ناتاشا_شاب_شاب_أجزاء": "natasha.shape.shape_parts",
    "ناتاشا_شاب_شاب_ريكوفير_خطأ": "natasha.shape.ShapeRecoverError",
    "ناتاشا_مورف_تاجير_ادابت_توكينس": "natasha.morph.tagger.adapt_tokens",
    "ناتاشا_مورف_تاجير_ادابت_ماركوب": "natasha.morph.tagger.adapt_markup",
    "ناتاشا_مورف_تاجير_برينت_ماركوب": "natasha.morph.tagger.print_markup",
    "ناتاشا_مورف_تاجير_فورمات_تاج": "natasha.morph.tagger.format_tag",
    "ناتاشا_مورف_تاجير_فورمات_ماركوب": "natasha.morph.tagger.format_markup",
    "ناتاشا_مورف_تاجير_مورف_تاجير": "natasha.morph.tagger.MorphTagger",
    "ناتاشا_مورف_تاجير_مورف_تاجير_طبّق": "natasha.morph.tagger.MorphTagger.map",
    "ناتاشا_مورف_تاجير_مورف_توكين": "natasha.morph.tagger.MorphToken",
    "ناتاشا_مورف_تاجير_مورف_ماركوب": "natasha.morph.tagger.MorphMarkup",
    "ناتاشا_مورف_تاجير_مورف_ماركوب_برينت": "natasha.morph.tagger.MorphMarkup.print",
    "ناتاشا_مورف_تاجير_نيوس_مورف_تاجير": "natasha.morph.tagger.NewsMorphTagger",
    "ناتاشا_مورف_فوكاب_مورف_فورم": "natasha.morph.vocab.MorphForm",
    "ناتاشا_مورف_فوكاب_مورف_فورم_ينفليكت": "natasha.morph.vocab.MorphForm.inflect",
    "ناتاشا_مورف_فوكاب_مورف_فوكاب": "natasha.morph.vocab.MorphVocab",
    "ناتاشا_مورف_فوكاب_مورف_فوكاب_بارس": "natasha.morph.vocab.MorphVocab.parse",
    "ناتاشا_مورف_فوكاب_مورف_فوكاب_ليماتيز": "natasha.morph.vocab.MorphVocab.lemmatize",
    "ناتاشا_مورف_فوكاب_ود_بوس": "natasha.morph.vocab.ud_pos",
    "ناتاشا_مورف_فوكاب_ود_فيتس": "natasha.morph.vocab.ud_feats",
    "ناتاشا_مورف_فوكاب_وك_جرامس": "natasha.morph.vocab.oc_grams",
    "ناتاشا_مورف_ليما_بوس_سيم": "natasha.morph.lemma.pos_sim",
    "ناتاشا_مورف_ليما_بيست_فورم": "natasha.morph.lemma.best_form",
    "ناتاشا_مورف_ليما_جرامس_سيم": "natasha.morph.lemma.grams_sim",
    "ناتاشا_مورف_ليما_فيتس_سيم": "natasha.morph.lemma.feats_sim",
    "ناتاشا_مورف_ليما_ليماتيز": "natasha.morph.lemma.lemmatize",
    "ناتاشا_مورف_ليما_نورمال_بوس": "natasha.morph.lemma.normal_pos",
    "ناتاشا_مورف_ليما_نورمال_كلمة": "natasha.morph.lemma.normal_word",
    "ناتاشا_نورم_بوس_طابق": "natasha.norm.pos_match",
    "ناتاشا_نورم_ريكوفير_سباسيس": "natasha.norm.recover_spaces",
    "ناتاشا_نورم_ريكوفير_شابيس": "natasha.norm.recover_shapes",
    "ناتاشا_نورم_سيليكت_فورم": "natasha.norm.select_form",
    "ناتاشا_نورم_سيليكت_ينفليكتابل": "natasha.norm.select_inflectable",
    "ناتاشا_نورم_سينتاكس_نورماليز": "natasha.norm.syntax_normalize",
    "ناتاشا_نورم_فورم_طابق": "natasha.norm.form_match",
    "ناتاشا_نورم_فيتس_طابق": "natasha.norm.feats_match",
    "ناتاشا_نورم_نورمال_بوس": "natasha.norm.normal_pos",
    "ناتاشا_نورم_نورمال_كلمة": "natasha.norm.normal_word",
    "ناتاشا_نورم_نورماليز": "natasha.norm.normalize",
    "ناتاشا_نورم_ينفليكت_كلمات": "natasha.norm.inflect_words",
    "ناتاشا_نورم_ينفليكت_كلمة": "natasha.norm.inflect_word",
    "ناتاشا_نير_NER_تاجير": "natasha.ner.NERTagger",
    "ناتاشا_نير_NER_تاجير_طبّق": "natasha.ner.NERTagger.map",
    "ناتاشا_نير_NER_ماركوب": "natasha.ner.NERMarkup",
    "ناتاشا_نير_NER_ماركوب_برينت": "natasha.ner.NERMarkup.print",
    "ناتاشا_نير_ادابت_سبانس": "natasha.ner.adapt_spans",
    "ناتاشا_نير_ادابت_ماركوب": "natasha.ner.adapt_markup",
    "ناتاشا_نير_نيوس_NER_تاجير": "natasha.ner.NewsNERTagger",
    "ناتاشا_وبج_ادر": "natasha.obj.Addr",
    "ناتاشا_وبج_ادر_جزء": "natasha.obj.AddrPart",
    "ناتاشا_وبج_اسم": "natasha.obj.Name",
    "ناتاشا_وبج_تاريخ": "natasha.obj.Date",
    "ناتاشا_وبج_سلوت": "natasha.obj.Slot",
    "ناتاشا_وبج_موني": "natasha.obj.Money",
    "ناتاشا_وبج_وبج": "natasha.obj.Obj",
    "ناتاشا_يكستراكتورس_ادابت_طابق": "natasha.extractors.adapt_match",
    "ناتاشا_يكستراكتورس_ادر_يكستراكتور": "natasha.extractors.AddrExtractor",
    "ناتاشا_يكستراكتورس_ادر_يكستراكتور_جد": "natasha.extractors.AddrExtractor.find",
    "ناتاشا_يكستراكتورس_بارسير": "natasha.extractors.Parser",
    "ناتاشا_يكستراكتورس_داتيس_يكستراكتور": "natasha.extractors.DatesExtractor",
    "ناتاشا_يكستراكتورس_طابق": "natasha.extractors.Match",
    "ناتاشا_يكستراكتورس_موني_يكستراكتور": "natasha.extractors.MoneyExtractor",
    "ناتاشا_يكستراكتورس_ناميس_يكستراكتور": "natasha.extractors.NamesExtractor",
    "ناتاشا_يكستراكتورس_يكستراكتور": "natasha.extractors.Extractor",
    "ناتاشا_يكستراكتورس_يكستراكتور_جد": "natasha.extractors.Extractor.find",
    "ناتاشا_يمب_نيوس_يمبيدينج": "natasha.emb.NewsEmbedding",
    "ناتاشا_يمب_يمبيدينج": "natasha.emb.Embedding",
}

NATASHA_CONSTS = {
    "ناتاشا_LOC": "natasha.LOC",
    "ناتاشا_ORG": "natasha.ORG",
    "ناتاشا_PER": "natasha.PER",
    "ناتاشا_بيانات_DATA_DIR": "natasha.data.DATA_DIR",
    "ناتاشا_بيانات_DICT_DIR": "natasha.data.DICT_DIR",
    "ناتاشا_بيانات_EMB_DIR": "natasha.data.EMB_DIR",
    "ناتاشا_بيانات_FIRST": "natasha.data.FIRST",
    "ناتاشا_بيانات_LAST": "natasha.data.LAST",
    "ناتاشا_بيانات_MAYBE_FIRST": "natasha.data.MAYBE_FIRST",
    "ناتاشا_بيانات_MODEL_DIR": "natasha.data.MODEL_DIR",
    "ناتاشا_بيانات_NEWS_MORPH": "natasha.data.NEWS_MORPH",
    "ناتاشا_بيانات_NEWS_NER": "natasha.data.NEWS_NER",
    "ناتاشا_بيانات_NEWS_سينتاكس": "natasha.data.NEWS_SYNTAX",
    "ناتاشا_بيانات_NEWS_يمبيدينج": "natasha.data.NEWS_EMBEDDING",
    "ناتاشا_جرامارس_ادر_كوتيس": "natasha.grammars.addr.QUOTES",
    "ناتاشا_جرامارس_اسم_MAYBE_FIRST": "natasha.grammars.name.MAYBE_FIRST",
    "ناتاشا_جرامارس_موني_كورينسي_EURO": "natasha.grammars.money.Currency.EURO",
    "ناتاشا_جرامارس_موني_كورينسي_دولارس": "natasha.grammars.money.Currency.DOLLARS",
    "ناتاشا_جرامارس_موني_كورينسي_روبليس": "natasha.grammars.money.Currency.RUBLES",
    "ناتاشا_دوك_FEATS": "natasha.doc.FEATS",
    "ناتاشا_دوك_HIDE_LIST": "natasha.doc.HIDE_LIST",
    "ناتاشا_دوك_ORG": "natasha.doc.ORG",
    "ناتاشا_سينتاكس_NEWS_سينتاكس": "natasha.syntax.NEWS_SYNTAX",
    "ناتاشا_شاب_ALPHA": "natasha.shape.ALPHA",
    "ناتاشا_شاب_نونالفا": "natasha.shape.NONALPHA",
    "ناتاشا_كونست_LOC": "natasha.const.LOC",
    "ناتاشا_كونست_ORG": "natasha.const.ORG",
    "ناتاشا_كونست_PER": "natasha.const.PER",
    "ناتاشا_مورف_تاجير_NEWS_MORPH": "natasha.morph.tagger.NEWS_MORPH",
    "ناتاشا_مورف_فوكاب_CACHE_SIZE": "natasha.morph.vocab.CACHE_SIZE",
    "ناتاشا_نورم_ADJ": "natasha.norm.ADJ",
    "ناتاشا_نورم_CASE": "natasha.norm.CASE",
    "ناتاشا_نورم_NOM": "natasha.norm.NOM",
    "ناتاشا_نورم_NOUN": "natasha.norm.NOUN",
    "ناتاشا_نورم_PROPN": "natasha.norm.PROPN",
    "ناتاشا_نورم_VERB": "natasha.norm.VERB",
    "ناتاشا_نورم_جيندير": "natasha.norm.GENDER",
    "ناتاشا_نورم_رقم": "natasha.norm.NUMBER",
    "ناتاشا_نير_NEWS_NER": "natasha.ner.NEWS_NER",
    "ناتاشا_يمب_NEWS_يمبيدينج": "natasha.emb.NEWS_EMBEDDING",
}

IMPORT_MODULES = ['natasha', 'natasha.const', 'natasha.data', 'natasha.doc', 'natasha.emb', 'natasha.extractors', 'natasha.grammars.addr', 'natasha.grammars.date', 'natasha.grammars.money', 'natasha.grammars.name', 'natasha.morph.lemma', 'natasha.morph.tagger', 'natasha.morph.vocab', 'natasha.ner', 'natasha.norm', 'natasha.obj', 'natasha.record', 'natasha.segment', 'natasha.shape', 'natasha.span', 'natasha.syntax']
IMPORT_CHECK = r"(?<![\w.])(?:natasha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NATASHA_HELP = [
    "# natasha - مكتبة natasha للغة APL",
]

_NATASHA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _natasha_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NATASHA_CONSTS:
        return NATASHA_CONSTS[word]
    if word in NATASHA_FUNCS:
        return NATASHA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NATASHA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NATASHA_TOKEN.sub(_natasha_replace, text)
