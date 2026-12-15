"""Render actual LLM text mappings as escaped text in the immutable source structure."""
import datetime,hashlib,html,json,os,pathlib,re,tempfile,xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parent.parent
assert ROOT==pathlib.Path(r'C:\Users\needl\Desktop\게임공장\world-law-i18n-01')
BASE='https://nanalab.kr/world-law-i18n-01/'
LANGS={'ko':'한국어','en':'English','zh':'中文','es':'Español','de':'Deutsch','fr':'Français','ru':'Русский','pt':'Português'}
LANGUAGE_NAMES={**LANGS,'ja':'日本語'}
PRIORITY=['ko','en','ja','zh','es','de','fr','ru','pt']
NOTICES={
 'ko':'LLM을 활용한 기계번역입니다. 공식 번역이 아닙니다.',
 'en':'Machine translation using an LLM. This is not an official translation.',
 'zh':'本译文为使用大语言模型生成的机器翻译，并非官方译文。',
 'es':'Traducción automática realizada con un modelo de lenguaje (LLM). No es una traducción oficial.',
 'de':'Maschinelle Übersetzung mit einem Sprachmodell (LLM). Keine amtliche Übersetzung.',
 'fr':'Traduction automatique réalisée à l’aide d’un grand modèle de langage (LLM). Il ne s’agit pas d’une traduction officielle.',
 'ru':'Машинный перевод с использованием большой языковой модели (LLM). Не является официальным переводом.',
 'pt':'Tradução automática realizada com um modelo de linguagem (LLM). Não é uma tradução oficial.'}
TITLES={'ko':'법령 번역','en':'Law translations','zh':'法令译文','es':'Traducciones de legislación','de':'Gesetzesübersetzungen','fr':'Traductions de textes législatifs','ru':'Переводы законодательства','pt':'Traduções de legislação'}
SCOPE={
 'ko':'게시된 원문 스냅샷 전체의 텍스트를 번역했습니다. 원문에서 표·그림·수식을 생략한 경우 그 고지를 확인하십시오. 법적 효력·완전성·최신성을 인증하지 않으며 전문가의 검토를 거치지 않았습니다.',
 'en':'All text in the published source snapshot is translated. Check any notices of tables, figures or formulas omitted from that source. Legal force, completeness and currentness are not certified. No expert review.',
 'zh':'已翻译已发布原文快照中的全部文本。请查看原文中有关表格、图示或公式省略的说明。不认证法律效力、完整性或时效性，未经专家审核。',
 'es':'Se traduce todo el texto de la instantánea original publicada. Consulte los avisos de tablas, figuras o fórmulas omitidas en el original. No se certifican su vigencia, integridad ni actualidad. Sin revisión de expertos.',
 'de':'Der gesamte Text des veröffentlichten Ausgangstext-Snapshots ist übersetzt. Beachten Sie Hinweise auf dort ausgelassene Tabellen, Abbildungen oder Formeln. Rechtsgeltung, Vollständigkeit und Aktualität werden nicht bestätigt. Keine fachliche Prüfung.',
 'fr':'Tout le texte de l’instantané original publié est traduit. Consultez les avis signalant les tableaux, figures ou formules omis de cet original. La validité juridique, l’exhaustivité et l’actualité ne sont pas certifiées. Aucune révision par un spécialiste.',
 'ru':'Переведён весь текст опубликованного снимка оригинала. Учитывайте уведомления об исключённых из оригинала таблицах, рисунках или формулах. Юридическая сила, полнота и актуальность не удостоверяются. Проверка специалистом не проводилась.',
 'pt':'Todo o texto da versão original publicada foi traduzido. Consulte os avisos de tabelas, figuras ou fórmulas omitidas nessa versão. Não se certificam a validade jurídica, a integralidade ou a atualidade. Sem revisão por especialistas.'}
