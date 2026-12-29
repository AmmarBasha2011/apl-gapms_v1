"""مولّد تلقائياً — مكتبة gapms_v1 لـ APL.

مكتبة gapms_v1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gapms_v1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GAPMS_V1_FUNCS = {
    "مكتبة_اسيسمينت_أول_كودينج_أساس": "gapms_v1.assessment.first_coding_base",
    "مكتبة_اسيسمينت_اسيس": "gapms_v1.assessment.assess",
    "مكتبة_اسيسمينت_باونداري": "gapms_v1.assessment.boundary",
    "مكتبة_اسيسمينت_بيوند": "gapms_v1.assessment.beyond",
    "مكتبة_اسيسمينت_ريلاتيونشيب": "gapms_v1.assessment.relationship",
    "مكتبة_اسيسمينت_سوبورتينج": "gapms_v1.assessment.supporting",
    "مكتبة_اسيسمينت_فرام_عند": "gapms_v1.assessment.frame_at",
    "مكتبة_اسيسمينت_موديل_فهرس": "gapms_v1.assessment.ModelIndex",
    "مكتبة_اسيسمينت_موديل_فهرس_وفيرلاب": "gapms_v1.assessment.ModelIndex.overlap",
    "مكتبة_اسيسمينت_نون_نيستيد": "gapms_v1.assessment.non_nested",
    "مكتبة_اسيسمينت_وبستريم_ريسيدوي": "gapms_v1.assessment.upstream_residue",
    "مكتبة_اسيسمينت_ينترون_كونتينينج": "gapms_v1.assessment.intron_containing",
    "مكتبة_اسيسمينت_ينتيرفال_وفيرلاب": "gapms_v1.assessment.interval_overlap",
    "مكتبة_انوتاتيون_يو_اتريبوت_قيم": "gapms_v1.annotation_io.attribute_values",
    "مكتبة_انوتاتيون_يو_اتريبوتيس": "gapms_v1.annotation_io.attributes",
    "مكتبة_انوتاتيون_يو_افتح_نص": "gapms_v1.annotation_io.open_text",
    "مكتبة_انوتاتيون_يو_اقرأ_ريكوردس": "gapms_v1.annotation_io.read_records",
    "مكتبة_انوتاتيون_يو_اقرأ_نوديس": "gapms_v1.annotation_io.read_nodes",
    "مكتبة_انوتاتيون_يو_انوتاتيون_روس": "gapms_v1.annotation_io.annotation_rows",
    "مكتبة_انوتاتيون_يو_بريسينت": "gapms_v1.annotation_io.present",
    "مكتبة_انوتاتيون_يو_جتف_مفتاح_وردير": "gapms_v1.annotation_io.gtf_key_order",
    "مكتبة_انوتاتيون_يو_ريسولف_بارينتس": "gapms_v1.annotation_io.resolve_parents",
    "مكتبة_انوتاتيون_يو_ريكورد": "gapms_v1.annotation_io.Record",
    "مكتبة_انوتاتيون_يو_سيبارات_بروتينس": "gapms_v1.annotation_io.separate_proteins",
    "مكتبة_انوتاتيون_يو_سيبارات_سبانس": "gapms_v1.annotation_io.separate_spans",
    "مكتبة_انوتاتيون_يو_نود": "gapms_v1.annotation_io.Node",
    "مكتبة_انوتاتيون_يو_هل_جف_3": "gapms_v1.annotation_io.is_gff3",
    "مكتبة_انوتاتيون_يو_وفيرلاب": "gapms_v1.annotation_io.overlap",
    "مكتبة_انوتاتيون_يو_يدينتيتيس": "gapms_v1.annotation_io.identities",
    "مكتبة_اوتبوتس_اسيسيد_سكوريس": "gapms_v1.outputs.assessed_scores",
    "مكتبة_اوتبوتس_بوبليش": "gapms_v1.outputs.publish",
    "مكتبة_اوتبوتس_ديكوديد": "gapms_v1.outputs.decoded",
    "مكتبة_اوتبوتس_رنا_سوبورت": "gapms_v1.outputs.rna_support",
    "مكتبة_اوتبوتس_ريفريش_ريبورت": "gapms_v1.outputs.refresh_report",
    "مكتبة_اوتبوتس_ريفيو_فيتوريس": "gapms_v1.outputs.review_features",
    "مكتبة_اوتبوتس_ريكوردس": "gapms_v1.outputs.records",
    "مكتبة_اوتبوتس_سكور_تابل": "gapms_v1.outputs.score_table",
    "مكتبة_اوتبوتس_ليجاسي_سكوريس": "gapms_v1.outputs.legacy_scores",
    "مكتبة_اوتبوتس_يكسبوس": "gapms_v1.outputs.expose",
    "مكتبة_بروتين_مابير_بروتين_ماتشير": "gapms_v1.protein_mapper.ProteinMatcher",
    "مكتبة_بروتين_مابير_بروتين_ماتشير_طبّق": "gapms_v1.protein_mapper.ProteinMatcher.map",
    "مكتبة_بروتين_مابير_بروتين_ماتشير_فروم_ملف": "gapms_v1.protein_mapper.ProteinMatcher.from_file",
    "مكتبة_بيبتيديس_حمّل_بيبتيديس": "gapms_v1.peptides.load_peptides",
    "مكتبة_رناسيق_بام_فهرس_كانديداتيس": "gapms_v1.rnaseq.bam_index_candidates",
    "مكتبة_رناسيق_جد_تول": "gapms_v1.rnaseq.find_tool",
    "مكتبة_رناسيق_ريكونستروكت": "gapms_v1.rnaseq.reconstruct",
    "مكتبة_رناسيق_فاليدات_بام": "gapms_v1.rnaseq.validate_bam",
    "مكتبة_رناسيق_كانونيكاليز_ترانسكريبتس": "gapms_v1.rnaseq.canonicalize_transcripts",
    "مكتبة_رناسيق_ينديكسيد_بام": "gapms_v1.rnaseq.indexed_bam",
    "مكتبة_ريبورت_فيجور_وفيرفيو": "gapms_v1.report_figure.overview",
    "مكتبة_ريفينيمينت_بدء_باكجراوند": "gapms_v1.refinement.start_background",
    "مكتبة_ريفينيمينت_ديكوي": "gapms_v1.refinement.decoy",
    "مكتبة_ريفينيمينت_ريفين_انوتاتيونس": "gapms_v1.refinement.refine_annotations",
    "مكتبة_ريفينيمينت_طول_بين": "gapms_v1.refinement.length_bin",
    "مكتبة_ريفينيمينت_كليفاج": "gapms_v1.refinement.cleavage",
    "مكتبة_ريفينيمينت_كودون_بوينت": "gapms_v1.refinement.codon_point",
    "مكتبة_ريفينيمينت_مشرّح": "gapms_v1.refinement.sliced",
    "مكتبة_ريفينيمينت_ورديريد": "gapms_v1.refinement.ordered",
    "مكتبة_كلاسيفيكاتيون_شغّل": "gapms_v1.classification.run",
    "مكتبة_كلاسيفيكاتيون_فيتوريس": "gapms_v1.classification.features",
    "مكتبة_كلاسيفيكاتيون_كلاسيفي": "gapms_v1.classification.classify",
    "مكتبة_كلي_بارسير": "gapms_v1.cli.parser",
    "مكتبة_كلي_بوسيتيف": "gapms_v1.cli.positive",
    "مكتبة_كلي_مين": "gapms_v1.cli.main",
    "مكتبة_كومون_اقرأ_تابل": "gapms_v1.common.read_table",
    "مكتبة_كومون_اكتب_تابل": "gapms_v1.common.write_table",
    "مكتبة_كومون_اكتب_جسون": "gapms_v1.common.write_json",
    "مكتبة_كومون_ستابل_يد": "gapms_v1.common.stable_id",
    "مكتبة_كومون_شغّل_كوماند": "gapms_v1.common.run_command",
    "مكتبة_كومون_ينبوت_يدينتيتي": "gapms_v1.common.input_identity",
    "مكتبة_كونسينسوس_ينجين_اكتب_يفيدينك": "gapms_v1.consensus_engine.write_evidence",
    "مكتبة_كونسينسوس_ينجين_بريبار": "gapms_v1.consensus_engine.prepare",
    "مكتبة_كونسينسوس_ينجين_جراف_موديل": "gapms_v1.consensus_engine.GraphModel",
    "مكتبة_كونسينسوس_ينجين_فيدباك_موديل": "gapms_v1.consensus_engine.feedback_model",
    "مكتبة_كونسينسوس_ينجين_فينيش": "gapms_v1.consensus_engine.finish",
    "مكتبة_كونسينسوس_ينجين_كونسينسوس_بروتينس": "gapms_v1.consensus_engine.consensus_proteins",
    "مكتبة_كونسينسوس_ينجين_نورماليز_ساورسيس": "gapms_v1.consensus_engine.normalize_sources",
    "مكتبة_كونسينسوس_ينجين_ورديريد_جف_3": "gapms_v1.consensus_engine.ordered_gff3",
    "مكتبة_كونسينسوس_ينجين_يكسكلوسيون": "gapms_v1.consensus_engine.exclusion",
    "مكتبة_كونفيدينك_فيتوريس_جلب_لو_كونفيدينت_بروتينس": "gapms_v1.confidence_features.get_low_confident_proteins",
    "مكتبة_كونفيدينك_فيتوريس_جلب_هيغ_كونفيدينت_بروتينس": "gapms_v1.confidence_features.get_high_confident_proteins",
    "مكتبة_كونفيدينك_فيتوريس_ينجينير_فيتوريس": "gapms_v1.confidence_features.engineer_features",
    "مكتبة_مابينج_بلوكس_وفيرلاب": "gapms_v1.mapping.blocks_overlap",
    "مكتبة_مابينج_دراوابل": "gapms_v1.mapping.drawable",
    "مكتبة_مابينج_سام_وريجين": "gapms_v1.mapping.same_origin",
    "مكتبة_مابينج_شاريد_نوكليوتيديس": "gapms_v1.mapping.shared_nucleotides",
    "مكتبة_مابينج_كلوستير_فهرس": "gapms_v1.mapping.ClusterIndex",
    "مكتبة_مابينج_كلوستير_فهرس_أضف": "gapms_v1.mapping.ClusterIndex.add",
    "مكتبة_مابينج_كلوستير_فهرس_ميمبيرس": "gapms_v1.mapping.ClusterIndex.members",
    "مكتبة_مابينج_كلوستير_فهرس_يكسبلينس": "gapms_v1.mapping.ClusterIndex.explains",
    "مكتبة_مابينج_لوكوس_فهرس": "gapms_v1.mapping.LocusIndex",
    "مكتبة_مابينج_لوكوس_فهرس_أضف": "gapms_v1.mapping.LocusIndex.add",
    "مكتبة_مابينج_لوكوس_فهرس_يكسبلينس": "gapms_v1.mapping.LocusIndex.explains",
    "مكتبة_مابينج_لوكوس_كاونتس": "gapms_v1.mapping.locus_counts",
    "مكتبة_مابينج_لوكوس_كلوستيرس": "gapms_v1.mapping.locus_clusters",
    "مكتبة_مابينج_لوكوس_مفتاح": "gapms_v1.mapping.locus_key",
    "مكتبة_مابينج_يفيدينك_ستور": "gapms_v1.mapping.EvidenceStore",
    "مكتبة_مابينج_يفيدينك_ستور_أضف": "gapms_v1.mapping.EvidenceStore.add",
    "مكتبة_مابينج_يفيدينك_ستور_اسوسيات": "gapms_v1.mapping.EvidenceStore.associate",
    "مكتبة_مابينج_يفيدينك_ستور_بلاسيمينت_كاونتس": "gapms_v1.mapping.EvidenceStore.placement_counts",
    "مكتبة_مابينج_يفيدينك_ستور_بلاسيمينتس": "gapms_v1.mapping.EvidenceStore.placements",
    "مكتبة_مابينج_يفيدينك_ستور_كاونتس": "gapms_v1.mapping.EvidenceStore.counts",
    "مكتبة_مابينج_يفيدينك_ستور_موديل_هيتس": "gapms_v1.mapping.EvidenceStore.model_hits",
    "مكتبة_مابينج_يفيدينك_ستور_يكسبورت": "gapms_v1.mapping.EvidenceStore.export",
    "مكتبة_مابينج_يفيدينك_ستور_يمبورت_جينوميك": "gapms_v1.mapping.EvidenceStore.import_genomic",
    "مكتبة_موديلس_ألحق_إيقاف": "gapms_v1.models.append_stop",
    "مكتبة_موديلس_اكتب_بروتينس": "gapms_v1.models.write_proteins",
    "مكتبة_موديلس_اكتب_موديلس": "gapms_v1.models.write_models",
    "مكتبة_موديلس_تريميد_مسار": "gapms_v1.models.trimmed_path",
    "مكتبة_موديلس_تشوس_فرام": "gapms_v1.models.choose_frame",
    "مكتبة_موديلس_تضمين_إيقاف_كودون": "gapms_v1.models.include_stop_codon",
    "مكتبة_موديلس_حمّل_موديلس": "gapms_v1.models.load_models",
    "مكتبة_موديلس_سيجمينت_فاسيس": "gapms_v1.models.segment_phases",
    "مكتبة_موديلس_علم_نونكانونيكال_ينترونس": "gapms_v1.models.flag_noncanonical_introns",
    "مكتبة_موديلس_فينيش_كودينج": "gapms_v1.models.finish_coding",
    "مكتبة_موديلس_كودون_بعد": "gapms_v1.models.codon_after",
    "مكتبة_موديلس_موديل": "gapms_v1.models.Model",
    "مكتبة_موديلس_موديل_بروجيكت": "gapms_v1.models.Model.project",
    "مكتبة_موديلس_موديل_سيجناتور": "gapms_v1.models.Model.signature",
    "مكتبة_موديلس_ميرج_ينتيرفالس": "gapms_v1.models.merge_intervals",
    "مكتبة_موديلس_يحتوي_إيقاف": "gapms_v1.models.contains_stop",
    "مكتبة_موديلس_ينترون_موتيفس": "gapms_v1.models.intron_motifs",
    "مكتبة_ورف_بروجيكتيون_كونفيرت_ترانسديكودير_إلى_جينوم_جتف": "gapms_v1.orf_projection.convert_transdecoder_to_genome_gtf",
    "مكتبة_وركفلو_تول_فيرسيونس": "gapms_v1.workflow.tool_versions",
    "مكتبة_وركفلو_شغّل": "gapms_v1.workflow.run",
    "مكتبة_وركفلو_فينجيربرينت": "gapms_v1.workflow.fingerprint",
    "مكتبة_يفينتس_جودج": "gapms_v1.events.judge",
    "مكتبة_يفينتس_فيتور_كونسيستينت": "gapms_v1.events.feature_consistent",
    "مكتبة_يفينتس_فيتور_يد": "gapms_v1.events.feature_id",
    "مكتبة_يفينتس_كواليتي_لوكوب": "gapms_v1.events.quality_lookup",
    "مكتبة_يفينتس_ميرج_يفينتس": "gapms_v1.events.merge_events",
}

GAPMS_V1_CONSTS = {
    "مكتبة_اسيسمينت_EVENT_فيلدس": "gapms_v1.assessment.EVENT_FIELDS",
    "مكتبة_اسيسمينت_MODEL_فيلدس": "gapms_v1.assessment.MODEL_FIELDS",
    "مكتبة_انوتاتيون_يو_GTF_KEYS": "gapms_v1.annotation_io.GTF_KEYS",
    "مكتبة_انوتاتيون_يو_سليباج": "gapms_v1.annotation_io.SLIPPAGE",
    "مكتبة_اوتبوتس_ليجاسي_SCORE_فيلدس": "gapms_v1.outputs.LEGACY_SCORE_FIELDS",
    "مكتبة_رناسيق_اعكس_سوفيكس": "gapms_v1.rnaseq.REVERSE_SUFFIX",
    "مكتبة_كونسينسوس_ينجين_يكسكلودينج_يسويس": "gapms_v1.consensus_engine.EXCLUDING_ISSUES",
    "مكتبة_كونفيدينك_فيتوريس_BASE_فيتور_COLS": "gapms_v1.confidence_features.BASE_FEATURE_COLS",
    "مكتبة_كونفيدينك_فيتوريس_ينجينيريد_فيتور_COLS": "gapms_v1.confidence_features.ENGINEERED_FEATURE_COLS",
    "مكتبة_موديلس_سليباج": "gapms_v1.models.SLIPPAGE",
    "مكتبة_ورف_بروجيكتيون_اعكس_سوفيكس": "gapms_v1.orf_projection.REVERSE_SUFFIX",
    "مكتبة_يفينتس_RANK": "gapms_v1.events.RANK",
    "مكتبة_يفينتس_سوبورتيد": "gapms_v1.events.SUPPORTED",
}

IMPORT_MODULES = ['gapms_v1', 'gapms_v1.annotation_io', 'gapms_v1.assessment', 'gapms_v1.classification', 'gapms_v1.cli', 'gapms_v1.common', 'gapms_v1.confidence_features', 'gapms_v1.consensus_engine', 'gapms_v1.events', 'gapms_v1.mapping', 'gapms_v1.models', 'gapms_v1.orf_projection', 'gapms_v1.outputs', 'gapms_v1.peptides', 'gapms_v1.protein_mapper', 'gapms_v1.refinement', 'gapms_v1.report_figure', 'gapms_v1.rnaseq', 'gapms_v1.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:gapms_v1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GAPMS_V1_HELP = [
    "# gapms_v1 - مكتبة gapms_v1 للغة APL",
]

_GAPMS_V1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gapms_v1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GAPMS_V1_CONSTS:
        return GAPMS_V1_CONSTS[word]
    if word in GAPMS_V1_FUNCS:
        return GAPMS_V1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GAPMS_V1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GAPMS_V1_TOKEN.sub(_gapms_v1_replace, text)
