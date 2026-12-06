# مكتبة natasha للغة APL

مكتبة natasha للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `natasha`.

## التثبيت

```
عمار مكتبة تحميل natasha
```

أو من داخل مشروعك:

```apl
استورد natasha
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `natasha`، فلازم تكون متسطبة:

```
pip install natasha
```

## الكلمات اللي بتضيفها

**190 عنصراً عربياً** (الدوال: 150، الثوابت: 40).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ناتاشا_بيانات_حمّل_قاموس` | `natasha.data.load_dict` | دالة |
| `ناتاشا_جرامارس_ادر_ادر_جزء` | `natasha.grammars.addr.AddrPart` | دالة |
| `ناتاشا_جرامارس_ادر_بويلدينج` | `natasha.grammars.addr.Building` | دالة |
| `ناتاشا_جرامارس_ادر_روم` | `natasha.grammars.addr.Room` | دالة |
| `ناتاشا_جرامارس_ادر_ريجيون` | `natasha.grammars.addr.Region` | دالة |
| `ناتاشا_جرامارس_ادر_ريون` | `natasha.grammars.addr.Raion` | دالة |
| `ناتاشا_جرامارس_ادر_ستريت` | `natasha.grammars.addr.Street` | دالة |
| `ناتاشا_جرامارس_ادر_سيتليمينت` | `natasha.grammars.addr.Settlement` | دالة |
| `ناتاشا_جرامارس_ادر_فهرس` | `natasha.grammars.addr.Index` | دالة |
| `ناتاشا_جرامارس_ادر_قيمة` | `natasha.grammars.addr.value` | دالة |
| `ناتاشا_جرامارس_ادر_كاونتري` | `natasha.grammars.addr.Country` | دالة |
| `ناتاشا_جرامارس_اسم_اسم` | `natasha.grammars.name.Name` | دالة |
| `ناتاشا_جرامارس_تاريخ_تاريخ` | `natasha.grammars.date.Date` | دالة |
| `ناتاشا_جرامارس_موني_كورينسي` | `natasha.grammars.money.Currency` | دالة |
| `ناتاشا_جرامارس_موني_موني` | `natasha.grammars.money.Money` | دالة |
| `ناتاشا_جرامارس_موني_نورماليز_فراكتيون` | `natasha.grammars.money.normalize_fraction` | دالة |
| `ناتاشا_جرامارس_موني_نورماليز_ينتيجير` | `natasha.grammars.money.normalize_integer` | دالة |
| `ناتاشا_دوك_ادابت_توكين` | `natasha.doc.adapt_token` | دالة |
| `ناتاشا_دوك_ادابت_سبانس` | `natasha.doc.adapt_spans` | دالة |
| `ناتاشا_دوك_ادابت_سينت` | `natasha.doc.adapt_sent` | دالة |
| `ناتاشا_دوك_امسح_ينفيلوبيس` | `natasha.doc.clear_envelopes` | دالة |
| `ناتاشا_دوك_بارس_سينتاكس_دوك` | `natasha.doc.parse_syntax_doc` | دالة |
| `ناتاشا_دوك_تاج_مورف_دوك` | `natasha.doc.tag_morph_doc` | دالة |
| `ناتاشا_دوك_تاج_نير_دوك` | `natasha.doc.tag_ner_doc` | دالة |
| `ناتاشا_دوك_دوك` | `natasha.doc.Doc` | دالة |
| `ناتاشا_دوك_دوك_امسح_ينفيلوبيس` | `natasha.doc.Doc.clear_envelopes` | دالة |
| `ناتاشا_دوك_دوك_بارس_سينتاكس` | `natasha.doc.Doc.parse_syntax` | دالة |
| `ناتاشا_دوك_دوك_تاج_مورف` | `natasha.doc.Doc.tag_morph` | دالة |
| `ناتاشا_دوك_دوك_تاج_نير` | `natasha.doc.Doc.tag_ner` | دالة |
| `ناتاشا_دوك_دوك_توكين` | `natasha.doc.DocToken` | دالة |
| `ناتاشا_دوك_دوك_توكين_ليماتيز` | `natasha.doc.DocToken.lemmatize` | دالة |
| `ناتاشا_دوك_دوك_سبان` | `natasha.doc.DocSpan` | دالة |
| `ناتاشا_دوك_دوك_سبان_نورماليز` | `natasha.doc.DocSpan.normalize` | دالة |
| `ناتاشا_دوك_دوك_سبان_يكستراكت_فاكت` | `natasha.doc.DocSpan.extract_fact` | دالة |
| `ناتاشا_دوك_دوك_سيجمينت` | `natasha.doc.Doc.segment` | دالة |
| `ناتاشا_دوك_دوك_سينت` | `natasha.doc.DocSent` | دالة |
| `ناتاشا_دوك_دوك_فاكت` | `natasha.doc.DocFact` | دالة |
| `ناتاشا_دوك_دوك_ينفيلوب_سبان_توكينس` | `natasha.doc.Doc.envelop_span_tokens` | دالة |
| `ناتاشا_دوك_دوك_ينفيلوب_سينت_توكينس` | `natasha.doc.Doc.envelop_sent_tokens` | دالة |
| `ناتاشا_دوك_دوك_ينفيلوب_سينت_سبانس` | `natasha.doc.Doc.envelop_sent_spans` | دالة |
| `ناتاشا_دوك_ريكورد` | `natasha.doc.Record` | دالة |
| `ناتاشا_دوك_سيجمينت_دوك` | `natasha.doc.segment_doc` | دالة |
| `ناتاشا_دوك_سينت_كلمات` | `natasha.doc.sent_words` | دالة |
| `ناتاشا_دوك_سينتاكس_ماركوب` | `natasha.doc.syntax_markup` | دالة |
| `ناتاشا_دوك_فورمات_فيتس` | `natasha.doc.format_feats` | دالة |
| `ناتاشا_دوك_كابيد_نص` | `natasha.doc.capped_str` | دالة |
| `ناتاشا_دوك_كومباكت_ريبر` | `natasha.doc.compact_repr` | دالة |
| `ناتاشا_دوك_مورف_ماركوب` | `natasha.doc.morph_markup` | دالة |
| `ناتاشا_دوك_نير_ماركوب` | `natasha.doc.ner_markup` | دالة |
| `ناتاشا_دوك_وفسيت_سينتاكس` | `natasha.doc.offset_syntax` | دالة |
| `ناتاشا_دوك_ينجيكت_سينتاكس` | `natasha.doc.inject_syntax` | دالة |
| `ناتاشا_دوك_ينجيكت_مورف` | `natasha.doc.inject_morph` | دالة |
| `ناتاشا_دوك_ينفيلوب_سبان_توكينس` | `natasha.doc.envelop_span_tokens` | دالة |
| `ناتاشا_دوك_ينفيلوب_سينت_توكينس` | `natasha.doc.envelop_sent_tokens` | دالة |
| `ناتاشا_دوك_ينفيلوب_سينت_سبانس` | `natasha.doc.envelop_sent_spans` | دالة |
| `ناتاشا_ريكورد_بارس_انوتاتيون` | `natasha.record.parse_annotation` | دالة |
| `ناتاشا_ريكورد_ريكورد` | `natasha.record.Record` | دالة |
| `ناتاشا_ريكورد_ريكورد_فروم_جسون` | `natasha.record.Record.from_json` | دالة |
| `ناتاشا_سبان_ادابت_سبانس` | `natasha.span.adapt_spans` | دالة |
| `ناتاشا_سبان_سبان` | `natasha.span.Span` | دالة |
| `ناتاشا_سبان_وفسيت_سبانس` | `natasha.span.offset_spans` | دالة |
| `ناتاشا_سبان_ينفيلوب_سبانس` | `natasha.span.envelop_spans` | دالة |
| `ناتاشا_سيجمينت_ادابت_توكين` | `natasha.segment.adapt_token` | دالة |
| `ناتاشا_سيجمينت_ادابت_سينت` | `natasha.segment.adapt_sent` | دالة |
| `ناتاشا_سيجمينت_توكين` | `natasha.segment.Token` | دالة |
| `ناتاشا_سيجمينت_سيجمينتير` | `natasha.segment.Segmenter` | دالة |
| `ناتاشا_سيجمينت_سيجمينتير_توكينيز` | `natasha.segment.Segmenter.tokenize` | دالة |
| `ناتاشا_سيجمينت_سيجمينتير_سينتينيز` | `natasha.segment.Segmenter.sentenize` | دالة |
| `ناتاشا_سيجمينت_سينت` | `natasha.segment.Sent` | دالة |
| `ناتاشا_سينتاكس_ادابت_توكينس` | `natasha.syntax.adapt_tokens` | دالة |
| `ناتاشا_سينتاكس_ادابت_ماركوب` | `natasha.syntax.adapt_markup` | دالة |
| `ناتاشا_سينتاكس_برينت_ماركوب` | `natasha.syntax.print_markup` | دالة |
| `ناتاشا_سينتاكس_توكين_ديبس` | `natasha.syntax.token_deps` | دالة |
| `ناتاشا_سينتاكس_سينتاكس_بارسير` | `natasha.syntax.SyntaxParser` | دالة |
| `ناتاشا_سينتاكس_سينتاكس_بارسير_طبّق` | `natasha.syntax.SyntaxParser.map` | دالة |
| `ناتاشا_سينتاكس_سينتاكس_توكين` | `natasha.syntax.SyntaxToken` | دالة |
| `ناتاشا_سينتاكس_سينتاكس_ماركوب` | `natasha.syntax.SyntaxMarkup` | دالة |
| `ناتاشا_سينتاكس_سينتاكس_ماركوب_برينت` | `natasha.syntax.SyntaxMarkup.print` | دالة |
| `ناتاشا_سينتاكس_ماركوب_كلمات` | `natasha.syntax.markup_words` | دالة |
| `ناتاشا_سينتاكس_نيوس_سينتاكس_بارسير` | `natasha.syntax.NewsSyntaxParser` | دالة |
| `ناتاشا_شاب_ريكوفير_جزء_شاب` | `natasha.shape.recover_part_shape` | دالة |
| `ناتاشا_شاب_ريكوفير_شاب` | `natasha.shape.recover_shape` | دالة |
| `ناتاشا_شاب_ريكوفير_شاب_2` | `natasha.shape.recover_shape_` | دالة |
| `ناتاشا_شاب_شاب_أجزاء` | `natasha.shape.shape_parts` | دالة |
| `ناتاشا_شاب_شاب_ريكوفير_خطأ` | `natasha.shape.ShapeRecoverError` | دالة |
| `ناتاشا_مورف_تاجير_ادابت_توكينس` | `natasha.morph.tagger.adapt_tokens` | دالة |
| `ناتاشا_مورف_تاجير_ادابت_ماركوب` | `natasha.morph.tagger.adapt_markup` | دالة |
| `ناتاشا_مورف_تاجير_برينت_ماركوب` | `natasha.morph.tagger.print_markup` | دالة |
| `ناتاشا_مورف_تاجير_فورمات_تاج` | `natasha.morph.tagger.format_tag` | دالة |
| `ناتاشا_مورف_تاجير_فورمات_ماركوب` | `natasha.morph.tagger.format_markup` | دالة |
| `ناتاشا_مورف_تاجير_مورف_تاجير` | `natasha.morph.tagger.MorphTagger` | دالة |
| `ناتاشا_مورف_تاجير_مورف_تاجير_طبّق` | `natasha.morph.tagger.MorphTagger.map` | دالة |
| `ناتاشا_مورف_تاجير_مورف_توكين` | `natasha.morph.tagger.MorphToken` | دالة |
| `ناتاشا_مورف_تاجير_مورف_ماركوب` | `natasha.morph.tagger.MorphMarkup` | دالة |
| `ناتاشا_مورف_تاجير_مورف_ماركوب_برينت` | `natasha.morph.tagger.MorphMarkup.print` | دالة |
| `ناتاشا_مورف_تاجير_نيوس_مورف_تاجير` | `natasha.morph.tagger.NewsMorphTagger` | دالة |
| `ناتاشا_مورف_فوكاب_مورف_فورم` | `natasha.morph.vocab.MorphForm` | دالة |
| `ناتاشا_مورف_فوكاب_مورف_فورم_ينفليكت` | `natasha.morph.vocab.MorphForm.inflect` | دالة |
| `ناتاشا_مورف_فوكاب_مورف_فوكاب` | `natasha.morph.vocab.MorphVocab` | دالة |
| `ناتاشا_مورف_فوكاب_مورف_فوكاب_بارس` | `natasha.morph.vocab.MorphVocab.parse` | دالة |
| `ناتاشا_مورف_فوكاب_مورف_فوكاب_ليماتيز` | `natasha.morph.vocab.MorphVocab.lemmatize` | دالة |
| `ناتاشا_مورف_فوكاب_ود_بوس` | `natasha.morph.vocab.ud_pos` | دالة |
| `ناتاشا_مورف_فوكاب_ود_فيتس` | `natasha.morph.vocab.ud_feats` | دالة |
| `ناتاشا_مورف_فوكاب_وك_جرامس` | `natasha.morph.vocab.oc_grams` | دالة |
| `ناتاشا_مورف_ليما_بوس_سيم` | `natasha.morph.lemma.pos_sim` | دالة |
| `ناتاشا_مورف_ليما_بيست_فورم` | `natasha.morph.lemma.best_form` | دالة |
| `ناتاشا_مورف_ليما_جرامس_سيم` | `natasha.morph.lemma.grams_sim` | دالة |
| `ناتاشا_مورف_ليما_فيتس_سيم` | `natasha.morph.lemma.feats_sim` | دالة |
| `ناتاشا_مورف_ليما_ليماتيز` | `natasha.morph.lemma.lemmatize` | دالة |
| `ناتاشا_مورف_ليما_نورمال_بوس` | `natasha.morph.lemma.normal_pos` | دالة |
| `ناتاشا_مورف_ليما_نورمال_كلمة` | `natasha.morph.lemma.normal_word` | دالة |
| `ناتاشا_نورم_بوس_طابق` | `natasha.norm.pos_match` | دالة |
| `ناتاشا_نورم_ريكوفير_سباسيس` | `natasha.norm.recover_spaces` | دالة |
| `ناتاشا_نورم_ريكوفير_شابيس` | `natasha.norm.recover_shapes` | دالة |
| `ناتاشا_نورم_سيليكت_فورم` | `natasha.norm.select_form` | دالة |
| `ناتاشا_نورم_سيليكت_ينفليكتابل` | `natasha.norm.select_inflectable` | دالة |
| `ناتاشا_نورم_سينتاكس_نورماليز` | `natasha.norm.syntax_normalize` | دالة |
| `ناتاشا_نورم_فورم_طابق` | `natasha.norm.form_match` | دالة |
| `ناتاشا_نورم_فيتس_طابق` | `natasha.norm.feats_match` | دالة |
| `ناتاشا_نورم_نورمال_بوس` | `natasha.norm.normal_pos` | دالة |
| `ناتاشا_نورم_نورمال_كلمة` | `natasha.norm.normal_word` | دالة |
| `ناتاشا_نورم_نورماليز` | `natasha.norm.normalize` | دالة |
| `ناتاشا_نورم_ينفليكت_كلمات` | `natasha.norm.inflect_words` | دالة |
| `ناتاشا_نورم_ينفليكت_كلمة` | `natasha.norm.inflect_word` | دالة |
| `ناتاشا_نير_NER_تاجير` | `natasha.ner.NERTagger` | دالة |
| `ناتاشا_نير_NER_تاجير_طبّق` | `natasha.ner.NERTagger.map` | دالة |
| `ناتاشا_نير_NER_ماركوب` | `natasha.ner.NERMarkup` | دالة |
| `ناتاشا_نير_NER_ماركوب_برينت` | `natasha.ner.NERMarkup.print` | دالة |
| `ناتاشا_نير_ادابت_سبانس` | `natasha.ner.adapt_spans` | دالة |
| `ناتاشا_نير_ادابت_ماركوب` | `natasha.ner.adapt_markup` | دالة |
| `ناتاشا_نير_نيوس_NER_تاجير` | `natasha.ner.NewsNERTagger` | دالة |
| `ناتاشا_وبج_ادر` | `natasha.obj.Addr` | دالة |
| `ناتاشا_وبج_ادر_جزء` | `natasha.obj.AddrPart` | دالة |
| `ناتاشا_وبج_اسم` | `natasha.obj.Name` | دالة |
| `ناتاشا_وبج_تاريخ` | `natasha.obj.Date` | دالة |
| `ناتاشا_وبج_سلوت` | `natasha.obj.Slot` | دالة |
| `ناتاشا_وبج_موني` | `natasha.obj.Money` | دالة |
| `ناتاشا_وبج_وبج` | `natasha.obj.Obj` | دالة |
| `ناتاشا_يكستراكتورس_ادابت_طابق` | `natasha.extractors.adapt_match` | دالة |
| `ناتاشا_يكستراكتورس_ادر_يكستراكتور` | `natasha.extractors.AddrExtractor` | دالة |
| `ناتاشا_يكستراكتورس_ادر_يكستراكتور_جد` | `natasha.extractors.AddrExtractor.find` | دالة |
| `ناتاشا_يكستراكتورس_بارسير` | `natasha.extractors.Parser` | دالة |
| `ناتاشا_يكستراكتورس_داتيس_يكستراكتور` | `natasha.extractors.DatesExtractor` | دالة |
| `ناتاشا_يكستراكتورس_طابق` | `natasha.extractors.Match` | دالة |
| `ناتاشا_يكستراكتورس_موني_يكستراكتور` | `natasha.extractors.MoneyExtractor` | دالة |
| `ناتاشا_يكستراكتورس_ناميس_يكستراكتور` | `natasha.extractors.NamesExtractor` | دالة |
| `ناتاشا_يكستراكتورس_يكستراكتور` | `natasha.extractors.Extractor` | دالة |
| `ناتاشا_يكستراكتورس_يكستراكتور_جد` | `natasha.extractors.Extractor.find` | دالة |
| `ناتاشا_يمب_نيوس_يمبيدينج` | `natasha.emb.NewsEmbedding` | دالة |
| `ناتاشا_يمب_يمبيدينج` | `natasha.emb.Embedding` | دالة |
| `ناتاشا_LOC` | `natasha.LOC` | ثابت |
| `ناتاشا_ORG` | `natasha.ORG` | ثابت |
| `ناتاشا_PER` | `natasha.PER` | ثابت |
| `ناتاشا_بيانات_DATA_DIR` | `natasha.data.DATA_DIR` | ثابت |
| `ناتاشا_بيانات_DICT_DIR` | `natasha.data.DICT_DIR` | ثابت |
| `ناتاشا_بيانات_EMB_DIR` | `natasha.data.EMB_DIR` | ثابت |
| `ناتاشا_بيانات_FIRST` | `natasha.data.FIRST` | ثابت |
| `ناتاشا_بيانات_LAST` | `natasha.data.LAST` | ثابت |
| `ناتاشا_بيانات_MAYBE_FIRST` | `natasha.data.MAYBE_FIRST` | ثابت |
| `ناتاشا_بيانات_MODEL_DIR` | `natasha.data.MODEL_DIR` | ثابت |
| `ناتاشا_بيانات_NEWS_MORPH` | `natasha.data.NEWS_MORPH` | ثابت |
| `ناتاشا_بيانات_NEWS_NER` | `natasha.data.NEWS_NER` | ثابت |
| `ناتاشا_بيانات_NEWS_سينتاكس` | `natasha.data.NEWS_SYNTAX` | ثابت |
| `ناتاشا_بيانات_NEWS_يمبيدينج` | `natasha.data.NEWS_EMBEDDING` | ثابت |
| `ناتاشا_جرامارس_ادر_كوتيس` | `natasha.grammars.addr.QUOTES` | ثابت |
| `ناتاشا_جرامارس_اسم_MAYBE_FIRST` | `natasha.grammars.name.MAYBE_FIRST` | ثابت |
| `ناتاشا_جرامارس_موني_كورينسي_EURO` | `natasha.grammars.money.Currency.EURO` | ثابت |
| `ناتاشا_جرامارس_موني_كورينسي_دولارس` | `natasha.grammars.money.Currency.DOLLARS` | ثابت |
| `ناتاشا_جرامارس_موني_كورينسي_روبليس` | `natasha.grammars.money.Currency.RUBLES` | ثابت |
| `ناتاشا_دوك_FEATS` | `natasha.doc.FEATS` | ثابت |
| `ناتاشا_دوك_HIDE_LIST` | `natasha.doc.HIDE_LIST` | ثابت |
| `ناتاشا_دوك_ORG` | `natasha.doc.ORG` | ثابت |
| `ناتاشا_سينتاكس_NEWS_سينتاكس` | `natasha.syntax.NEWS_SYNTAX` | ثابت |
| `ناتاشا_شاب_ALPHA` | `natasha.shape.ALPHA` | ثابت |
| `ناتاشا_شاب_نونالفا` | `natasha.shape.NONALPHA` | ثابت |
| `ناتاشا_كونست_LOC` | `natasha.const.LOC` | ثابت |
| `ناتاشا_كونست_ORG` | `natasha.const.ORG` | ثابت |
| `ناتاشا_كونست_PER` | `natasha.const.PER` | ثابت |
| `ناتاشا_مورف_تاجير_NEWS_MORPH` | `natasha.morph.tagger.NEWS_MORPH` | ثابت |
| `ناتاشا_مورف_فوكاب_CACHE_SIZE` | `natasha.morph.vocab.CACHE_SIZE` | ثابت |
| `ناتاشا_نورم_ADJ` | `natasha.norm.ADJ` | ثابت |
| `ناتاشا_نورم_CASE` | `natasha.norm.CASE` | ثابت |
| `ناتاشا_نورم_NOM` | `natasha.norm.NOM` | ثابت |
| `ناتاشا_نورم_NOUN` | `natasha.norm.NOUN` | ثابت |
| `ناتاشا_نورم_PROPN` | `natasha.norm.PROPN` | ثابت |
| `ناتاشا_نورم_VERB` | `natasha.norm.VERB` | ثابت |
| `ناتاشا_نورم_جيندير` | `natasha.norm.GENDER` | ثابت |
| `ناتاشا_نورم_رقم` | `natasha.norm.NUMBER` | ثابت |
| `ناتاشا_نير_NEWS_NER` | `natasha.ner.NEWS_NER` | ثابت |
| `ناتاشا_يمب_NEWS_يمبيدينج` | `natasha.emb.NEWS_EMBEDDING` | ثابت |