NOTICES['ja']='LLMを用いた機械翻訳です。公式翻訳ではありません。'
TITLES['ja']='法令翻訳'
SCOPE['ja']='公開された原文スナップショットに含まれるすべての文章を翻訳しました。原文の表・図・数式の省略告知を確認してください。法的効力、完全性、最新性を保証するものではなく、専門家の確認も受けていません。'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
esc=lambda x:html.escape(str(x),quote=True)
def load(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def put(p,s):
 path=ROOT/p;assert path.resolve().is_relative_to(ROOT);assert '\0' not in s;path.parent.mkdir(parents=True,exist_ok=True)
 # Preserve the existing write_text newline bytes exactly; readback never normalizes EOLs.
 data=s.replace('\n',os.linesep).encode('utf-8')
 if path.exists() and path.read_bytes()==data:return
 fd,name=tempfile.mkstemp(prefix='.i18n-write-',suffix='.tmp',dir=path.parent);temporary=pathlib.Path(name)
 assert temporary.resolve().is_relative_to(ROOT)
 try:
  with os.fdopen(fd,'wb') as stream:stream.write(data);stream.flush();os.fsync(stream.fileno())
  assert temporary.read_bytes()==data;os.replace(temporary,path);assert path.read_bytes()==data
 finally:
  if temporary.exists():temporary.unlink()
def save(p,obj):put(p,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
head=(ROOT/'templates/publisher-head.html.txt').read_text(encoding='utf-8')
noscript=(ROOT/'templates/publisher-noscript.html.txt').read_text(encoding='utf-8')
footer=(ROOT/'templates/publisher-footer.html.txt').read_text(encoding='utf-8')
def page(lang,title,path,body,alternates=None,nav_languages=None,extra_head=''):
 alts=''.join(f'<link rel="alternate" hreflang="{esc(l)}" href="{esc(u)}">' for l,u in (alternates or {}).items())
 nav=' · '.join(f'<a lang="{l}" href="{BASE}{l}/">{n}</a>' for l,n in (nav_languages or LANGS).items())
 return f'<!doctype html><html lang="{lang}"><head>{head}<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><link rel="canonical" href="{BASE}{path}">{alts}<link rel="stylesheet" href="{BASE}style.css"><link rel="stylesheet" href="{BASE}jp-structured.css">{extra_head}<style>.translation-notice{{color:#666;font-size:.78rem;line-height:1.5;margin-top:2rem}}.source-metadata{{overflow-wrap:anywhere}}.jp-source-annotation{{display:none}}</style></head><body>{noscript}<header><a href="{BASE}{lang}/">{TITLES[lang]}</a><nav>{nav}</nav></header><main>{body}</main><footer><p class="translation-notice">{NOTICES[lang]}</p><a href="{BASE}license.html">Source and reuse</a></footer>{footer}</body></html>\n'
generated=[];catalog=[];runat=now()
source_queue=load('translation-queue.json');source_entries={entry['sourceId']:entry for entry in source_queue['documents']}
review_holds=load('source-review-holds.json');held_ids=set(review_holds['holdSourceIds'])
assert set(source_queue['semanticExclusionReviewHoldDocuments'])==held_ids
for mp in sorted((ROOT/'translations').glob('*.json')):
 m=json.loads(mp.read_text(encoding='utf-8'))
 if 'generatedAt' not in m:
  m['generatedAt']=datetime.datetime.fromtimestamp(mp.stat().st_mtime,datetime.timezone.utc).isoformat()
  save('translations/'+mp.name,m)
 id=m['sourceId'];s=load('sources/'+id+'.json');d=s['document']
 assert id not in held_ids and not source_entries[id].get('semanticExclusionReviewHold'),'Source held pending semantic exclusion review'
 assert id in source_entries and source_entries[id]['sourcePublishedCommit']==s['sourcePublishedCommit']
 assert not source_entries[id].get('sourceOnlyHeadingOrDeletionMarkers') and not d.get('sourceOnlyHeadingOrDeletionMarkers'),'Do not count heading-only source pages as legal-body translations'
 source_lang=d['documentLanguage'].replace('_','-').split('-')[0].lower()
 targets=[l for l in PRIORITY if l!=source_lang][:8]
 assert m['sourcePublishedCommit']==s['sourcePublishedCommit'] and set(m['translations'])==set(targets)
 names={l:LANGUAGE_NAMES[l] for l in targets}
 leaves=s['leaves'];assert len(leaves)==m['semanticReview']['sourceLeafCount']
 german=d.get('sourceAdapter') in {'de-xml-text-structure-v1','de-xml-text-structure-v2','de-xml-text-structure-v3-official-announcement'}
 us=d.get('sourceAdapter') in {'uslm-section-text-v1','uslm-section-text-v2-omitted-xhtml','uslm-section-text-v12-title13'}
 structured=german or us
 preserved_us_references={};preserved_us_reference_review=None
 if us:
  assert m['sourceAdapter']==d['sourceAdapter']
  from us_reference_review import preserved_citations
  preserved_us_references,preserved_us_reference_review=preserved_citations(s,m)
 semantic_v2=d.get('sourceAdapter')=='de-xml-text-structure-v2'
 announcement_v3=d.get('sourceAdapter')=='de-xml-text-structure-v3-official-announcement'
 processing_correction=(semantic_v2 or announcement_v3) and bool(d.get('renderingRevision'))
 if announcement_v3:assert processing_correction and s['adapterVerification']['officialAnnouncementRecoveryReview']['reviewedOfficialAnnouncementNodes']==1
 if german:assert m['sourceAdapter']==d['sourceAdapter']==d['structuredRendering']['renderer']
 from german_twenty_four_training_treaties_financial_scope_review import preserved_historical_ellipsis_markers
 preserved_german_historical_ellipsis_markers=preserved_historical_ellipsis_markers(s,m)
 markers=m.get('sourceStructuralMarkers',{})
 if markers:
  source_by_id={str(leaf['id']):leaf['text'] for leaf in leaves}
  assert all(key in source_by_id and source_by_id[key]==value for key,value in markers.items())
  if german:
   by_leaf_id={str(leaf['id']):leaf for leaf in leaves}
   assert all(by_leaf_id[key]['sourceParentTag']=='DT' and (re.fullmatch(r'[a-z]\)',value) or value in {'-','–'}) or by_leaf_id[key]['sourceParentTag']=='enbez' and value=='(XXXX)' or by_leaf_id[key]['sourceParentTag']=='P' and value=='-' or preserved_german_historical_ellipsis_markers.get(key)==value for key,value in markers.items())
  else:
   assert d.get('sourceAdapter')=='flat-source-page-v1'
   assert all(re.fullmatch(r'(?:[a-z]|\([a-z]\)|\d+[A-Z])',value) for value in markers.values())
 article=s['originalArticleHtml']
 links={lang:BASE+f'{lang}/{id}.html' for lang in targets}
 for lang,values in m['translations'].items():
  from german_source_bound_territorial_names import preserved_proper_names
  preserved_german_names=preserved_proper_names(s,m,lang,values)
  from german_exact_roman_numbering_review import preserved_roman_labels
  preserved_german_roman_labels=preserved_roman_labels(s,m,lang,values)
  from german_additional_exact_roman_numbering_review import preserved_additional_roman_labels
  preserved_german_additional_roman_labels=preserved_additional_roman_labels(s,m,lang,values)
  from german_financial_portfolio_exact_roman_review import preserved_financial_portfolio_roman_labels
  preserved_german_financial_portfolio_roman_labels=preserved_financial_portfolio_roman_labels(s,m,lang,values)
  from german_competence_treaties_exact_roman_review import preserved_competence_treaties_roman_labels
  preserved_german_competence_treaties_roman_labels=preserved_competence_treaties_roman_labels(s,m,lang,values)
  from german_twenty_four_competence_reciprocity_status_scope_review import preserved_assigned_abbreviations
  preserved_german_assigned_abbreviations=preserved_assigned_abbreviations(s,m,lang,values)
  assert len(values)==len(leaves) and all(isinstance(v,str) and (v.strip() or structured and v==leaf['text'] and not leaf['text'].strip()) for v,leaf in zip(values,leaves))
  assert all(v!=leaf['text'] or re.fullmatch(r'(?=[\s\S]*[\d０-９])[\d\s０-９().]+',v) or markers.get(str(leaf['id']))==v or preserved_us_references.get(str(leaf['id']))==v or preserved_german_names.get(str(leaf['id']))==v or preserved_german_roman_labels.get(str(leaf['id']))==v or preserved_german_additional_roman_labels.get(str(leaf['id']))==v or preserved_german_financial_portfolio_roman_labels.get(str(leaf['id']))==v or preserved_german_competence_treaties_roman_labels.get(str(leaf['id']))==v or preserved_german_assigned_abbreviations.get(str(leaf['id']))==v or structured and leaf['role'] in {'source-identifier','structural-whitespace'} for v,leaf in zip(values,leaves)), (id,lang,'untranslated leaf')
  assert all(values[next(i for i,x in enumerate(leaves) if str(x['id'])==key)]==value for key,value in preserved_us_references.items())
  if structured:
   assert all(v==leaf['text'] for v,leaf in zip(values,leaves) if leaf['role'] in {'source-identifier','structural-whitespace'})
  byid={str(leaf['id']):v for leaf,v in zip(leaves,values)}
  marker='data-ul' if us else 'data-dl' if german else 'data-jl'
  escape_leaf=(lambda value:esc(value).replace('\r','&#13;').replace('\n','&#10;').replace('\t','&#9;')) if structured else esc
  rendered=re.sub(r'<span '+marker+r'="(\d+)">(.*?)</span>',lambda match:f'<span {marker}="{match[1]}">{escape_leaf(byid[match[1]])}</span>',article,flags=re.S)
  rendered=re.sub(r'^(<article\b[^>]*\blang=")'+re.escape(source_lang)+r'("[^>]*>)',r'\g<1>'+lang+r'\2',rendered)
  if d['omissions']:
   omission=m['omissionTranslations'][lang]
   if us:
    seen=set();expected_nodes={item['sourceNode'] for item in d['omissions']}
    def localize_us_notice(match):
     node=int(match[2]);assert node in expected_nodes and node not in seen;seen.add(node)
     original=next(x for x in d['omissions'] if x['sourceNode']==node);assert original['reason'] in omission['types']
     inner='<strong>'+esc(omission['titlePrefix']+' — '+omission['types'][original['reason']])+'</strong><p>'+esc(omission['body'])+'</p><a href="'+esc(original['officialURL'])+'">'+esc(omission['officialSourceLabel'])+'</a>'
     return match[1]+inner+match[4]
    rendered=re.sub(r'(<aside class="us-omission" data-uo="(\d+)">)(.*?)(</aside>)',localize_us_notice,rendered,flags=re.S);assert seen==expected_nodes
   elif semantic_v2 or announcement_v3:
    seen=set();expected_nodes={item['sourceNode'] for item in d['omissions']}
    def localize_v2_notice(match):
     node=int(match[2]);assert node in expected_nodes and node not in seen;seen.add(node)
     inner=match[3];label=re.search(r'<strong>Portal omission — ([^<]+)</strong>',inner);assert label
     kind=html.unescape(label[1]);assert kind in omission['types']
     inner,count=re.subn(r'<strong>Portal omission — [^<]+</strong>',lambda _: '<strong>'+esc(omission['titlePrefix']+' — '+omission['types'][kind])+'</strong>',inner,count=1);assert count==1
     inner,count=re.subn(r'<span>.*?</span>',lambda _: '<span>'+esc(omission['body'])+' </span>',inner,count=1,flags=re.S);assert count==1
     assert inner.count('>Official source</a>')==1
     return match[1]+inner.replace('>Official source</a>','>'+esc(omission['officialSourceLabel'])+'</a>')+match[4]
    rendered=re.sub(r'(<aside class="de-omission" data-omitted-node="(\d+)">)(.*?)(</aside>)',localize_v2_notice,rendered,flags=re.S)
    assert seen==expected_nodes
   else:
    rendered=re.sub(r'<strong>Portal omission — ([^<]+)</strong>',lambda match:'<strong>'+esc(omission['titlePrefix']+' — '+omission['types'][match[1]])+'</strong>',rendered)
    rendered=rendered.replace('Table, formula or figure content omitted. This notice is not statutory text. ',esc(omission['body'])+' ')
    rendered=rendered.replace('Table, figure, formula, external file or source editorial annotation omitted. This notice is not statutory text. ',esc(omission['body'])+' ')
    rendered=rendered.replace('>Official source</a>','>'+esc(omission['officialSourceLabel'])+'</a>')
  # Source metadata remains immutable; translation text is always escaped.
  body_hash=sha(('\n'.join(values)).encode())
  provenance={
   'sourceId':id,'sourceRepository':s['sourceRepository'],'sourcePublishedCommit':s['sourcePublishedCommit'],
   'originalCanonicalUrl':d['canonicalUrl'],'sourceHtmlSha256':s['sourceHtmlSha256'],
   'sourceSha256':d['sourceSha256'],'sourceTextSha256':d['textSha256'],
   'sourceLanguage':d['documentLanguage'],'targetLanguage':lang,'revisionIdentifier':d['revisionIdentifier'],
   'sourceOfficialLawType':d.get('officialLawType'),
   'sourceDocumentNature':(s.get('translationSourceReuseReview') or d.get('sourceReuseReview') or {}).get('documentNature'),
   'sourceVersionLabel':d['versionLabel'],'sourceAdapter':d.get('sourceAdapter','jp-text-structure-v3'),
   'effectiveDateMeaning':d.get('effectiveDateMeaning'),
   'effectiveDate':d['effectiveDate'],'promulgationDate':d['promulgationDate'],
   'originalExecutionDate':d.get('originalExecutionDate'),'sourceXmlBuildDate':d.get('sourceBuildDate'),
   'sourceRetrievalAt':d['retrievedAt'],'configuredModel':'gpt-6.1-sol','configuredReasoningEffort':'high',
   'sourceReuseReview':s.get('translationSourceReuseReview',d.get('sourceReuseReview')),
   'modelEvidence':'parent collaboration.spawn_agent explicit override accepted','resolvedProviderModelId':None,
   'translationMethod':'Actual generating LLM source-leaf text mapping; no external paid LLM API.',
   'translatedBodySha256':body_hash,'sourceLeafCount':len(leaves),'translatedLeafCount':len(values),
   'status':'complete-translation-of-published-source-snapshot','reviewStatus':'machine-unreviewed',
   'humanReviewed':False,'generatedAt':m['generatedAt'],'verifiedAt':runat,
   'verificationScope':'Generating LLM semantic review plus deterministic leaf, references, structure, metadata, links and publisher validation. No independent legal or human review.',
   'semanticReview':m['semanticReview'],'sourceOmissionCount':len(d['omissions']),
   'sourceQuantityChecks':m.get('sourceQuantityChecks',[]),'terminologyEvidence':m.get('terminologyEvidence',[]),
   'sourceStructuralMarkers':markers,
   'sourceIdentifierAndWhitespaceLeaves':{str(leaf['id']):leaf['role'] for leaf in leaves if structured and leaf['role'] in {'source-identifier','structural-whitespace'}},
   'translatableSourceLeafCount':sum(leaf.get('role','translatable-text')=='translatable-text' and str(leaf['id']) not in preserved_us_references for leaf in leaves),
   'sourceSnapshotPartial':bool(d['omissions']),'translationCompleteForPublishedSourceSnapshot':True,
   'omissionNoticeTranslations':m.get('omissionTranslations',{}).get(lang),
   'canonicalUrl':links[lang], 'html':f'{lang}/{id}.html'}
  if preserved_german_names:provenance['sourceBoundTerritorialProperNames']=preserved_german_names
  if source_entries[id].get('semanticExclusionV1Clearance'):
   assert s['semanticExclusionV1Clearance']==source_entries[id]['semanticExclusionV1Clearance']
   provenance['sourceSemanticExclusionV1Clearance']=s['semanticExclusionV1Clearance']
   provenance['sourceSemanticExclusionReviewSnapshot']=s['semanticExclusionReviewSnapshot']
  if m.get('sourceLiteralReferenceChecks'):
   provenance['sourceLiteralReferenceChecks']=m['sourceLiteralReferenceChecks']
  if m.get('sourceUnitBasisChecks'):
   provenance['sourceUnitBasisChecks']=m['sourceUnitBasisChecks']
  if m.get('sourceDottedReferenceChecks'):
   provenance['sourceDottedReferenceChecks']=m['sourceDottedReferenceChecks']
  if m.get('sourceRomanReferenceChecks'):
   provenance['sourceRomanReferenceChecks']=m['sourceRomanReferenceChecks']
  if s.get('adapterVerification',{}).get('additionalDocumentKindAuthorityReview'):
   provenance['sourceAdditionalKindAuthorityReview']=s['adapterVerification']['additionalDocumentKindAuthorityReview']
  if us:
   if preserved_us_references:
    provenance['sourcePreservedReferenceLeaves']=preserved_us_references;provenance['sourcePreservedReferenceVerification']=preserved_us_reference_review
   if m.get('sourceDateTranslationChecks'):provenance['sourceDateTranslationChecks']=m['sourceDateTranslationChecks']
   for reference_key in ['sourceUSCompoundReferenceChecks','sourceUSRomanReferenceChecks']:
    if m.get(reference_key):provenance[reference_key]=m[reference_key]
   provenance['sourceSectionProjectionVerification']=s['adapterVerification']
   provenance['sourceCodeTitle']=d['codeTitle'];provenance['sourceSectionNumber']=d['sectionNumber']
   provenance['sourceOfficialIdentifier']=d['sourceIdentifier'];provenance['sourceSectionXMLSha256']=d['sourceSectionXMLSha256']
   provenance['sourceReleasePointDate']=d['releasePointDate'];provenance['sourceXMLCreatedMetadata']=d['sourceXMLCreatedMetadata']
   provenance['sourceCredit']=d['sourceCredit'];provenance['sourceOwnSectionEnactmentScope']=d['ownSectionEnactmentScope']
  if announcement_v3:
   assert set(m['processingCorrectionTranslations'])==set(targets)
   provenance['sourceOfficialAnnouncementReview']=d['officialAnnouncementReview']
   provenance['sourceOfficialAnnouncementReviewVerification']=s['adapterVerification']['officialAnnouncementRecoveryReview']
   provenance['sourceRenderingRevision']=d['renderingRevision']
   provenance['sourceOriginalOfficialRevisionIdentifier']=d['originalSourceRevisionIdentifier']
   provenance['sourceProcessingCorrectionTranslation']=m['processingCorrectionTranslations'][lang]
  if semantic_v2:
   provenance['sourceSemanticLayoutReview']=d['semanticLayoutReview']
   provenance['sourceSemanticLayoutReviewVerification']=s['adapterVerification']['semanticLayoutReview']
   if processing_correction:
    assert set(m['processingCorrectionTranslations'])==set(targets)
    provenance['sourceRenderingRevision']=d['renderingRevision']
    provenance['sourceOriginalOfficialRevisionIdentifier']=d['originalSourceRevisionIdentifier']
    provenance['sourceProcessingCorrectionTranslation']=m['processingCorrectionTranslations'][lang]
   else:
    assert not m.get('processingCorrectionTranslations')
    provenance['sourceSemanticRenderingMode']='initial-published-snapshot'
    provenance['sourceSemanticLayoutReviewPublication']=s['sourceSemanticLayoutReviewPublication']
  from german_1987_distinct_publications_review import render as render_1987_publication_relationship
  source_relationship,relationship_provenance=render_1987_publication_relationship(s,m,lang,values)
  if relationship_provenance is not None:provenance['sourcePublicationRelationship']=relationship_provenance
  from german_coin_distinct_publications_review import render as render_coin_publication_relationship
  coin_relationship,coin_provenance=render_coin_publication_relationship(s,m,lang,values)
  if coin_provenance is not None:
   assert relationship_provenance is None;source_relationship+=coin_relationship;provenance['sourceHistoricalCoinNoticeRelationship']=coin_provenance
  other=' · '.join(f'<a lang="{l}" href="{u}">{names[l]}</a>' for l,u in links.items())
  fields={'Law ID':d['lawIdentifier'],'Revision ID':d['revisionIdentifier'],
   'Revision amendment effective date':d['effectiveDate'],'Original promulgation date':d['promulgationDate'],
   'Amendment promulgation date':d['amendmentPromulgationDate'],'Source retrieved at':d['retrievedAt'],
   'Published source commit':s['sourcePublishedCommit']}
  if d.get('sourceAdapter')=='flat-source-page-v1':
   fields={'Law ID':d['lawIdentifier'],'Original enacted version':d['revisionIdentifier'],
   'Original enactment / assent date':d['promulgationDate'],
   'Commencement date':d['effectiveDateMeaning'],'Source retrieved at':d['retrievedAt'],
   'Published source commit':s['sourcePublishedCommit']}
  if german:
   fields={'Law ID':d['lawIdentifier'],'Source revision':d['revisionIdentifier'],'Execution date (not commencement)':d['originalExecutionDate'],'Commencement':d['effectiveDateMeaning'],'Source XML build date (not commencement)':d['sourceBuildDate'],'Source retrieved at':d['retrievedAt'],'Source edition':d['versionLabel'],'Published source commit':s['sourcePublishedCommit']}
   if processing_correction:fields.update({'Official source revision unchanged':d['originalSourceRevisionIdentifier'],'Processing corrected at (not a legal amendment)':d['renderingRevision']['processingCorrectedAt']})
   if announcement_v3:fields['Source-provided version notice (includes prior rendering description)']=fields.pop('Source edition')
  if us:
   fields={'Code title':d['codeTitle'],'Code section':d['sectionNumber'],'Official source identifier':d['sourceIdentifier'],'Official source release':d['revisionIdentifier'],'Release-point date (not commencement)':d['releasePointDate'],'Source XML created (not commencement)':d['sourceXMLCreatedMetadata'],'Commencement':d['effectiveDateMeaning'],'Original XML retrieved at':d['retrievedAt'],'Official source credit':d['sourceCredit'],'Published source commit':s['sourcePublishedCommit']}
  metadata='<dl class="source-metadata">'+''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k,v in fields.items())+'</dl>'
  credit='<section class="provenance"><h2>Source and reuse</h2><p>Source: e-Gov Law Search, Digital Agency, Japan. Original official legislative wording; translated and formatted by NaNa Law Library. This is processed material, not an unmodified government original. No government endorsement is implied.</p><p><a href="https://laws.e-gov.go.jp/law/345AC0000000048">Japanese Copyright Act Article 13(1)</a> · <a href="https://laws.e-gov.go.jp/terms">e-Gov terms</a> · <a href="https://www.digital.go.jp/resources/open_data/public_data_license_v1.0">PDL1.0</a></p><p>No third-party commentary, government logos or source media are reproduced. Source attributes are retained as metadata, separate from translated statutory wording.</p><ul>'+''.join('<li>'+esc(x)+'</li>' for x in d['reuseConditions'])+'</ul></section>'
  title_index=d.get('titleLeafIndex',1)
  if d.get('sourceAdapter')=='flat-source-page-v1':
   credit='<section class="provenance"><h2>Source and reuse</h2><p>'+esc(d['attributionText'])+'</p><p><a href="'+esc(d['rightsUrl'])+'">Open Government Licence v3.0</a> · <a href="'+esc(d['sourcePage'])+'">Official enacted source</a></p><p>Original source processing: official enacted CLML XML converted to English text. Further change: LLM translation of that published English snapshot into '+esc(LANGUAGE_NAMES[lang])+'. Only original statutory text is translated. No explanatory notes, editorial amendments, logos, crests, Royal Arms or third-party media are reproduced. No official status or endorsement is implied.</p><ul>'+''.join('<li>'+esc(x)+'</li>' for x in d['reuseConditions'])+'</ul></section>'
   body=f'<h1>{esc(values[title_index])}</h1><p class="scope">{SCOPE[lang]}</p><p class="edition">{esc(m["editionNoticeTranslations"][lang])}</p>{metadata}<p><a lang="en" href="{d["canonicalUrl"]}">English · Original published source</a> · <a href="{d["sourcePage"]}">Official original enacted version</a></p><nav>{other}</nav>{rendered}{credit}<p><a href="{BASE}provenance/{lang}/{id}.json">Translation provenance (JSON)</a></p>'
  elif us:
   credit='<section class="provenance"><h2>Source and reuse</h2><p>Source: '+esc(d['sourcePublisher'])+'. Own positive-law Title1 U.S. Code section in official OLRC release '+esc(d['sourceReleaseIdentifier'])+'. Original statutory wording is reproduced as structured text and further translated with an LLM.</p><p><a href="'+esc(d['rightsUrl'])+'">17 U.S.C. §105</a> · <a href="https://uscode.house.gov/about_code.html">OLRC source guidance</a> · <a href="https://www.govinfo.gov/about/policies">Government publication copyright exclusions</a></p><p>Only own federal statutory wording and factual identifiers are included. Editorial/statutory notes, source-credit containers, private annotations, transferred copyrighted works, covered faculty works, media, private standards and external files are not cleared by this reproduction. Source citations are recorded separately. No official translation, government endorsement, authentic promulgation, current force or complete United States law coverage is certified.</p></section>'
   assert d['codeTitle'] in {1,3,4,13},'Unregistered U.S. title attribution'
   credit=credit.replace('Title1','Title'+str(d['codeTitle']))
   body=f'<h1>{esc(values[title_index])}</h1><p class="scope">{SCOPE[lang]}</p><p class="edition">{esc(m["editionNoticeTranslations"][lang])}</p>{metadata}<p><a lang="en" href="{d["canonicalUrl"]}">English · Original published source</a> · <a href="{d["sourcePage"]}">Official fixed-release Code section</a> · <a href="{d["sourceData"]}">Official source XML archive</a></p><nav>{other}</nav>{rendered}{credit}<p><a href="{BASE}provenance/{lang}/{id}.json">Translation provenance (JSON)</a></p>'
  elif german:
   credit='<section class="provenance"><h2>Source and reuse</h2><p>Source: '+esc(d['publisher'])+'. Official statutory wording and factual identifiers from the non-authentic consolidated portal snapshot. Source XML was projected into a partial text-only reproduction; the retained wording is further translated using an LLM.</p><p><a href="https://www.gesetze-im-internet.de/urhg/__5.html">UrhG §5(1)</a> · <a href="https://www.gesetze-im-internet.de/hinweise.html">Official portal guidance</a></p><p>No official status, authenticity, completeness, government endorsement or present legal force is certified. Private referenced standards, omitted editorial material, media, tables, figures, formulas and external files are not reconstructed. Source node attributes and identifiers are retained as metadata.</p><ul>'+''.join('<li>'+esc(x)+'</li>' for x in d['reuseConditions'])+'</ul></section>'
   processing=''
   official_extra=' · <a href="'+esc(d['officialAnnouncementReview']['officialHTMLURL'])+'">Reviewed official notice text</a>' if announcement_v3 else ''
   if processing_correction:
    notice=m['processingCorrectionTranslations'][lang]
    processing='<p class="processing-correction">'+esc(notice['notice'])+' <a href="'+esc(d['renderingRevision']['previousCanonicalUrl'])+'">'+esc(notice['previousLinkLabel'])+'</a></p>'
   body=f'<h1>{esc(values[title_index])}</h1><p class="scope">{SCOPE[lang]}</p><p class="edition">{esc(m["editionNoticeTranslations"][lang])}</p>{processing}{source_relationship}{metadata}<p><a lang="de" href="{d["canonicalUrl"]}">Deutsch · Original published source</a> · <a href="{d["sourcePage"]}">Official portal source</a> · <a href="{d["sourceData"]}">Official XML archive</a>{official_extra}</p><nav>{other}</nav>{rendered}{credit}<p><a href="{BASE}provenance/{lang}/{id}.json">Translation provenance (JSON)</a></p>'
  else:
   body=f'<h1>{esc(values[1])}</h1><p class="scope">{SCOPE[lang]}</p>{metadata}<p><a lang="ja" href="{d["canonicalUrl"]}">日本語 · Original published source</a> · <a href="{d["sourcePage"]}">Official e-Gov source</a> · <a href="{esc(d["sourceDataUrl"] if "sourceDataUrl" in d else "https://laws.e-gov.go.jp/api/2/law_data/"+d["revisionIdentifier"])}">Exact official revision</a></p><nav>{other}</nav>{rendered}{credit}<p><a href="{BASE}provenance/{lang}/{id}.json">Translation provenance (JSON)</a></p>'
  extra_head=f'<link rel="stylesheet" href="{BASE}de-structured.css"><style>.de-source-annotation{{display:none}}</style>' if german else ''
  if us:extra_head=f'<link rel="stylesheet" href="{BASE}us-structured.css">'
  path=f'{lang}/{id}.html';put(path,page(lang,values[title_index],path,body,{**links,source_lang:d['canonicalUrl']},names if source_lang!='ja' else None,extra_head))
  provenance['htmlSha256']=sha((ROOT/path).read_bytes());save(f'provenance/{lang}/{id}.json',provenance)
  display_date='release '+d['releasePointDate']+' (not commencement)' if us else 'execution '+d['originalExecutionDate']+' (not commencement)' if german else d['effectiveDate'] or 'enacted '+d['promulgationDate']
  generated.append(provenance);catalog.append({k:provenance[k] for k in ['sourceId','targetLanguage','sourceLanguage','sourcePublishedCommit','originalCanonicalUrl','revisionIdentifier','effectiveDate','canonicalUrl','html','translatedBodySha256','reviewStatus','sourceOmissionCount','sourceSnapshotPartial','translationCompleteForPublishedSourceSnapshot'] }|{'title':values[title_index],'displayDate':display_date})
q=load('translation-queue.json')
completed={}
for p in generated:completed.setdefault(p['sourceId'],[]).append(p['targetLanguage'])
for item in q['documents']:
 item['completedLanguages']=completed.get(item['sourceId'],[])
 if len(item['completedLanguages'])==8:
  item['status']='complete-8-languages'
  policy=next(p['sourceReuseReview']['policy'] for p in generated if p['sourceId']==item['sourceId'])
  item['sourceRightsReview']={'PDL1.0':'official-wording-Article13-and-PDL1.0-verified','OGL-3.0':'official-wording-OGL-3.0-verified','UrhG-5-1':'official-wording-UrhG-5-1-verified','US-government-legislative-text-17USC105':'own-federal-statutory-wording-17USC105-verified'}[policy]
q['completedTranslations']=len(generated);q['updatedAt']=runat;save('translation-queue.json',q)
index_languages=dict(LANGS)
if any(p['targetLanguage']=='ja' for p in generated):index_languages['ja']=LANGUAGE_NAMES['ja']
for lang in index_languages:
 rows=[x for x in catalog if x['targetLanguage']==lang]
 body=f'<h1>{TITLES[lang]}</h1><p>{SCOPE[lang]}</p><p>{len(rows)} translations · {q["totalSourceDocuments"]} source documents in the frozen queue · <a href="{BASE}translation-queue.json">Queue</a></p><ul>'+''.join(f'<li><a href="{x["canonicalUrl"]}">{esc(x["title"])}</a> · {esc(x["displayDate"])}</li>' for x in rows)+'</ul>'
 put(f'{lang}/index.html',page(lang,TITLES[lang],f'{lang}/',body,nav_languages=index_languages))
put('index.html',page('ko',TITLES['ko'],'','<h1>법령 번역</h1><p>각 법령의 원문 언어를 제외한 8개 언어로 본문을 기계번역합니다.</p><p>'+str(len(generated))+'개 번역 · <a href="'+BASE+'ko/">한국어 목록</a> · <a href="'+BASE+'translation-catalog.json">번역 카탈로그</a> · <a href="'+BASE+'translation-queue.json">번역 진행 큐</a></p>',nav_languages=index_languages))
put('license.html',page('en','Source and reuse','license.html','<h1>Source and reuse</h1><p>Official Japanese legislative wording is outside copyright protection under <a href="https://laws.e-gov.go.jp/law/345AC0000000048">Japanese Copyright Act Article 13(1)</a>. Source: <a href="https://laws.e-gov.go.jp/">e-Gov Law Search, Digital Agency, Japan</a>.</p><p>Applicable reuse terms: <a href="https://laws.e-gov.go.jp/terms">e-Gov terms</a> and <a href="https://www.digital.go.jp/resources/open_data/public_data_license_v1.0">Public Data License 1.0</a>. Source credit, original links, exact revision, processing disclosure and retained source notices appear on every translation. No government endorsement is implied.</p><p>Translations are new machine-generated processed text. They are unofficial, machine-unreviewed and do not certify legal force, completeness or currentness. Source table, formula and figure omissions must remain disclosed at their original positions. No third-party commentary, images, logos, tables, formulas or figures are copied. Source styles and publisher integrations follow the existing NaNa app templates. Site code and new translation material may be commercially used, modified and redistributed under CC0 1.0, subject to the separate source attribution obligations stated here. <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>.</p>'))
if any(p['sourceReuseReview']['policy']=='OGL-3.0' for p in generated):
 uk_licence='<section><h2>United Kingdom enacted legislation</h2><p>Contains public sector information licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a>. Sources: King’s Printer of Acts of Parliament; The National Archives / <a href="https://www.legislation.gov.uk/">legislation.gov.uk</a>. Exact Act, enacted-version URL and date, original attribution and transformation details appear on each translation.</p><p>OGL3 permits commercial reuse and adaptation with acknowledgement, subject to its conditions and exclusions. Only original enacted legislative wording is translated. Editorial annotations, explanatory notes, site design, personal data, logos, crests, Royal Arms and unauthorised third-party material are excluded. No official status or endorsement is implied. The published original was converted from CLML XML to English text; these pages further translate that frozen text using an LLM. Relative commencement conditions are retained; unresolved absolute commencement dates are not invented.</p><p>New translation contributions are offered under the stated CC0 dedication, subject to the separate OGL source acknowledgement and other conditions. The source material does not become CC0.</p></section>'
 put('license.html',(ROOT/'license.html').read_text(encoding='utf-8').replace('</main>',uk_licence+'</main>',1))
if any(p['sourceReuseReview']['policy']=='UrhG-5-1' for p in generated):
 de_licence='<section><h2>German official legislative wording</h2><p>Source: Gesetze im Internet, Bundesministerium der Justiz und für Verbraucherschutz / Bundesamt für Justiz. <a href="https://www.gesetze-im-internet.de/urhg/__5.html">UrhG §5(1)</a> excludes the listed official laws, ordinances and notices from copyright protection. Private referenced standards remain separately protected under §5(3). <a href="https://www.gesetze-im-internet.de/hinweise.html">Official guidance</a> describes the non-authentic consolidation and XML processing service.</p><p>Only retained legislative wording and factual identifiers are translated. Omitted editorial annotations, private standards, tables, figures, formulas, media, external files, site design and logos are not reconstructed or republished. Source, revision, XML build time, actual retrieval time, execution date and source-position omission notices are retained separately. Execution or XML build dates do not establish commencement. No authenticity, government endorsement, completeness or present legal-force certification is implied. Full source XML containing excluded material is kept only in private evidence, not published here.</p></section>'
 put('license.html',(ROOT/'license.html').read_text(encoding='utf-8').replace('</main>',de_licence+'</main>',1))
if any(p['sourceReuseReview']['policy']=='US-government-legislative-text-17USC105' for p in generated):
 us_licence='<section><h2>United States federal statutory sections</h2><p>Source: Office of the Law Revision Counsel, U.S. House of Representatives. Only own enacted positive-law Title1 Code sections from the identified official release are reproduced and translated. <a href="https://uscode.house.gov/us/usc/119-154/t17/s105/">17 U.S.C. §105</a> addresses government works while preserving assigned copyrights and specified covered faculty works. <a href="https://uscode.house.gov/about_code.html">OLRC guidance</a> identifies the official publisher; <a href="https://www.govinfo.gov/about/policies">GovInfo policy</a> cautions that government publications may contain copyrighted material.</p><p>This scope does not clear private/editorial annotations, transferred copyrighted material, contractor/faculty works, private standards, media, referenced external works or site design. Notes/source-credit containers are omitted at explicit positions; factual citations remain separately attributed. Source identifiers, raw source hashes, section structure and release/XML-created/retrieval dates are retained. These dates do not establish commencement. LLM translations are unofficial processed material and do not certify present force, authenticity, legal completeness or government endorsement. Original source XML containing excluded material remains private.</p></section>'
 if any(p.get('sourceCodeTitle')==13 for p in generated):us_licence=us_licence.replace('Title1 Code','Titles1,3,4 and13 Code')
 elif any(p.get('sourceCodeTitle')==4 for p in generated):us_licence=us_licence.replace('Title1 Code','Titles1,3 and4 Code')
 elif any(p.get('sourceCodeTitle')==3 for p in generated):us_licence=us_licence.replace('Title1 Code','Titles1 and3 Code')
 put('license.html',(ROOT/'license.html').read_text(encoding='utf-8').replace('</main>',us_licence+'</main>',1))
save('translation-catalog.json',{'schemaVersion':1,'generatedAt':runat,'completeCorpus':False,'totalTranslations':len(catalog),'completeSourceDocuments':len(completed),'documents':catalog})
save('batch-manifest.json',{'schemaVersion':1,'generatedAt':runat,'sourceDocuments':len(completed),'translationCount':len(generated),'configuredModel':'gpt-6.1-sol','reviewStatus':'machine-unreviewed','documents':generated})
urls=[BASE,BASE+'license.html']+[BASE+l+'/' for l in index_languages]+[p['canonicalUrl'] for p in generated]
put('sitemap.xml','<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+esc(u)+'</loc></url>' for u in urls)+'</urlset>\n')
put('robots.txt','User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
put('.nojekyll','')
print(json.dumps({'sourceDocuments':len(completed),'translations':len(generated),'htmlPages':len(urls),'pendingTranslations':q['targetTranslations']-len(generated)},ensure_ascii=False))
