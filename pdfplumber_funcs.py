"""مولّد تلقائياً — مكتبة pdfplumber لـ APL.

قراءة PDF.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdfplumber، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDFPLUMBER_FUNCS = {
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت": "pdfplumber.page.PDFPageAggregatorWithMarkedContent",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_بداية_تاج": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.begin_tag",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_بينت_مسار": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.paint_path",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_تاج_كور_عنصر": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.tag_cur_item",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_ريندير_حرف": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.render_char",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_ريندير_يماج": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.render_image",
    "بي_دي_اف_بلمبر_باج_PDF_باج_اجريجاتور_ويث_ماركيد_كونتينت_نهاية_تاج": "pdfplumber.page.PDFPageAggregatorWithMarkedContent.end_tag",
    "بي_دي_اف_بلمبر_باج_باج": "pdfplumber.page.Page",
    "بي_دي_اف_بلمبر_باج_باج_أغلق": "pdfplumber.page.Page.close",
    "بي_دي_اف_بلمبر_باج_باج_إلى_قاموس": "pdfplumber.page.Page.to_dict",
    "بي_دي_اف_بلمبر_باج_باج_إلى_يماج": "pdfplumber.page.Page.to_image",
    "بي_دي_اف_بلمبر_باج_باج_اوتسيد_بوكس": "pdfplumber.page.Page.outside_bbox",
    "بي_دي_اف_بلمبر_باج_باج_بارس_وبجيكتس": "pdfplumber.page.Page.parse_objects",
    "بي_دي_اف_بلمبر_باج_باج_بروسيس_وبجيكت": "pdfplumber.page.Page.process_object",
    "بي_دي_اف_بلمبر_باج_باج_بوينت_2_كورد": "pdfplumber.page.Page.point2coord",
    "بي_دي_اف_بلمبر_باج_باج_تكرار_لياوت_وبجيكتس": "pdfplumber.page.Page.iter_layout_objects",
    "بي_دي_اف_بلمبر_باج_باج_جد_تابل": "pdfplumber.page.Page.find_table",
    "بي_دي_اف_بلمبر_باج_باج_جد_تابليس": "pdfplumber.page.Page.find_tables",
    "بي_دي_اف_بلمبر_باج_باج_ديبوج_تابليفيندير": "pdfplumber.page.Page.debug_tablefinder",
    "بي_دي_اف_بلمبر_باج_باج_ديدوب_تشارس": "pdfplumber.page.Page.dedupe_chars",
    "بي_دي_اف_بلمبر_باج_باج_سيرتش": "pdfplumber.page.Page.search",
    "بي_دي_اف_بلمبر_باج_باج_صفّي": "pdfplumber.page.Page.filter",
    "بي_دي_اف_بلمبر_باج_باج_كروب": "pdfplumber.page.Page.crop",
    "بي_دي_اف_بلمبر_باج_باج_ويثين_بوكس": "pdfplumber.page.Page.within_bbox",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_تابل": "pdfplumber.page.Page.extract_table",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_تابليس": "pdfplumber.page.Page.extract_tables",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_كلمات": "pdfplumber.page.Page.extract_words",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_نص": "pdfplumber.page.Page.extract_text",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_نص_أسطر": "pdfplumber.page.Page.extract_text_lines",
    "بي_دي_اف_بلمبر_باج_باج_يكستراكت_نص_سيمبل": "pdfplumber.page.Page.extract_text_simple",
    "بي_دي_اف_بلمبر_باج_توبليفي_قائمة_كوارجس": "pdfplumber.page.tuplify_list_kwargs",
    "بي_دي_اف_بلمبر_باج_تيست_بروبوسيد_بوكس": "pdfplumber.page.test_proposed_bbox",
    "بي_دي_اف_بلمبر_باج_ديريفيد_باج": "pdfplumber.page.DerivedPage",
    "بي_دي_اف_بلمبر_باج_فيكس_فونتنام_بايتات": "pdfplumber.page.fix_fontname_bytes",
    "بي_دي_اف_بلمبر_باج_فيلتيريد_باج": "pdfplumber.page.FilteredPage",
    "بي_دي_اف_بلمبر_باج_كروبيد_باج": "pdfplumber.page.CroppedPage",
    "بي_دي_اف_بلمبر_بدف_PDF": "pdfplumber.pdf.PDF",
    "بي_دي_اف_بلمبر_بدف_PDF_أغلق": "pdfplumber.pdf.PDF.close",
    "بي_دي_اف_بلمبر_بدف_PDF_إلى_قاموس": "pdfplumber.pdf.PDF.to_dict",
    "بي_دي_اف_بلمبر_بدف_PDF_افتح": "pdfplumber.pdf.PDF.open",
    "بي_دي_اف_بلمبر_تابل_اربط_يدج_جمّع": "pdfplumber.table.join_edge_group",
    "بي_دي_اف_بلمبر_تابل_تابل": "pdfplumber.table.Table",
    "بي_دي_اف_بلمبر_تابل_تابل_سيتينجس": "pdfplumber.table.TableSettings",
    "بي_دي_اف_بلمبر_تابل_تابل_سيتينجس_ريسولف": "pdfplumber.table.TableSettings.resolve",
    "بي_دي_اف_بلمبر_تابل_تابل_فيندير": "pdfplumber.table.TableFinder",
    "بي_دي_اف_بلمبر_تابل_تابل_فيندير_جلب_يدجيس": "pdfplumber.table.TableFinder.get_edges",
    "بي_دي_اف_بلمبر_تابل_تابل_يكستراكت": "pdfplumber.table.Table.extract",
    "بي_دي_اف_بلمبر_تابل_رو": "pdfplumber.table.Row",
    "بي_دي_اف_بلمبر_تابل_سناب_يدجيس": "pdfplumber.table.snap_edges",
    "بي_دي_اف_بلمبر_تابل_سيل_جمّع": "pdfplumber.table.CellGroup",
    "بي_دي_اف_بلمبر_تابل_سيلس_إلى_تابليس": "pdfplumber.table.cells_to_tables",
    "بي_دي_اف_بلمبر_تابل_كلمات_إلى_يدجيس_ف": "pdfplumber.table.words_to_edges_v",
    "بي_دي_اف_بلمبر_تابل_كلمات_إلى_يدجيس_ه": "pdfplumber.table.words_to_edges_h",
    "بي_دي_اف_بلمبر_تابل_كولومن": "pdfplumber.table.Column",
    "بي_دي_اف_بلمبر_تابل_ميرج_يدجيس": "pdfplumber.table.merge_edges",
    "بي_دي_اف_بلمبر_تابل_ونسيت_عشري": "pdfplumber.table.UnsetFloat",
    "بي_دي_اف_بلمبر_تابل_يدجيس_إلى_ينتيرسيكتيونس": "pdfplumber.table.edges_to_intersections",
    "بي_دي_اف_بلمبر_تابل_ينتيرسيكتيونس_إلى_سيلس": "pdfplumber.table.intersections_to_cells",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج": "pdfplumber.display.PageImage",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_انسخ": "pdfplumber.display.PageImage.copy",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_اوتلين_تشارس": "pdfplumber.display.PageImage.outline_chars",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_اوتلين_كلمات": "pdfplumber.display.PageImage.outline_words",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_أسطر": "pdfplumber.display.PageImage.draw_lines",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_ريكت": "pdfplumber.display.PageImage.draw_rect",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_ريكتس": "pdfplumber.display.PageImage.draw_rects",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_سطر": "pdfplumber.display.PageImage.draw_line",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_سيركل": "pdfplumber.display.PageImage.draw_circle",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_سيركليس": "pdfplumber.display.PageImage.draw_circles",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_فلين": "pdfplumber.display.PageImage.draw_vline",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_فلينيس": "pdfplumber.display.PageImage.draw_vlines",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_هلين": "pdfplumber.display.PageImage.draw_hline",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_دراو_هلينيس": "pdfplumber.display.PageImage.draw_hlines",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_ديبوج_تابل": "pdfplumber.display.PageImage.debug_table",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_ديبوج_تابليفيندير": "pdfplumber.display.PageImage.debug_tablefinder",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_ريسيت": "pdfplumber.display.PageImage.reset",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_ساف": "pdfplumber.display.PageImage.save",
    "بي_دي_اف_بلمبر_ديسبلي_باج_يماج_شو": "pdfplumber.display.PageImage.show",
    "بي_دي_اف_بلمبر_ديسبلي_جلب_باج_يماج": "pdfplumber.display.get_page_image",
    "بي_دي_اف_بلمبر_ديسبلي_كولورس": "pdfplumber.display.COLORS",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_تري": "pdfplumber.structure.PDFStructTree",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_تري_عند_بارسيد_باج": "pdfplumber.structure.PDFStructTree.on_parsed_page",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_تري_يليمينت_بوكس": "pdfplumber.structure.PDFStructTree.element_bbox",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_يليمينت": "pdfplumber.structure.PDFStructElement",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_يليمينت_إلى_قاموس": "pdfplumber.structure.PDFStructElement.to_dict",
    "بي_دي_اف_بلمبر_ستروكتور_PDF_ستروكت_يليمينت_كل_مسيدس": "pdfplumber.structure.PDFStructElement.all_mcids",
    "بي_دي_اف_بلمبر_ستروكتور_ستروكت_تري_ميسينج": "pdfplumber.structure.StructTreeMissing",
    "بي_دي_اف_بلمبر_ستروكتور_فيندابل": "pdfplumber.structure.Findable",
    "بي_دي_اف_بلمبر_ستروكتور_فيندابل_جد": "pdfplumber.structure.Findable.find",
    "بي_دي_اف_بلمبر_ستروكتور_فيندابل_جد_كل": "pdfplumber.structure.Findable.find_all",
    "بي_دي_اف_بلمبر_كتم_CTM": "pdfplumber.ctm.CTM",
    "بي_دي_اف_بلمبر_كلي_أضف_نص_إلى_مسيدس": "pdfplumber.cli.add_text_to_mcids",
    "بي_دي_اف_بلمبر_كلي_بارس_ارجس": "pdfplumber.cli.parse_args",
    "بي_دي_اف_بلمبر_كلي_بارس_باج_سبيك": "pdfplumber.cli.parse_page_spec",
    "بي_دي_اف_بلمبر_كلي_مين": "pdfplumber.cli.main",
    "بي_دي_اف_بلمبر_كونتينير_كونتينير": "pdfplumber.container.Container",
    "بي_دي_اف_بلمبر_كونتينير_كونتينير_إلى_جسون": "pdfplumber.container.Container.to_json",
    "بي_دي_اف_بلمبر_كونتينير_كونتينير_إلى_قاموس": "pdfplumber.container.Container.to_dict",
    "بي_دي_اف_بلمبر_كونتينير_كونتينير_إلى_كسف": "pdfplumber.container.Container.to_csv",
    "بي_دي_اف_بلمبر_كونتينير_كونتينير_فلوش_ذاكرة_مؤقتة": "pdfplumber.container.Container.flush_cache",
    "بي_دي_اف_بلمبر_كونفيرت_إلى_ب_64": "pdfplumber.convert.to_b64",
    "بي_دي_اف_بلمبر_كونفيرت_جلب_اتر_صفّي": "pdfplumber.convert.get_attr_filter",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير": "pdfplumber.convert.Serializer",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_PDF_تدفق": "pdfplumber.convert.Serializer.do_PDFStream",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_PS_ليتيرال": "pdfplumber.convert.Serializer.do_PSLiteral",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_بايتات": "pdfplumber.convert.Serializer.do_bytes",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_صف": "pdfplumber.convert.Serializer.do_tuple",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_عشري": "pdfplumber.convert.Serializer.do_float",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_قائمة": "pdfplumber.convert.Serializer.do_list",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_قاموس": "pdfplumber.convert.Serializer.do_dict",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_دو_منطقي": "pdfplumber.convert.Serializer.do_bool",
    "بي_دي_اف_بلمبر_كونفيرت_سيرياليزير_سيرياليز": "pdfplumber.convert.Serializer.serialize",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_جلب_قاموس_نوع": "pdfplumber.utils.pdfinternals.get_dict_type",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_ديكود_بسل_قائمة": "pdfplumber.utils.pdfinternals.decode_psl_list",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_ديكود_نص": "pdfplumber.utils.pdfinternals.decode_text",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_ريسولف": "pdfplumber.utils.pdfinternals.resolve",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_ريسولف_اند_ديكود": "pdfplumber.utils.pdfinternals.resolve_and_decode",
    "بي_دي_اف_بلمبر_وتيلس_بدفينتيرنالس_ريسولف_كل": "pdfplumber.utils.pdfinternals.resolve_all",
    "بي_دي_اف_بلمبر_وتيلس_جينيريك_إلى_قائمة": "pdfplumber.utils.generic.to_list",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_اوتسيد_بوكس": "pdfplumber.utils.geometry.outside_bbox",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_بوكس_إلى_ريكت": "pdfplumber.utils.geometry.bbox_to_rect",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_جلب_بوكس_وفيرلاب": "pdfplumber.utils.geometry.get_bbox_overlap",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_ريسيز_وبجيكت": "pdfplumber.utils.geometry.resize_object",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_ريكت_إلى_يدجيس": "pdfplumber.utils.geometry.rect_to_edges",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_سطر_إلى_يدج": "pdfplumber.utils.geometry.line_to_edge",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_سناب_وبجيكتس": "pdfplumber.utils.geometry.snap_objects",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_صفّي_يدجيس": "pdfplumber.utils.geometry.filter_edges",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_كالكولات_اري": "pdfplumber.utils.geometry.calculate_area",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_كروب_إلى_بوكس": "pdfplumber.utils.geometry.crop_to_bbox",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_كليب_وبج": "pdfplumber.utils.geometry.clip_obj",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_كورف_إلى_يدجيس": "pdfplumber.utils.geometry.curve_to_edges",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_موف_وبجيكت": "pdfplumber.utils.geometry.move_object",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_ميرج_بوكسيس": "pdfplumber.utils.geometry.merge_bboxes",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_وبج_إلى_بوكس": "pdfplumber.utils.geometry.obj_to_bbox",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_وبج_إلى_يدجيس": "pdfplumber.utils.geometry.obj_to_edges",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_وبجيكتس_إلى_بوكس": "pdfplumber.utils.geometry.objects_to_bbox",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_وبجيكتس_إلى_ريكت": "pdfplumber.utils.geometry.objects_to_rect",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_ويثين_بوكس": "pdfplumber.utils.geometry.within_bbox",
    "بي_دي_اف_بلمبر_وتيلس_جيوميتري_ينتيرسيكتس_بوكس": "pdfplumber.utils.geometry.intersects_bbox",
    "بي_دي_اف_بلمبر_وتيلس_كلوستيرينج_كلوستير_قائمة": "pdfplumber.utils.clustering.cluster_list",
    "بي_دي_اف_بلمبر_وتيلس_كلوستيرينج_كلوستير_وبجيكتس": "pdfplumber.utils.clustering.cluster_objects",
    "بي_دي_اف_بلمبر_وتيلس_كلوستيرينج_ماك_كلوستير_قاموس": "pdfplumber.utils.clustering.make_cluster_dict",
    "بي_دي_اف_بلمبر_وتيلس_نص_تشارس_إلى_تيكستماب": "pdfplumber.utils.text.chars_to_textmap",
    "بي_دي_اف_بلمبر_وتيلس_نص_جلب_حرف_رتّب_مفتاح": "pdfplumber.utils.text.get_char_sort_key",
    "بي_دي_اف_بلمبر_وتيلس_نص_جلب_سطر_كلوستير_مفتاح": "pdfplumber.utils.text.get_line_cluster_key",
    "بي_دي_اف_بلمبر_وتيلس_نص_ديدوب_تشارس": "pdfplumber.utils.text.dedupe_chars",
    "بي_دي_اف_بلمبر_وتيلس_نص_فاليدات_ديريكتيونس": "pdfplumber.utils.text.validate_directions",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_طبّق": "pdfplumber.utils.text.WordMap",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_طبّق_إلى_تيكستماب": "pdfplumber.utils.text.WordMap.to_textmap",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور": "pdfplumber.utils.text.WordExtractor",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_تكرار_تشارس_إلى_أسطر": "pdfplumber.utils.text.WordExtractor.iter_chars_to_lines",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_تكرار_تشارس_إلى_كلمات": "pdfplumber.utils.text.WordExtractor.iter_chars_to_words",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_تكرار_يكستراكت_توبليس": "pdfplumber.utils.text.WordExtractor.iter_extract_tuples",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_جلب_حرف_دير": "pdfplumber.utils.text.WordExtractor.get_char_dir",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_حرف_بيجينس_جديد_كلمة": "pdfplumber.utils.text.WordExtractor.char_begins_new_word",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_ميرج_تشارس": "pdfplumber.utils.text.WordExtractor.merge_chars",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_يكستراكت_كلمات": "pdfplumber.utils.text.WordExtractor.extract_words",
    "بي_دي_اف_بلمبر_وتيلس_نص_كلمة_يكستراكتور_يكستراكت_وردماب": "pdfplumber.utils.text.WordExtractor.extract_wordmap",
    "بي_دي_اف_بلمبر_وتيلس_نص_كولات_سطر": "pdfplumber.utils.text.collate_line",
    "بي_دي_اف_بلمبر_وتيلس_نص_نص_طبّق": "pdfplumber.utils.text.TextMap",
    "بي_دي_اف_بلمبر_وتيلس_نص_نص_طبّق_إلى_نص": "pdfplumber.utils.text.TextMap.to_string",
    "بي_دي_اف_بلمبر_وتيلس_نص_نص_طبّق_سيرتش": "pdfplumber.utils.text.TextMap.search",
    "بي_دي_اف_بلمبر_وتيلس_نص_نص_طبّق_طابق_إلى_قاموس": "pdfplumber.utils.text.TextMap.match_to_dict",
    "بي_دي_اف_بلمبر_وتيلس_نص_نص_طبّق_يكستراكت_نص_أسطر": "pdfplumber.utils.text.TextMap.extract_text_lines",
    "بي_دي_اف_بلمبر_وتيلس_نص_يكستراكت_كلمات": "pdfplumber.utils.text.extract_words",
    "بي_دي_اف_بلمبر_وتيلس_نص_يكستراكت_نص": "pdfplumber.utils.text.extract_text",
    "بي_دي_اف_بلمبر_وتيلس_نص_يكستراكت_نص_سيمبل": "pdfplumber.utils.text.extract_text_simple",
    "بي_دي_اف_بلمبر_وتيلس_يكسيبتيونس_بدفمينير_استثناء": "pdfplumber.utils.exceptions.PdfminerException",
    "بي_دي_اف_بلمبر_وتيلس_يكسيبتيونس_مالفورميد_PDF_استثناء": "pdfplumber.utils.exceptions.MalformedPDFException",
}

PDFPLUMBER_CONSTS = {
    "بي_دي_اف_بلمبر_باج_TYPE_تشيكينج": "pdfplumber.page.TYPE_CHECKING",
    "بي_دي_اف_بلمبر_تابل_TYPE_تشيكينج": "pdfplumber.table.TYPE_CHECKING",
    "بي_دي_اف_بلمبر_تابل_UNSET": "pdfplumber.table.UNSET",
    "بي_دي_اف_بلمبر_تابل_افتراضي_JOIN_توليرانك": "pdfplumber.table.DEFAULT_JOIN_TOLERANCE",
    "بي_دي_اف_بلمبر_تابل_افتراضي_MIN_WORDS_فيرتيكال": "pdfplumber.table.DEFAULT_MIN_WORDS_VERTICAL",
    "بي_دي_اف_بلمبر_تابل_افتراضي_MIN_WORDS_هوريزونتال": "pdfplumber.table.DEFAULT_MIN_WORDS_HORIZONTAL",
    "بي_دي_اف_بلمبر_تابل_افتراضي_SNAP_توليرانك": "pdfplumber.table.DEFAULT_SNAP_TOLERANCE",
    "بي_دي_اف_بلمبر_ديسبلي_TYPE_تشيكينج": "pdfplumber.display.TYPE_CHECKING",
    "بي_دي_اف_بلمبر_ديسبلي_افتراضي_ريسولوتيون": "pdfplumber.display.DEFAULT_RESOLUTION",
    "بي_دي_اف_بلمبر_ديسبلي_افتراضي_ستروك_WIDTH": "pdfplumber.display.DEFAULT_STROKE_WIDTH",
    "بي_دي_اف_بلمبر_ستروكتور_TYPE_تشيكينج": "pdfplumber.structure.TYPE_CHECKING",
    "بي_دي_اف_بلمبر_وتيلس_افتراضي_X_توليرانك": "pdfplumber.utils.DEFAULT_X_TOLERANCE",
    "بي_دي_اف_بلمبر_وتيلس_افتراضي_X_دينسيتي": "pdfplumber.utils.DEFAULT_X_DENSITY",
    "بي_دي_اف_بلمبر_وتيلس_افتراضي_Y_توليرانك": "pdfplumber.utils.DEFAULT_Y_TOLERANCE",
    "بي_دي_اف_بلمبر_وتيلس_افتراضي_Y_دينسيتي": "pdfplumber.utils.DEFAULT_Y_DENSITY",
    "بي_دي_اف_بلمبر_وتيلس_جينيريك_TYPE_تشيكينج": "pdfplumber.utils.generic.TYPE_CHECKING",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_CHAR_DIR": "pdfplumber.utils.text.DEFAULT_CHAR_DIR",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_LINE_DIR": "pdfplumber.utils.text.DEFAULT_LINE_DIR",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_X_توليرانك": "pdfplumber.utils.text.DEFAULT_X_TOLERANCE",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_X_دينسيتي": "pdfplumber.utils.text.DEFAULT_X_DENSITY",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_Y_توليرانك": "pdfplumber.utils.text.DEFAULT_Y_TOLERANCE",
    "بي_دي_اف_بلمبر_وتيلس_نص_افتراضي_Y_دينسيتي": "pdfplumber.utils.text.DEFAULT_Y_DENSITY",
}

IMPORT_MODULES = ['pdfplumber', 'pdfplumber.cli', 'pdfplumber.container', 'pdfplumber.convert', 'pdfplumber.ctm', 'pdfplumber.display', 'pdfplumber.page', 'pdfplumber.pdf', 'pdfplumber.repair', 'pdfplumber.structure', 'pdfplumber.table', 'pdfplumber.utils', 'pdfplumber.utils.clustering', 'pdfplumber.utils.exceptions', 'pdfplumber.utils.generic', 'pdfplumber.utils.geometry', 'pdfplumber.utils.pdfinternals', 'pdfplumber.utils.text']
IMPORT_CHECK = r"(?<![\w.])(?:pdfplumber)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDFPLUMBER_HELP = [
    "# pdfplumber - قراءة PDF",
]

_PDFPLUMBER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdfplumber_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDFPLUMBER_CONSTS:
        return PDFPLUMBER_CONSTS[word]
    if word in PDFPLUMBER_FUNCS:
        return PDFPLUMBER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDFPLUMBER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDFPLUMBER_TOKEN.sub(_pdfplumber_replace, text)
