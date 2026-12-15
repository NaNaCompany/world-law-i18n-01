"""Independent generated-output validation; no build and no external LLM service."""
import collections,datetime,decimal,hashlib,html,json,pathlib,re,sys,urllib.parse,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from german_semantic_layout import validate_semantic_layout,xml_source_tree
ROOT=pathlib.Path(__file__).resolve().parent.parent
assert ROOT==pathlib.Path(r'C:\Users\needl\Desktop\게임공장\world-law-i18n-01')
assert not list(ROOT.rglob('.i18n-*.tmp')),'Interrupted atomic output temporary file requires explicit recovery before validation'
BASE='https://nanalab.kr/world-law-i18n-01/'
hashof=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads((ROOT/p).read_text(encoding='utf-8'))
def japanese_integer(value):
 digits={c:i for i,c in enumerate('〇一二三四五六七八九')};digits['零']=0
 small_units={'十':10,'百':100,'千':1000};large_units={'万':10_000,'億':100_000_000,'兆':1_000_000_000_000}
 total=0;small=0;pending=None
 for c in value:
  if c in digits:pending=(pending or 0)*10+digits[c]
  elif c in small_units:small+=(1 if pending is None else pending)*small_units[c];pending=None
  elif c in large_units:
   block=small+(pending if pending is not None else 0)
   if small==0 and pending is None:block=1
   total+=block*large_units[c];small=0;pending=None
  else:raise AssertionError(('Unsupported Japanese numeric source character',c))
 return total+small+(pending if pending is not None else 0)
class Projection(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.stack=[];self.nodes=[];self.leaves={};self.current=None;self.links=[];self.canonical=[];self.html_lang=None;self.article_lang=None;self.article_count=0;self.sourceOrder=[];self.omissions=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.html_lang=a.get('lang')
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
  if tag=='article':self.article_lang=a.get('lang');self.article_count+=1
  if 'data-jp' in a or 'data-dn' in a or 'data-un' in a:self.nodes.append((tag,attrs))
  for marker in ['data-jp','data-jl','data-dn','data-dl','data-omitted-node','data-un','data-ul','data-uo']:
   if marker in a:self.sourceOrder.append((marker,a[marker]))
  if 'data-omitted-node' in a or 'data-uo' in a:self.omissions.append((tag,attrs))
  if 'data-jl' in a or 'data-dl' in a or 'data-ul' in a:
   assert self.current is None
   self.current=a.get('data-jl',a.get('data-dl',a.get('data-ul')));assert self.current not in self.leaves;self.leaves[self.current]=''
 def handle_data(self,data):
  if self.current is not None:self.leaves[self.current]+=data
 def handle_endtag(self,tag):
  if tag=='span' and self.current is not None:self.current=None
class ArticleShape(HTMLParser):
 def __init__(self):super().__init__();self.nodes=[]
 def handle_starttag(self,tag,attrs):
  if tag=='span' and 'data-jl' in dict(attrs):return
  self.nodes.append((tag,[(k,v) for k,v in attrs if not(tag=='article' and k=='lang')]))
class GermanProjection(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.stack=[];self.nodes=[];self.leaves=[];self.current=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);parent=next((node for _,node in reversed(self.stack) if node is not None),None);node=a.get('data-dn')
  if node:self.nodes.append((node,parent,json.loads(a['data-da'])))
  if 'data-dl' in a:assert self.current is None;self.current=[int(a['data-dl']),parent,'']
  if tag not in {'br','meta','link','img','hr','input'}:self.stack.append((tag,node))
 def handle_data(self,data):
  if self.current is not None:self.current[2]+=data
 def handle_endtag(self,tag):
  assert self.stack and self.stack[-1][0]==tag
  if self.current is not None and tag=='span' and self.stack[-1][1] is None:self.leaves.append(tuple(self.current));self.current=None
  self.stack.pop()
from generated_output_coherence import CONTROL,snapshot,check_sets,snapshot_summary
generation_start=snapshot(ROOT)
control_raw={name:(ROOT/name).read_bytes() for name in CONTROL}
assert all(hashof(raw)==generation_start[name] for name,raw in control_raw.items()),'Control files changed during initial snapshot'
manifest=json.loads(control_raw['batch-manifest.json']);catalog=json.loads(control_raw['translation-catalog.json']);queue=json.loads(control_raw['translation-queue.json'])
expected_html_paths,expected_canonical_urls=check_sets(manifest,catalog,queue,{p.stem for p in (ROOT/'translations').glob('*.json')},{p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.html')},BASE)
assert len(manifest['documents'])==catalog['totalTranslations']==queue['completedTranslations']
htmlfiles=list(ROOT.rglob('*.html'));links=0;quantity_checks=0;literal_reference_checks=0;unit_basis_checks=0;semantic_sources_verified={};announcement_sources_verified={};us_sources_verified={};us_amount_checks=0
us_procedure_checks=collections.Counter()
us_preserved_reference_checks=0;us_source_date_checks=0
us_compound_reference_checks=0;us_roman_reference_checks=0
us_preserved_code_citations=0;us_preserved_citation_punctuation=0;us112b_parenthesized_checks=0;us112b_roman_checks=0;us_appropriation_month_checks=0;us_code_edition_interval_checks=0;us_code_citation_template_checks=0;us_code_evidence_distinction_checks=0;us_distribution_checks=collections.Counter();us_electoral_checks=collections.Counter();us_title3_heading_punctuation_checks=0;us_title3_section5_reference_checks=0;us_certification_checks=collections.Counter();us_flag_checks=collections.Counter();us_civilian_flag_checks=collections.Counter();us_public_custom_checks=collections.Counter();us_penalty_authority_checks=collections.Counter();us_motorfuel_checks=0;us_title4_tax_checks=0;us_title4_tax_closing_checks=0;us_tax_limit_checks=collections.Counter();us_seal_seat_checks=collections.Counter();us_flag_calendar_checks=0;us_flag_respect_checks=0;us_flag_position_checks=0;us_flag_position_labels=0;us_flag_position_romanI=0;us_flag_position_code=0;us_flag_position_punctuation=0;us_compact_congress_service_tax_checks=collections.Counter();us_judgment_appropriation_checks=collections.Counter();us_territorial_archives_checks=collections.Counter();us_archival_distribution_checks=collections.Counter();us_archival_cost_periods=0;us_certificate_transmission_checks=collections.Counter();us_debate_limits_checks=collections.Counter();us_joint_session_recess_checks=0;us_acting_succession_checks=collections.Counter();us_term_compensation_travel_checks=collections.Counter();us_vp_salary_adjustment_checks=collections.Counter();us_retirement_income_checks=collections.Counter();us_electoral_count_checks=collections.Counter();us_electoral_count_heading_separators=0;us_definitions_employee_checks=collections.Counter();us_definitions_employee_punctuation=collections.Counter();us_mobile_sourcing_checks=collections.Counter();us_mobile_sourcing_heading_separators=collections.Counter();us_mobile_contract_checks=collections.Counter();us_mobile_contract_separators=collections.Counter();us_mobile_database_checks=collections.Counter();us_mobile_database_separators=collections.Counter();us_mobile_zip_checks=collections.Counter();us_mobile_zip_separators=0;us_mobile_scope_checks=collections.Counter();us_mobile_scope_nonlexical=0;us_mobile_definitions_checks=collections.Counter();us_mobile_definitions_nonlexical=0;us_election_definitions_checks=collections.Counter();us_presidential_staff_checks=collections.Counter();us_presidential_staff_nonlexical=0;us_eight_short_checks=collections.Counter();us_eight_short_periods=collections.Counter();us_t3_employment_procedure_checks=collections.Counter();us_procedure_nonlexical=0;us_employment_scope_checks=collections.Counter();us_employment_scope_nonlexical=0;us_personnel_report113_checks=collections.Counter();us_labor_polygraph_checks=collections.Counter();us_labor_polygraph_nonlexical=0;us_remedies_agencies_checks=collections.Counter();us_remedies_agencies_nonlexical=0;us_vp_domestic_admin_checks=collections.Counter();us_vp_domestic_admin_nonlexical=0;us_warn_veterans_checks=collections.Counter();us_warn_veterans_nonlexical=0;us_civil_rights411_checks=collections.Counter();us_civil_rights411_nonlexical=0;us_family_leave412_checks=collections.Counter();us_family_leave412_preserved=0;us_access_safety_labor_checks=collections.Counter();us_access_safety_labor_nonlexical=0;us_title13_eight_short_checks=collections.Counter();us_title13_contract_sampling_cotton_checks=collections.Counter();us_title13_census_timing_evidence_agency_checks=collections.Counter();us_title13_cotton_savings_delegation_penalty_checks=collections.Counter();us_title13_lease_pay_disclosure_population_checks=collections.Counter();us_title13_transport_response_mental_state_checks=collections.Counter();us_title13_workforce_exchange_confidentiality_checks=collections.Counter();us_title13_copies_export_penalties_address_checks=collections.Counter();us_title13_financial_employment_checks=collections.Counter();us_title13_export_penalty_trade_checks=collections.Counter();us_title13_census_calendar_checks=collections.Counter();german_eight_decree_delegation_checks=collections.Counter();german_eight_public_instrument_checks=collections.Counter();german_sixteen_designation_checks=collections.Counter();german_editorial_status_notice_checks=collections.Counter();german_twenty_four_short_scope_checks=collections.Counter();german_twenty_four_rate_reciprocity_checks=collections.Counter();german_twenty_four_factor_protection_checks=collections.Counter();german_twenty_four_maintenance_liability_checks=collections.Counter();german_twenty_four_trade_authority_checks=collections.Counter();german_twenty_four_authority_coins_checks=collections.Counter();german_twenty_four_relocation_insurance_checks=collections.Counter();german_twenty_four_fiscal_boundary_checks=collections.Counter();german_twenty_four_pension_conventions_checks=collections.Counter();german_twenty_four_marks_social_checks=collections.Counter();german_twenty_four_rates_reciprocity_checks=collections.Counter();german_twenty_four_proof_authority_checks=collections.Counter();german_twenty_four_approval_transition_checks=collections.Counter();german_twenty_four_maintenance_transition_checks=collections.Counter();german_twenty_four_historical_approval_checks=collections.Counter();german_twenty_four_factors_levies_authority_checks=collections.Counter();german_twenty_four_contributions_scope_checks=collections.Counter();german_twenty_four_competence_reciprocity_status_scope_checks=collections.Counter();german_twenty_four_jurisdiction_conditions_appointments_scope_checks=collections.Counter();german_twenty_four_training_treaties_financial_scope_checks=collections.Counter();german_twenty_four_financial_temporal_scope_checks=collections.Counter();german_twenty_four_income_portfolio_compensation_scope_checks=collections.Counter();german_twenty_four_administration_transition_scope_checks=collections.Counter();german_twenty_four_marks_delegation_scope_checks=collections.Counter();german_twenty_four_conditions_continuity_scope_checks=collections.Counter();german_twenty_four_treasury_procedure_scope_checks=collections.Counter();german_twenty_four_reciprocity_scope_checks=collections.Counter();german_twenty_four_publication_designation_scope_checks=collections.Counter();german_1987_publication_relationship_checks=collections.Counter();german_coin_publication_relationship_checks=collections.Counter()
for f in htmlfiles:
 assert f.resolve().is_relative_to(ROOT) and not f.is_symlink()
 raw=f.read_bytes();assert hashof(raw)==generation_start[f.relative_to(ROOT).as_posix()],'HTML changed after initial snapshot';s=raw.decode('utf-8');p=Projection();p.feed(s)
 path=f.relative_to(ROOT).as_posix();expected=BASE+('' if path=='index.html' else path[:-10] if path.endswith('index.html') else path)
 assert p.canonical==[expected],(path,p.canonical,expected)
 for needle in ['G-2ZYSF0173P','GTM-NV2WWQXB','ca-pub-9767176956440077','9f3423bb0d034d91bbe1a12afeff2429','https://nanalab.kr/src_cdn/banner/astra.js','data-nana-publisher="gtm-noscript"','<iframe src="https://www.googletagmanager.com/ns.html?id=GTM-NV2WWQXB"']:
  assert needle in s,(path,needle)
 assert s.index('data-nana-local-guard')<s.index('astra.js')<s.index('data-nana-publisher="adsense"')
 for needle in ["location.hostname==='localhost'","location.hostname==='::1'","location.hostname==='[::1]'","/^127\\./","location.protocol==='file:'","Content-Security-Policy","frame-src &apos;none&apos;"]:assert needle in s,(path,needle)
 assert 'class="translation-notice"' in s
 assert 'GTM-' not in re.search(r'<article\b.*?</article>',s,re.S).group() if '<article ' in s else True
 for u in p.links:
  if u.startswith(BASE):
   rel=urllib.parse.urlsplit(u).path[len('/world-law-i18n-01/'):]
   dest=ROOT/(rel+'index.html' if not rel or rel.endswith('/') else rel)
   assert dest.is_file(),(path,u,dest)
   links+=1
for d in manifest['documents']:
 source=load('sources/'+d['sourceId']+'.json');m=load('translations/'+d['sourceId']+'.json');values=m['translations'][d['targetLanguage']]
 german=source['document'].get('sourceAdapter') in {'de-xml-text-structure-v1','de-xml-text-structure-v2','de-xml-text-structure-v3-official-announcement'}
 us=source['document'].get('sourceAdapter') in {'uslm-section-text-v1','uslm-section-text-v2-omitted-xhtml','uslm-section-text-v12-title13'}
 preserved_us_references={};preserved_us_reference_review=None
 if us:
  from us_reference_review import preserved_citations
  preserved_us_references,preserved_us_reference_review=preserved_citations(source,m)
 semantic_v2=source['document'].get('sourceAdapter')=='de-xml-text-structure-v2'
 announcement_v3=source['document'].get('sourceAdapter')=='de-xml-text-structure-v3-official-announcement'
 if announcement_v3:
  document=source['document']
  if d['sourceId'] not in announcement_sources_verified:
   from german_announcement_recovery import verify as verify_announcement_recovery
   private=(ROOT.parent/source['adapterVerification']['privateXmlEvidence']).resolve();assert private.is_relative_to(ROOT.parent/'.tools') and private.parts[len(ROOT.parent.parts)+1].startswith('world-law-i18n-')
   raw=private.read_bytes();assert hashof(raw)==document['sourceSha256'];registered=next(item for item in queue['documents'] if item['sourceId']==d['sourceId'])
   proof=verify_announcement_recovery(xml_source_tree(raw),document,registered,source['sourcePublishedCommit'],ROOT);assert proof==source['adapterVerification']['officialAnnouncementRecoveryReview'];announcement_sources_verified[d['sourceId']]=proof
  assert d['sourceOfficialAnnouncementReview']==document['officialAnnouncementReview'] and d['sourceOfficialAnnouncementReviewVerification']==announcement_sources_verified[d['sourceId']]
  assert d['sourceRenderingRevision']==document['renderingRevision'] and d['sourceOriginalOfficialRevisionIdentifier']==document['originalSourceRevisionIdentifier'] and d['sourceProcessingCorrectionTranslation']==m['processingCorrectionTranslations'][d['targetLanguage']]
 if semantic_v2:
  document=source['document']
  if d['sourceId'] not in semantic_sources_verified:
   private=(ROOT.parent/source['adapterVerification']['privateXmlEvidence']).resolve()
   assert private.is_relative_to(ROOT.parent/'.tools') and private.parts[len(ROOT.parent.parts)+1].startswith('world-law-i18n-')
   raw=private.read_bytes();assert hashof(raw)==document['sourceSha256']
   proof=validate_semantic_layout(xml_source_tree(raw),document,source.get('sourceSemanticLayoutReviewPublication'))
   assert proof==source['adapterVerification']['semanticLayoutReview']
   semantic_sources_verified[d['sourceId']]=proof
  assert d['sourceSemanticLayoutReview']==document['semanticLayoutReview'] and d['sourceSemanticLayoutReviewVerification']==semantic_sources_verified[d['sourceId']]
  if document.get('renderingRevision'):
   assert d['sourceRenderingRevision']==document['renderingRevision'] and d['sourceOriginalOfficialRevisionIdentifier']==document['originalSourceRevisionIdentifier']
   assert d['sourceProcessingCorrectionTranslation']==m['processingCorrectionTranslations'][d['targetLanguage']]
  else:
   assert d['sourceSemanticRenderingMode']=='initial-published-snapshot' and d['sourceSemanticLayoutReviewPublication']==source['sourceSemanticLayoutReviewPublication']
   assert not m.get('processingCorrectionTranslations') and 'sourceRenderingRevision' not in d and 'sourceProcessingCorrectionTranslation' not in d
 original=Projection();original.feed(source['originalArticleHtml']);translated=Projection();translated.feed((ROOT/d['html']).read_text(encoding='utf-8'))
 assert translated.article_count==1 and translated.html_lang==translated.article_lang==d['targetLanguage']
 if announcement_v3:
  output=(ROOT/d['html']).read_text(encoding='utf-8');assert output.count('data-de-renderer="de-xml-text-structure-v3-official-announcement"')==1
  assert html.escape(m['processingCorrectionTranslations'][d['targetLanguage']]['notice'],quote=True) in output and document['renderingRevision']['previousCanonicalUrl'] in translated.links
 if semantic_v2:
  output=(ROOT/d['html']).read_text(encoding='utf-8')
  assert output.count('data-de-renderer="de-xml-text-structure-v2"')==1
  if document.get('renderingRevision'):
   assert html.escape(m['processingCorrectionTranslations'][d['targetLanguage']]['notice'],quote=True) in output
   assert document['renderingRevision']['previousCanonicalUrl'] in translated.links
  else:
   assert 'class="processing-correction"' not in output
 assert translated.nodes==original.nodes, (d['html'],'source structure altered')
 assert translated.sourceOrder==original.sourceOrder and translated.omissions==original.omissions
 assert len(translated.omissions)==len(source['document']['omissions'])==d.get('sourceOmissionCount',0)
 if translated.omissions:
  output=(ROOT/d['html']).read_text(encoding='utf-8')
  notice=m['omissionTranslations'][d['targetLanguage']]
  assert output.count(html.escape(notice['body'],quote=True))==len(translated.omissions)
  assert 'Portal omission' not in output and 'Table, formula or figure content omitted.' not in output
 assert list(translated.leaves)==[str(x['id']) for x in source['leaves']]
 assert list(translated.leaves.values())==values
 assert len(values)==len(source['leaves'])==d['sourceLeafCount']==d['translatedLeafCount']
 assert hashof('\n'.join(values).encode())==d['translatedBodySha256']
 assert hashof((ROOT/d['html']).read_bytes())==d['htmlSha256']
 assert source['sourcePublishedCommit']==d['sourcePublishedCommit'] and source['document']['canonicalUrl']==d['originalCanonicalUrl']
 for key in ['effectiveDate','revisionIdentifier','promulgationDate']:assert source['document'][key]==d[key]
 assert d['sourceLanguage'].split('-')[0]!=d['targetLanguage'] and d['reviewStatus']=='machine-unreviewed' and d['humanReviewed'] is False
 assert d['configuredModel']=='gpt-6.1-sol' and d['resolvedProviderModelId'] is None
 assert datetime.datetime.fromisoformat(d['generatedAt'])<=datetime.datetime.fromisoformat(d['verifiedAt'])
 from german_eight_decree_delegation_review import check as check_german_eight_decree_delegation
 german_eight_decree_delegation_checks.update(check_german_eight_decree_delegation(source,m,d['targetLanguage'],values))
 from german_eight_public_instrument_review import check as check_german_eight_public_instrument
 german_eight_public_instrument_checks.update(check_german_eight_public_instrument(source,m,d['targetLanguage'],values))
 from german_sixteen_designation_review import check as check_german_sixteen_designation
 german_sixteen_designation_checks.update(check_german_sixteen_designation(source,m,d['targetLanguage'],values))
 from german_editorial_status_notice import check as check_german_editorial_status_notice
 german_editorial_status_notice_checks.update(check_german_editorial_status_notice(source,m,d['targetLanguage'],values))
 from german_twenty_four_short_scope_review import check as check_german_twenty_four_short_scope
 german_twenty_four_short_scope_checks.update(check_german_twenty_four_short_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_rate_reciprocity_scope_review import check as check_german_twenty_four_rate_reciprocity_scope
 german_twenty_four_rate_reciprocity_checks.update(check_german_twenty_four_rate_reciprocity_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_factor_protection_review import check as check_german_twenty_four_factor_protection
 german_twenty_four_factor_protection_checks.update(check_german_twenty_four_factor_protection(source,m,d['targetLanguage'],values))
 from german_twenty_four_maintenance_liability_review import check as check_german_twenty_four_maintenance_liability
 german_twenty_four_maintenance_liability_checks.update(check_german_twenty_four_maintenance_liability(source,m,d['targetLanguage'],values))
 from german_source_bound_territorial_names import preserved_proper_names
 preserved_german_names=preserved_proper_names(source,m,d['targetLanguage'],values)
 assert d.get('sourceBoundTerritorialProperNames',{})==preserved_german_names
 from german_twenty_four_trade_authority_review import check as check_german_twenty_four_trade_authority
 german_twenty_four_trade_authority_checks.update(check_german_twenty_four_trade_authority(source,m,d['targetLanguage'],values))
 from german_twenty_four_authority_coins_review import check as check_german_twenty_four_authority_coins
 german_twenty_four_authority_coins_checks.update(check_german_twenty_four_authority_coins(source,m,d['targetLanguage'],values))
 from german_twenty_four_relocation_insurance_review import check as check_german_twenty_four_relocation_insurance
 german_twenty_four_relocation_insurance_checks.update(check_german_twenty_four_relocation_insurance(source,m,d['targetLanguage'],values))
 from german_twenty_four_fiscal_boundary_review import check as check_german_twenty_four_fiscal_boundary
 german_twenty_four_fiscal_boundary_checks.update(check_german_twenty_four_fiscal_boundary(source,m,d['targetLanguage'],values))
 from german_twenty_four_pension_conventions_review import check as check_german_twenty_four_pension_conventions
 german_twenty_four_pension_conventions_checks.update(check_german_twenty_four_pension_conventions(source,m,d['targetLanguage'],values))
 from german_twenty_four_marks_social_review import check as check_german_twenty_four_fiscal_boundary
 german_twenty_four_marks_social_checks.update(check_german_twenty_four_fiscal_boundary(source,m,d['targetLanguage'],values))
 from german_twenty_four_rates_reciprocity_review import check as check_german_twenty_four_pension_conventions
 german_twenty_four_rates_reciprocity_checks.update(check_german_twenty_four_pension_conventions(source,m,d['targetLanguage'],values))
 from german_1987_distinct_publications_review import check as check_1987_publication_relationship
 german_1987_publication_relationship_checks.update(check_1987_publication_relationship(source,m,d['targetLanguage'],values,(ROOT/d['html']).read_text(encoding='utf-8'),d))
 from german_coin_distinct_publications_review import check as check_coin_publication_relationship
 german_coin_publication_relationship_checks.update(check_coin_publication_relationship(source,m,d['targetLanguage'],values,(ROOT/d['html']).read_text(encoding='utf-8'),d))
 from german_twenty_four_proof_authority_review import check as check_german_twenty_four_proof_authority
 german_twenty_four_proof_authority_checks.update(check_german_twenty_four_proof_authority(source,m,d['targetLanguage'],values))
 from german_twenty_four_approval_transition_review import check as check_german_twenty_four_approval_transition
 german_twenty_four_approval_transition_checks.update(check_german_twenty_four_approval_transition(source,m,d['targetLanguage'],values))
 from german_twenty_four_maintenance_transition_review import check as check_german_twenty_four_maintenance_transition
 german_twenty_four_maintenance_transition_checks.update(check_german_twenty_four_maintenance_transition(source,m,d['targetLanguage'],values))
 from german_twenty_four_historical_approval_review import check as check_german_twenty_four_historical_approval
 german_twenty_four_historical_approval_checks.update(check_german_twenty_four_historical_approval(source,m,d['targetLanguage'],values))
 from german_twenty_four_factors_levies_authority_review import check as check_german_twenty_four_factors_levies_authority
 german_twenty_four_factors_levies_authority_checks.update(check_german_twenty_four_factors_levies_authority(source,m,d['targetLanguage'],values))
 from german_twenty_four_contributions_scope_review import check as check_german_twenty_four_contributions_scope
 german_twenty_four_contributions_scope_checks.update(check_german_twenty_four_contributions_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_reciprocity_scope_review import check as check_german_twenty_four_reciprocity_scope
 german_twenty_four_reciprocity_scope_checks.update(check_german_twenty_four_reciprocity_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_publication_designation_scope_review import check as check_german_twenty_four_publication_designation_scope
 german_twenty_four_publication_designation_scope_checks.update(check_german_twenty_four_publication_designation_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_conditions_continuity_scope_review import check as check_german_twenty_four_conditions_continuity_scope
 german_twenty_four_conditions_continuity_scope_checks.update(check_german_twenty_four_conditions_continuity_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_treasury_procedure_scope_review import check as check_german_twenty_four_treasury_procedure_scope
 german_twenty_four_treasury_procedure_scope_checks.update(check_german_twenty_four_treasury_procedure_scope(source,m,d['targetLanguage'],values))
 from german_exact_roman_numbering_review import preserved_roman_labels
 preserved_german_roman_labels=preserved_roman_labels(source,m,d['targetLanguage'],values)
 from german_additional_exact_roman_numbering_review import preserved_additional_roman_labels
 preserved_german_additional_roman_labels=preserved_additional_roman_labels(source,m,d['targetLanguage'],values)
 from german_financial_portfolio_exact_roman_review import preserved_financial_portfolio_roman_labels
 preserved_german_financial_portfolio_roman_labels=preserved_financial_portfolio_roman_labels(source,m,d['targetLanguage'],values)
 from german_competence_treaties_exact_roman_review import preserved_competence_treaties_roman_labels
 preserved_german_competence_treaties_roman_labels=preserved_competence_treaties_roman_labels(source,m,d['targetLanguage'],values)
 from german_twenty_four_competence_reciprocity_status_scope_review import preserved_assigned_abbreviations
 preserved_german_assigned_abbreviations=preserved_assigned_abbreviations(source,m,d['targetLanguage'],values)
 from german_twenty_four_administration_transition_scope_review import check as check_german_twenty_four_administration_transition_scope
 german_twenty_four_administration_transition_scope_checks.update(check_german_twenty_four_administration_transition_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_marks_delegation_scope_review import check as check_german_twenty_four_marks_delegation_scope
 german_twenty_four_marks_delegation_scope_checks.update(check_german_twenty_four_marks_delegation_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_financial_temporal_scope_review import check as check_german_twenty_four_financial_temporal_scope
 german_twenty_four_financial_temporal_scope_checks.update(check_german_twenty_four_financial_temporal_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_income_portfolio_compensation_scope_review import check as check_german_twenty_four_income_portfolio_compensation_scope
 german_twenty_four_income_portfolio_compensation_scope_checks.update(check_german_twenty_four_income_portfolio_compensation_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_competence_reciprocity_status_scope_review import check as check_german_twenty_four_competence_reciprocity_status_scope
 german_twenty_four_competence_reciprocity_status_scope_checks.update(check_german_twenty_four_competence_reciprocity_status_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_jurisdiction_conditions_appointments_scope_review import check as check_german_twenty_four_jurisdiction_conditions_appointments_scope
 german_twenty_four_jurisdiction_conditions_appointments_scope_checks.update(check_german_twenty_four_jurisdiction_conditions_appointments_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_training_treaties_financial_scope_review import check as check_german_twenty_four_training_treaties_financial_scope
 german_twenty_four_training_treaties_financial_scope_checks.update(check_german_twenty_four_training_treaties_financial_scope(source,m,d['targetLanguage'],values))
 from german_twenty_four_training_treaties_financial_scope_review import preserved_historical_ellipsis_markers
 preserved_german_historical_ellipsis_markers=preserved_historical_ellipsis_markers(source,m)
 markers=m.get('sourceStructuralMarkers',{})
 assert d['sourceStructuralMarkers']==markers
 if markers:
  assert source['document'].get('sourceAdapter') in {'flat-source-page-v1','de-xml-text-structure-v1','de-xml-text-structure-v2','de-xml-text-structure-v3-official-announcement'}
  by_id={str(leaf['id']):leaf['text'] for leaf in source['leaves']}
  by_leaf_id={str(leaf['id']):leaf for leaf in source['leaves']}
  assert set(markers).issubset(by_id)
  for key,value in markers.items():
   assert by_id[key]==value
   if german:assert by_leaf_id[key]['sourceParentTag']=='DT' and (re.fullmatch(r'[a-z]\)',value) or value in {'-','–'}) or by_leaf_id[key]['sourceParentTag']=='enbez' and value=='(XXXX)' or by_leaf_id[key]['sourceParentTag']=='P' and value=='-' or preserved_german_historical_ellipsis_markers.get(key)==value
   else:assert re.fullmatch(r'(?:[a-z]|\([a-z]\)|\d+[A-Z])',value)
   assert translated.leaves[key]==value
 assert all(v!=leaf['text'] or re.fullmatch(r'(?=[\s\S]*[\d０-９])[\d\s０-９().]+',v) or markers.get(str(leaf['id']))==v or preserved_us_references.get(str(leaf['id']))==v or preserved_german_names.get(str(leaf['id']))==v or preserved_german_roman_labels.get(str(leaf['id']))==v or preserved_german_additional_roman_labels.get(str(leaf['id']))==v or preserved_german_financial_portfolio_roman_labels.get(str(leaf['id']))==v or preserved_german_competence_treaties_roman_labels.get(str(leaf['id']))==v or preserved_german_assigned_abbreviations.get(str(leaf['id']))==v or (german or us) and leaf['role'] in {'source-identifier','structural-whitespace'} for v,leaf in zip(values,source['leaves']))
 if d['targetLanguage'] not in {'zh','ja'}:assert not re.search(r'[\u3040-\u30ff]',''.join(values)),d['html']
 if source['document'].get('sourceAdapter')=='flat-source-page-v1':
  assert hashof(('\n'.join(x['text'] for x in source['leaves'])+'\n').encode())==source['document']['textSha256']
  assert len(source['leaves'])==source['adapterVerification']['retainedLineCount']
  original_raw=source['originalPublishedArticleHtml']
  translated_article=re.search(r'<article\b.*?</article>',(ROOT/d['html']).read_text(encoding='utf-8'),re.S).group()
  assert original_raw.count('<br>')==translated_article.count('<br>')==len(values)
  shape_original=ArticleShape();shape_original.feed(original_raw)
  shape_translated=ArticleShape();shape_translated.feed(translated_article)
  assert shape_original.nodes==shape_translated.nodes,(d['html'],'flat source element structure changed')
  assert d['sourceReuseReview']['policy']=='OGL-3.0' and d['sourceLanguage']=='en' and d['targetLanguage']!='en'
  assert d['effectiveDate']==source['document']['effectiveDate'] and d['promulgationDate']==source['document']['promulgationDate']
 if us:
  from us_reference_review import date_checks
  us_source_date_checks+=date_checks(source,m,values)
  from us_reference_review import compound_and_roman_checks
  compound_count,roman_count=compound_and_roman_checks(source,m,values);us_compound_reference_checks+=compound_count;us_roman_reference_checks+=roman_count
  for reference_key in ['sourceUSCompoundReferenceChecks','sourceUSRomanReferenceChecks']:assert d.get(reference_key,[])==m.get(reference_key,[])
  assert d.get('sourceDateTranslationChecks',[])==m.get('sourceDateTranslationChecks',[])
  if preserved_us_references:
   assert d['sourcePreservedReferenceLeaves']==preserved_us_references and d['sourcePreservedReferenceVerification']==preserved_us_reference_review
   assert all(translated.leaves[key]==value for key,value in preserved_us_references.items())
   if source['document']['sourceIdentifier'] in {'/us/usc/t13/s305','/us/usc/t13/s301'}:
    from us_title13_export_penalty_trade_reference import BOUND
    assert preserved_us_references==BOUND[int(source['document']['sourceIdentifier'].rsplit('/s',1)[1])]['preserved']
   elif source['document']['sourceIdentifier'] in {'/us/usc/t13/s91','/us/usc/t13/s24'}:
    from us_title13_financial_employment_reference import BOUND
    assert preserved_us_references==BOUND[int(source['document']['sourceIdentifier'].rsplit('/s',1)[1])]['preserved']
   elif source['document']['sourceIdentifier'] in {'/us/usc/t13/s23','/us/usc/t13/s401','/us/usc/t13/s21'}:
    from us_title13_workforce_exchange_confidentiality_reference import BOUND
    assert preserved_us_references==BOUND[int(source['document']['sourceIdentifier'].rsplit('/s',1)[1])]['preserved']
   elif source['document']['sourceIdentifier']=='/us/usc/t13/s26':
    assert preserved_us_references=={'4':'5 U.S.C. 837'}
   elif source['document']['sourceIdentifier']=='/us/usc/t13/s15':
    assert preserved_us_references=={'9':' (','10':'47 Stat. 412'}
   elif source['document']['sourceIdentifier']=='/us/usc/t13/s402':
    assert preserved_us_references=={'5':'.'}
   elif source['document']['sourceIdentifier']=='/us/usc/t1/s111':us_preserved_reference_checks+=len(preserved_us_references)
   elif source['document']['sourceIdentifier']=='/us/usc/t3/s5':us_title3_heading_punctuation_checks+=13
   elif source['document']['sourceIdentifier']=='/us/usc/t3/s15':
    assert len(preserved_us_references)==15;us_electoral_count_heading_separators+=15
   elif source['document']['sourceIdentifier']=='/us/usc/t4/s7':
    assert preserved_us_references=={'70':'34 U.S.C. 10284','71':').'};us_flag_position_code+=1;us_flag_position_punctuation+=1
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s421','/us/usc/t3/s425','/us/usc/t3/s431'}:
    us_access_safety_labor_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier']=='/us/usc/t3/s412':
    us_family_leave412_preserved+=len(preserved_us_references)
   elif source['document']['sourceIdentifier']=='/us/usc/t3/s411':
    us_civil_rights411_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s415','/us/usc/t3/s416'}:
    us_warn_veterans_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s106','/us/usc/t3/s107'}:
    us_vp_domestic_admin_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s435','/us/usc/t3/s454'}:
    us_remedies_agencies_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s413','/us/usc/t3/s414'}:
    us_labor_polygraph_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s401','/us/usc/t3/s417'}:
    us_employment_scope_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s451','/us/usc/t3/s452','/us/usc/t3/s453','/us/usc/t3/s456','/us/usc/t3/s471'}:
    us_procedure_nonlexical+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t3/s108','/us/usc/t3/s114'}:
    assert len(preserved_us_references)==1;us_eight_short_periods[source['document']['sourceIdentifier'].rsplit('s',1)[-1]]+=1
   elif source['document']['sourceIdentifier']=='/us/usc/t3/s105':
    assert len(preserved_us_references)==4;us_presidential_staff_nonlexical+=4
   elif source['document']['sourceIdentifier']=='/us/usc/t4/s124':
    assert len(preserved_us_references)==13;us_mobile_definitions_nonlexical+=13
   elif source['document']['sourceIdentifier']=='/us/usc/t4/s116':
    assert len(preserved_us_references)==4;us_mobile_scope_nonlexical+=4
   elif source['document']['sourceIdentifier']=='/us/usc/t4/s120':
    assert len(preserved_us_references)==2;us_mobile_zip_separators+=2
   elif source['document']['sourceIdentifier'] in {'/us/usc/t4/s119','/us/usc/t4/s126'}:
    n=source['document']['sourceIdentifier'].rsplit('s',1)[-1];assert len(preserved_us_references)==(4 if n=='119' else 2);us_mobile_database_separators[n]+=sum(text=='.—' for text in preserved_us_references.values())
   elif source['document']['sourceIdentifier'] in {'/us/usc/t4/s122','/us/usc/t4/s123'}:
    n=source['document']['sourceIdentifier'].rsplit('s',1)[-1];assert len(preserved_us_references)==(2 if n=='122' else 3);us_mobile_contract_separators[n]+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t4/s117','/us/usc/t4/s121'}:
    n=source['document']['sourceIdentifier'].rsplit('s',1)[-1];assert len(preserved_us_references)==(2 if n=='117' else 1);us_mobile_sourcing_heading_separators[n]+=len(preserved_us_references)
   elif source['document']['sourceIdentifier'] in {'/us/usc/t4/s110','/us/usc/t4/s111'}:
    n=source['document']['sourceIdentifier'].rsplit('s',1)[-1];assert len(preserved_us_references)==(1 if n=='110' else 3);us_definitions_employee_punctuation[n]+=len(preserved_us_references)
   elif source['document']['sourceIdentifier']=='/us/usc/t4/s143':
    assert preserved_us_references=={'11':'.'};us_archival_cost_periods+=1
   elif source['document']['sourceIdentifier'] in {'/us/usc/t4/s105','/us/usc/t4/s106'}:
    assert preserved_us_references=={'9':'.'};us_title4_tax_closing_checks+=1
   else:
    assert source['document']['sourceIdentifier']=='/us/usc/t1/s112b';us_preserved_code_citations+=4;us_preserved_citation_punctuation+=1
  from us_reference_review import section112b_reference_checks
  parentheses_count,article_count=section112b_reference_checks(source,m,values);us112b_parenthesized_checks+=parentheses_count;us112b_roman_checks+=article_count
  assert d['translatableSourceLeafCount']==sum(x['role']=='translatable-text' and str(x['id']) not in preserved_us_references for x in source['leaves'])
  from us_translation_semantics import check as check_us_semantics
  from us_translation_semantics import check_legislative_procedure
  from us_translation_semantics import check_appropriation_title_month
  from us_translation_semantics import check_code_edition_interval
  from us_reference_review import section204_citation_checks
  from us_translation_semantics import check_code_evidence_distinction
  from us_distribution_review import check as check_us_distribution
  from us_electoral_review import check as check_us_electoral
  from us_reference_review import section3_5_reference_checks
  from us_certification_review import check as check_us_certification
  us_title3_section5_reference_checks+=section3_5_reference_checks(source,values)
  us_certification_checks.update(check_us_certification(source,d['targetLanguage'],values))
  us_electoral_checks.update(check_us_electoral(source,d['targetLanguage'],values))
  from us_flag_review import check as check_us_flag
  us_flag_checks.update(check_us_flag(source,d['targetLanguage'],values))
  from us_civilian_flag_review import check as check_us_civilian_flag
  us_civilian_flag_checks.update(check_us_civilian_flag(source,d['targetLanguage'],values))
  from us_public_custom_review import check as check_us_public_custom
  us_public_custom_checks.update(check_us_public_custom(source,d['targetLanguage'],values))
  from us_penalty_authority_review import check as check_us_penalty_authority
  us_penalty_authority_checks.update(check_us_penalty_authority(source,d['targetLanguage'],values))
  from us_motorfuel_review import check as check_us_motorfuel
  us_motorfuel_checks+=check_us_motorfuel(source,d['targetLanguage'],values)
  from us_title4_tax_review import check as check_us_title4_tax
  us_title4_tax_checks+=check_us_title4_tax(source,m,d['targetLanguage'],values)
  from us_tax_limits_review import check as check_us_tax_limits
  us_tax_limit_checks.update(check_us_tax_limits(source,d['targetLanguage'],values))
  from us_seal_seat_review import check as check_us_seal_seat
  us_seal_seat_checks.update(check_us_seal_seat(source,d['targetLanguage'],values))
  from us_flag_calendar_review import check as check_us_flag_calendar
  us_flag_calendar_checks+=check_us_flag_calendar(source,d['targetLanguage'],values)
  from us_flag_respect_review import check as check_us_flag_respect
  us_flag_respect_checks+=check_us_flag_respect(source,d['targetLanguage'],values)
  from us_flag_position_semantics import check as check_us_flag_position
  from us_flag_position_reference import reference_checks as check_us_flag_position_references
  us_flag_position_checks+=check_us_flag_position(source,d['targetLanguage'],values)
  flag_position_labels,flag_position_romanI=check_us_flag_position_references(source,values);us_flag_position_labels+=flag_position_labels;us_flag_position_romanI+=flag_position_romanI
  from us_compact_congress_service_tax_review import check as check_us_compact_congress_service_tax
  us_compact_congress_service_tax_checks.update(check_us_compact_congress_service_tax(source,d['targetLanguage'],values))
  from us_judgment_appropriation_review import check as check_us_judgment_appropriation
  us_judgment_appropriation_checks.update(check_us_judgment_appropriation(source,d['targetLanguage'],values))
  from us_territorial_archives_review import check as check_us_territorial_archives
  us_territorial_archives_checks.update(check_us_territorial_archives(source,d['targetLanguage'],values))
  from us_archival_distribution_review import check as check_us_archival_distribution
  us_archival_distribution_checks.update(check_us_archival_distribution(source,d['targetLanguage'],values))
  from us_certificate_transmission_review import check as check_us_certificate_transmission
  us_certificate_transmission_checks.update(check_us_certificate_transmission(source,d['targetLanguage'],values))
  from us_debate_limits_review import check as check_us_debate_limits
  us_debate_limits_checks.update(check_us_debate_limits(source,d['targetLanguage'],values))
  from us_joint_session_recess_review import check as check_us_joint_session_recess
  us_joint_session_recess_checks+=check_us_joint_session_recess(source,d['targetLanguage'],values)
  from us_acting_succession_review import check as check_us_acting_succession
  us_acting_succession_checks.update(check_us_acting_succession(source,d['targetLanguage'],values))
  from us_term_compensation_travel_review import check as check_us_term_compensation_travel
  us_term_compensation_travel_checks.update(check_us_term_compensation_travel(source,d['targetLanguage'],values))
  from us_vp_salary_adjustment_review import check as check_us_vp_salary_adjustment
  us_vp_salary_adjustment_checks.update(check_us_vp_salary_adjustment(source,d['targetLanguage'],values))
  from us_retirement_income_review import check as check_us_retirement_income
  us_retirement_income_checks.update(check_us_retirement_income(source,d['targetLanguage'],values))
  from us_electoral_count_review import check as check_us_electoral_count
  us_electoral_count_checks.update(check_us_electoral_count(source,m,d['targetLanguage'],values))
  from us_definitions_employee_tax_review import check as check_us_definitions_employee
  us_definitions_employee_checks.update(check_us_definitions_employee(source,m,d['targetLanguage'],values))
  from us_mobile_sourcing_correction_review import check as check_us_mobile_sourcing
  us_mobile_sourcing_checks.update(check_us_mobile_sourcing(source,m,d['targetLanguage'],values))
  from us_mobile_contract_review import check as check_us_mobile_contract
  us_mobile_contract_checks.update(check_us_mobile_contract(source,m,d['targetLanguage'],values))
  from us_mobile_database_review import check as check_us_mobile_database
  us_mobile_database_checks.update(check_us_mobile_database(source,m,d['targetLanguage'],values))
  from us_mobile_zip_review import check as check_us_mobile_zip
  us_mobile_zip_checks.update(check_us_mobile_zip(source,m,d['targetLanguage'],values))
  from us_mobile_scope_review import check as check_us_mobile_scope
  us_mobile_scope_checks.update(check_us_mobile_scope(source,m,d['targetLanguage'],values))
  from us_mobile_definitions_review import check as check_us_mobile_definitions
  us_mobile_definitions_checks.update(check_us_mobile_definitions(source,m,d['targetLanguage'],values))
  from us_election_definitions_severability_review import check as check_us_election_definitions
  us_election_definitions_checks.update(check_us_election_definitions(source,m,d['targetLanguage'],values))
  from us_presidential_staff_review import check as check_us_presidential_staff
  us_presidential_staff_checks.update(check_us_presidential_staff(source,m,d['targetLanguage'],values))
  from us_eight_short_review import check as check_us_eight_short
  us_eight_short_checks.update(check_us_eight_short(source,m,d['targetLanguage'],values))
  from us_procedure_review import check as check_us_procedure
  us_t3_employment_procedure_checks.update(check_us_procedure(source,m,d['targetLanguage'],values))
  from us_employment_scope_review import check as check_us_employment_scope
  us_employment_scope_checks.update(check_us_employment_scope(source,m,d['targetLanguage'],values))
  from us_personnel_report_review import check as check_us_personnel_report113
  us_personnel_report113_checks.update(check_us_personnel_report113(source,m,d['targetLanguage'],values))
  from us_labor_polygraph_review import check as check_us_labor_polygraph
  us_labor_polygraph_checks.update(check_us_labor_polygraph(source,m,d['targetLanguage'],values))
  from us_remedies_agencies_review import check as check_us_remedies_agencies
  us_remedies_agencies_checks.update(check_us_remedies_agencies(source,m,d['targetLanguage'],values))
  from us_vp_domestic_admin_review import check as check_us_vp_domestic_admin
  us_vp_domestic_admin_checks.update(check_us_vp_domestic_admin(source,m,d['targetLanguage'],values))
  from us_warn_veterans_review import check as check_us_warn_veterans
  us_warn_veterans_checks.update(check_us_warn_veterans(source,m,d['targetLanguage'],values))
  from us_civil_rights411_review import check as check_us_civil_rights411
  us_civil_rights411_checks.update(check_us_civil_rights411(source,m,d['targetLanguage'],values))
  from us_family_leave412_review import check as check_us_family_leave412
  us_family_leave412_checks.update(check_us_family_leave412(source,m,d['targetLanguage'],values))
  from us_access_safety_labor_review import check as check_us_access_safety_labor
  us_access_safety_labor_checks.update(check_us_access_safety_labor(source,m,d['targetLanguage'],values))
  from us_title13_eight_short_review import check as check_us_title13_eight_short
  us_title13_eight_short_checks.update(check_us_title13_eight_short(source,m,d['targetLanguage'],values))
  from us_title13_contract_sampling_cotton_review import check as check_us_title13_contract_sampling_cotton
  us_title13_contract_sampling_cotton_checks.update(check_us_title13_contract_sampling_cotton(source,m,d['targetLanguage'],values))
  from us_title13_census_timing_evidence_agency_review import check as check_us_title13_census_timing_evidence_agency
  us_title13_census_timing_evidence_agency_checks.update(check_us_title13_census_timing_evidence_agency(source,m,d['targetLanguage'],values))
  from us_title13_cotton_savings_delegation_penalty_review import check as check_us_title13_cotton_savings_delegation_penalty
  us_title13_cotton_savings_delegation_penalty_checks.update(check_us_title13_cotton_savings_delegation_penalty(source,m,d['targetLanguage'],values))
  from us_title13_lease_pay_disclosure_population_review import check as check_us_title13_lease_pay_disclosure_population
  us_title13_lease_pay_disclosure_population_checks.update(check_us_title13_lease_pay_disclosure_population(source,m,d['targetLanguage'],values))
  from us_title13_transport_response_mental_state_review import check as check_us_title13_transport_response_mental_state
  us_title13_transport_response_mental_state_checks.update(check_us_title13_transport_response_mental_state(source,m,d['targetLanguage'],values))
  from us_title13_workforce_exchange_confidentiality_review import check as check_us_title13_workforce_exchange_confidentiality
  us_title13_workforce_exchange_confidentiality_checks.update(check_us_title13_workforce_exchange_confidentiality(source,m,d['targetLanguage'],values))
  from us_title13_copies_export_penalties_address_review import check as check_us_title13_copies_export_penalties_address
  us_title13_copies_export_penalties_address_checks.update(check_us_title13_copies_export_penalties_address(source,m,d['targetLanguage'],values))
  from us_title13_financial_employment_review import check as check_us_title13_financial_employment
  us_title13_financial_employment_checks.update(check_us_title13_financial_employment(source,m,d['targetLanguage'],values))
  from us_title13_export_penalty_trade_review import check as check_us_title13_export_penalty_trade
  us_title13_export_penalty_trade_checks.update(check_us_title13_export_penalty_trade(source,m,d['targetLanguage'],values))
  from us_title13_census_calendar_review import check as check_us_title13_census_calendar
  us_title13_census_calendar_checks.update(check_us_title13_census_calendar(source,m,d['targetLanguage'],values))
  us_distribution_checks.update(check_us_distribution(source,d['targetLanguage'],values))
  us_code_citation_template_checks+=section204_citation_checks(source,values)
  us_code_evidence_distinction_checks+=check_code_evidence_distinction(source,d['targetLanguage'],values)
  us_code_edition_interval_checks+=check_code_edition_interval(source,d['targetLanguage'],values)
  us_appropriation_month_checks+=check_appropriation_title_month(source,d['targetLanguage'],values)
  us_amount_checks+=check_us_semantics(source,m,d['targetLanguage'],values)
  us_procedure_checks.update(check_legislative_procedure(source,d['targetLanguage'],values))
  from us_registered_sections import verify as verify_us,case as us_case
  from us_section_projection import Projection as USProjection,POLICY as US_POLICY
  document=source['document'];assert d['sourceLanguage']=='en' and d['targetLanguage']!='en' and d['sourceReuseReview']['policy']==US_POLICY
  configuration=us_case(document,source['sourcePublishedCommit']);US_PIN=configuration['pin']
  title_output=(ROOT/d['html']).read_text(encoding='utf-8');assert re.findall(r'Own positive-law Title(\d+) U.S. Code section',title_output)==[str(document['codeTitle'])]
  assert d['sourcePublishedCommit']==US_PIN and d['sourceRepository']==source['sourceRepository']==configuration.get('sourceRepository','world-law-us')
  if d['sourceId'] not in us_sources_verified:
   private=(ROOT.parent/source['adapterVerification']['privateXmlEvidence']).resolve();assert private==ROOT.parent/'.tools'/configuration['privateDirectory']/configuration['xmlFile']
   leaves,proof=verify_us(private.read_bytes(),document,US_PIN,source['originalSourceProjectionHtml']);assert leaves==source['leaves'] and all(source['adapterVerification'][k]==v for k,v in proof.items())
   us_sources_verified[d['sourceId']]=proof
  assert d['sourceSectionProjectionVerification']==source['adapterVerification']
  output=(ROOT/d['html']).read_text(encoding='utf-8');article=re.search(r'<article\b.*?</article>',output,re.S).group();assert article.count('data-us-renderer="'+configuration['adapter']+'"')==1
  a=USProjection();a.feed(source['originalArticleHtml']);a.close();b=USProjection();b.feed(article);b.close()
  assert not a.stack and not b.stack and a.nodes==b.nodes and [(i,p) for i,p,t in a.leaves]==[(i,p) for i,p,t in b.leaves] and a.omissions==b.omissions
  identifiers={}
  for leaf,value,(i,parent,text) in zip(source['leaves'],values,a.leaves):
   role='structural-whitespace' if not text.strip() else 'source-identifier' if parent.split(':')[0]=='num' else 'translatable-text'
   assert leaf['id']==i and leaf['sourceParentNode']==parent and leaf['text']==text and leaf['role']==role
   if role!='translatable-text':assert value==text;identifiers[str(i)]=role
  assert d['sourceIdentifierAndWhitespaceLeaves']==identifiers and d['sourceSectionXMLSha256']==document['sourceSectionXMLSha256']
  assert d['sourceReleasePointDate']==document['releasePointDate'] and d['sourceXMLCreatedMetadata']==document['sourceXMLCreatedMetadata'] and d['sourceCredit']==document['sourceCredit']
  assert d['effectiveDate'] is None and d['promulgationDate'] is None and (ROOT/'us-structured.css').is_file()
  assert all(s not in article for s in ['Omitted:','This source subtree is omitted','This notice is not statutory wording.'])
 if german:
  assert d['sourceLanguage']=='de' and d['targetLanguage']!='de' and d['sourceReuseReview']['policy']=='UrhG-5-1'
  assert d['effectiveDate'] is None and d['promulgationDate'] is None
  assert d['originalExecutionDate']==source['document']['originalExecutionDate'] and d['sourceXmlBuildDate']==source['document']['sourceBuildDate']
  assert source['adapterVerification']['rawXmlPublished'] is False
  assert hashof(source['originalSourceProjectionHtml'].encode())==source['document']['structuredRendering']['htmlSha256']
  original_de=GermanProjection();original_de.feed(source['originalArticleHtml']);original_de.close()
  target_de=GermanProjection();target_de.feed(re.search(r'<article\b.*?</article>',(ROOT/d['html']).read_text(encoding='utf-8'),re.S).group());target_de.close()
  assert not original_de.stack and not target_de.stack and original_de.current is None and target_de.current is None
  assert original_de.nodes==target_de.nodes
  assert [(i,parent) for i,parent,_ in original_de.leaves]==[(i,parent) for i,parent,_ in target_de.leaves]
  expected_identifiers={}
  for (id,parent,text),leaf,value in zip(original_de.leaves,source['leaves'],values):
   assert leaf['id']==id and leaf['text']==text and leaf['sourceParentNode']==parent
   assert leaf['sourceParentTag']==parent.split(':')[0]
   role='structural-whitespace' if not text.strip() else 'source-identifier' if parent.split(':')[0] in {'jurabk','amtabk','periodikum','zitstelle','ausfertigung-datum'} else 'translatable-text'
   assert leaf['role']==role
   if role!='translatable-text':assert value==text;expected_identifiers[str(id)]=role
  assert d['sourceIdentifierAndWhitespaceLeaves']==expected_identifiers
  assert d['translatableSourceLeafCount']==sum(leaf['role']=='translatable-text' for leaf in source['leaves'])
  assert hashof(json.dumps([x['text'] for x in source['leaves']],ensure_ascii=False,separators=(',',':')).encode())==source['document']['structuredRendering']['retainedLeafSequenceSha256']
  assert hashof(''.join(x['text'] for x in source['leaves']).encode())==source['document']['textSha256']
  assert (ROOT/'de-structured.css').is_file()
 for i,expected in enumerate(m.get('expectedNumericReferences',[])):
  actual=[int(n) for n in re.findall(r'\d+',values[i])]
  assert collections.Counter(actual)==collections.Counter(expected),(d['html'],i,actual,expected)
 assert d.get('sourceLiteralReferenceChecks',[])==m.get('sourceLiteralReferenceChecks',[])
 for reference in m.get('sourceLiteralReferenceChecks',[]):
  literal_reference_checks+=1
  token=reference['sourceToken'];assert re.fullmatch(r'\d+[A-Za-z]+',token)
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==reference['sourceLeafId'])
  pattern=r'(?<![A-Za-z0-9])'+re.escape(token)+r'(?![A-Za-z0-9])'
  assert len(re.findall(pattern,source['leaves'][position]['text']))==reference['expectedOccurrences']
  assert len(re.findall(pattern,values[position]))==reference['expectedOccurrences'],(d['html'],reference,'statutory suffix changed')
 assert d.get('sourceDottedReferenceChecks',[])==m.get('sourceDottedReferenceChecks',[])
 for reference in m.get('sourceDottedReferenceChecks',[]):
  assert german and d['sourceId']=='de-gii-tvmindestlohn-vflughsik-4-20260506175456-a4cd8d229c3a' and d['sourcePublishedCommit']=='bc3f064ad3476eba29597fd7449e49112af6f532'
  token=reference['sourceToken'];assert re.fullmatch(r'\d+(?:[./]\d+)+',token)
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==reference['sourceLeafId']);pattern=r'(?<![\d./])'+re.escape(token)+r'(?!\d|[./]\d)'
  assert len(re.findall(pattern,source['leaves'][position]['text']))==reference['expectedOccurrences']
  assert len(re.findall(pattern,values[position]))==reference['expectedOccurrences'],(d['html'],reference,'structured statutory reference changed')
 assert d.get('sourceRomanReferenceChecks',[])==m.get('sourceRomanReferenceChecks',[])
 for reference in m.get('sourceRomanReferenceChecks',[]):
  assert german and d['sourcePublishedCommit']=='bc3f064ad3476eba29597fd7449e49112af6f532'
  if d['sourceId']=='de-gii-tvmindestlohn-vflughsik-4-20260506175456-a4cd8d229c3a':assert reference['sourceLeafId'] in {28,38,44,46,48,50,89}
  else:assert d['sourceId']=='de-gii-tvmindestlohn-ger-stb-9-20260506175455-e7d1ba26ad89' and reference['sourceLeafId'] in {19,24,25,26,30}
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==reference['sourceLeafId']);pattern=r'(?<![A-Za-z])[IVXLCDM]+(?![A-Za-z])'
  if d['sourceId']=='de-gii-tvmindestlohn-ger-stb-9-20260506175455-e7d1ba26ad89':
   from scaffolding_semantic_checks import roman_tokens
   assert roman_tokens(source['leaves'][position]['text'])==reference['expectedTokens']
   assert roman_tokens(values[position])==reference['expectedTokens'],(d['html'],'Roman statutory section or book changed')
   continue
  assert re.findall(pattern,source['leaves'][position]['text'])==reference['expectedTokens']
  assert re.findall(pattern,values[position])==reference['expectedTokens'],(d['html'],'Roman remuneration groups or their order changed')
 authority=source.get('adapterVerification',{}).get('additionalDocumentKindAuthorityReview')
 assert d.get('sourceAdditionalKindAuthorityReview')==authority
 if authority and authority.get('officialAdoptionOrApplicationIndependentlyVerified'):
  from german_additional_authority import verify as verify_additional_authority
  registered=next(item for item in queue['documents'] if item['sourceId']==d['sourceId'])
  assert verify_additional_authority(ROOT,ROOT.parent,source['document'],registered,source['sourcePublishedCommit'])==authority
 for quantity in m.get('sourceQuantityChecks',[]):
  quantity_checks+=1
  leaf=next(x for x in source['leaves'] if x['id']==quantity['sourceLeafId'])
  if quantity.get('sourceLanguage')=='de':
   assert german
   if quantity.get('sourceUnit')=='USD':
    assert quantity['sourceToken']=='sechzehn Millionen neunhunderttausend US-Dollar'
    amount=16*1_000_000+9*100_000
    assert amount==quantity['expectedBaseUnitAmount'] and leaf['text'].count(quantity['sourceToken'])==quantity['expectedOccurrences']
    assert re.fullmatch(r'\d+',quantity['targetNumberToken']) and int(quantity['targetNumberToken'])==amount
    assert quantity['targetCurrencyTerms'][d['targetLanguage']]=='USD'
    assert len(re.findall(r'(?<!\d)'+re.escape(quantity['targetNumberToken'])+r'\s*USD(?![A-Za-z])',translated.leaves[str(quantity['sourceLeafId'])]))==quantity['expectedOccurrences']
    continue
   if quantity.get('sourceUnit')=='EUR':
    match=re.fullmatch(r'(\d+(?:,\d+)?) Euro',quantity['sourceToken']);assert match
    amount=decimal.Decimal(match[1].replace(',','.'))
    assert amount==decimal.Decimal(str(quantity['expectedBaseUnitAmount'])) and leaf['text'].count(quantity['sourceToken'])==quantity['expectedOccurrences']
    assert re.fullmatch(r'\d+(?:,\d+)?',quantity['targetNumberToken'])
    assert decimal.Decimal(quantity['targetNumberToken'].replace(',','.'))==amount
    unit=quantity['targetCurrencyTerms'][d['targetLanguage']]
    assert len(re.findall(re.escape(quantity['targetNumberToken'])+r'\s*'+re.escape(unit),translated.leaves[str(quantity['sourceLeafId'])]))==quantity['expectedOccurrences']
    continue
   if quantity.get('sourceUnit')=='as-published-numeric-DM':
    assert d['sourceId']=='de-gii-orheinlotsoev-20160819215647-d9919f7ad2a3' and quantity['sourceLeafId']==53
    assert d['sourcePublishedCommit']=='4c0c8cc241ab31d12386f0fd852c2f922571cd06'
    match=re.fullmatch(r'(20|5) DM',quantity['sourceToken']);assert match
    amount=int(match[1]);assert amount==quantity['expectedBaseUnitAmount'] and quantity['expectedOccurrences']==1
    assert len(re.findall(r'(?<![\d.,])'+re.escape(quantity['sourceToken'])+r'(?![A-Za-z])',leaf['text']))==1
    assert quantity['targetNumberToken']==str(amount) and quantity['targetCurrencyTerms'][d['targetLanguage']]=='DM'
    assert quantity['currencyCorrectionOrConversion'] is False
    assert len(re.findall(r'(?<![\d.,])'+re.escape(quantity['targetNumberToken'])+r'\s*DM(?![A-Za-z])',translated.leaves[str(quantity['sourceLeafId'])]))==1
    continue
   if quantity.get('sourceUnit')=='as-published-literal-currency':
    assert d['sourceId']=='de-gii-lwgenv-20120625145927-a3bf9f74f3e2' and quantity['sourceLeafId']==14
    match=re.fullmatch(r'([1-9]\d{0,2}(?:\.\d{3})+) (Deutsche Markt)',quantity['sourceToken']);assert match
    amount=int(match[1].replace('.',''));assert amount==quantity['expectedBaseUnitAmount']==3500000 and leaf['text'].count(quantity['sourceToken'])==quantity['expectedOccurrences']==1
    assert quantity['sourceUnitLiteral']==match[2] and quantity['sourceUnitSpellingPreserved'] is True and quantity['currencyCorrectionOrConversion'] is False
    assert re.fullmatch(r'\d+',quantity['targetNumberToken']) and int(quantity['targetNumberToken'])==amount
    assert quantity['targetCurrencyTerms'][d['targetLanguage']]==match[2]
    assert len(re.findall(r'(?<!\d)'+re.escape(quantity['targetNumberToken'])+r'\s+'+re.escape(match[2])+r'(?![A-Za-z])',translated.leaves[str(quantity['sourceLeafId'])]))==1
    continue
   match=re.fullmatch(r'(ein|zwei|drei|vier|fünf|sechs|sieben|acht|neun)hundert Millionen Deutsche Mark',quantity['sourceToken']);assert match
   digit={'ein':1,'zwei':2,'drei':3,'vier':4,'fünf':5,'sechs':6,'sieben':7,'acht':8,'neun':9}[match[1]]
   amount=digit*100*1_000_000
   assert amount==quantity['expectedBaseUnitAmount'] and leaf['text'].count(quantity['sourceToken'])==quantity['expectedOccurrences']
   assert int(re.sub(r'\s','',quantity['targetNumberToken']))==amount
   translated_value=translated.leaves[str(quantity['sourceLeafId'])]
   assert len(re.findall(re.escape(quantity['targetNumberToken'])+r'\s*DM\b',translated_value))==quantity['expectedOccurrences']
   continue
  assert quantity['sourceToken'] in leaf['text'] and quantity['sourceToken'].endswith('円')
  assert japanese_integer(quantity['sourceToken'][:-1])==quantity['expectedBaseUnitAmount']
  assert int(re.sub(r'\s','',quantity['targetNumberToken']))==quantity['expectedBaseUnitAmount']
  translated_value=translated.leaves[str(quantity['sourceLeafId'])]
  unit=quantity['targetCurrencyTerms'][d['targetLanguage']]
  assert re.search(re.escape(quantity['targetNumberToken'])+r'\s*'+re.escape(unit),translated_value),(d['html'],'amount or currency unit changed')
 assert d.get('sourceUnitBasisChecks',[])==m.get('sourceUnitBasisChecks',[])
 for basis in m.get('sourceUnitBasisChecks',[]):
  unit_basis_checks+=1
  assert german
  if basis.get('sourceUnit','').startswith('scaffolding-'):
   from scaffolding_semantic_checks import verify as verify_scaffolding_basis
   verify_scaffolding_basis(source,d['targetLanguage'],translated.leaves[str(basis['sourceLeafId'])],basis)
   continue
  if basis.get('sourceUnit')=='h':
   assert d['sourceId']=='de-gii-orheinlotsoev-20160819215647-d9919f7ad2a3' and basis['sourceLeafId']==53
   assert d['sourcePublishedCommit']=='4c0c8cc241ab31d12386f0fd852c2f922571cd06'
   assert (basis['sourceToken'],basis['sourceUnit'],basis['expectedBaseUnits'])==('länger als vier Stunden','h',4)
   assert basis['strictlyGreaterThan'] is True and basis['expectedOccurrences']==1
   assert basis['targetTokens']==dict(zip(['ko','en','ja','zh','es','fr','ru','pt'],['4시간을 초과','longer than 4 hours','4時間を超える','超过4小时','más de 4 horas','plus de 4 heures','более 4 часов','mais de 4 horas']))
  elif basis.get('sourceUnit')=='m3/year':
   assert d['sourceId']=='de-gii-ustatg2005berpflentlv-20130916220008-416686224d8f' and basis['sourceLeafId']==12
   assert d['sourcePublishedCommit']=='bc3f064ad3476eba29597fd7449e49112af6f532'
   match=re.fullmatch(r'mindestens (\d{1,3})\u00a0(\d{3}) Kubikmeter pro Jahr',basis['sourceToken']);assert match
   assert int(match[1]+match[2])==basis['expectedBaseUnits']==2000 and basis['minimumInclusive'] is True and basis['expectedOccurrences']==1
   assert basis['aggregation']=='respective-abstracted-or-discharged-flow-not-combined'
   assert basis['targetTokens']==dict(zip(['ko','en','ja','zh','es','fr','ru','pt'],['연간 2000세제곱미터 이상','at least 2000 cubic metres per year','年間2000立方メートル以上','每年至少2000立方米','al menos 2000 metros cúbicos al año','au moins 2000 mètres cubes par an','не менее 2000 кубических метров в год','pelo menos 2000 metros cúbicos por ano']))
  elif basis.get('sourceUnit') in {'months','teaching-units/year'}:
   assert d['sourceId']=='de-gii-tvmindestlohn-vflughsik-4-20260506175456-a4cd8d229c3a' and d['sourcePublishedCommit']=='bc3f064ad3476eba29597fd7449e49112af6f532'
   if basis['sourceUnit']=='months':
    assert basis['sourceLeafId'] in {57,59} and basis['sourceToken']=='sechs Monaten' and basis['expectedBaseUnits']==6
    assert basis['sourceStartEventToken']==('nach Fälligkeit' if basis['sourceLeafId']==57 else 'nach der Ablehnung')
    events=['이행기가 도래한 후','after they fall due','履行期の到来後','到期后','desde su vencimiento','après leur exigibilité','после наступления срока исполнения','após o vencimento'] if basis['sourceLeafId']==57 else ['거절 후','after the rejection','拒絶後','遭拒绝后','desde el rechazo','après le rejet','после отказа','após a recusa']
    assert basis['targetStartEventTokens']==dict(zip(['ko','en','ja','zh','es','fr','ru','pt'],events))
    leaf=next(x for x in source['leaves'] if x['id']==basis['sourceLeafId']);assert leaf['text'].count(basis['sourceStartEventToken'])==1
    assert translated.leaves[str(basis['sourceLeafId'])].count(basis['targetStartEventTokens'][d['targetLanguage']])==1
    assert basis['targetTokens']==dict(zip(['ko','en','ja','zh','es','fr','ru','pt'],['6개월','6 months','6か月','6个月','6 meses','6 mois','6 месяцев','6 meses']))
   else:
    assert basis['sourceLeafId']==49 and basis['sourceToken']=='mindestens 25 Unterrichtseinheiten (à 45 Minuten) im Jahr' and basis['expectedBaseUnits']==25 and basis['minutesPerUnit']==45 and basis['minimumInclusive'] is True
    assert basis['targetTokens']==dict(zip(['ko','en','ja','zh','es','fr','ru','pt'],['연간 최소 25교육단위(각 45분)','at least 25 teaching units (45 minutes each) per year','年間最低25授業単位（各45分）','每年至少25教学单元（每单元45分钟）','al menos 25 unidades lectivas (de 45 minutos cada una) al año','au moins 25 unités d’enseignement (de 45 minutes chacune) par an','не менее 25 учебных единиц (по 45 минут каждая) в год','pelo menos 25 unidades letivas (de 45 minutos cada) por ano']))
  else:
   assert (basis['sourceToken'],basis['sourceUnit'],basis['expectedBaseUnits']) in {('einhundert Liter','L',100),('einhundert Kilogramm','kg',100)}
  leaf=next(x for x in source['leaves'] if x['id']==basis['sourceLeafId'])
  assert leaf['text'].count(basis['sourceToken'])==basis['expectedOccurrences']
  assert translated.leaves[str(basis['sourceLeafId'])].count(basis['targetTokens'][d['targetLanguage']])==basis['expectedOccurrences'],(d['html'],'quantity denominator changed')
 assert d['originalCanonicalUrl'] in translated.links
 assert len({u for u in translated.links if u.startswith(BASE) and d['sourceId']+'.html' in u})==8
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
sitemap=[n.text for n in ET.fromstring(control_raw['sitemap.xml']).findall('s:url/s:loc',ns)]
assert len(sitemap)==len(set(sitemap))==len(htmlfiles)
assert len(sitemap)<=50_000
assert set(sitemap)==expected_canonical_urls,'Sitemap set differs from complete manifest and auxiliary canonical set'
inventory13=load('sources/incremental-source-inventory-us-title13-pl119-154.json');assert inventory13['sourcePublishedCommit']=='c749837c3900a582690bf55dbd5f8b10a633c630' and inventory13['newCanonicalRoutes']==65
for candidate13 in inventory13['excludedOwnCandidatesNotCanonicalBodyPages']:
 assert candidate13['canonicalPortalURL'] is None and candidate13['retainedBodyCharacters']==0 and candidate13['completedLanguages']==[] and candidate13['exactEmptyBodyGuardRejected']
 assert not any(d.get('sourceOfficialIdentifier')==candidate13['sourceIdentifier'] for d in manifest['documents'])
for d in manifest['documents']:assert d['canonicalUrl'] in sitemap
assert len(queue['documents'])==queue['totalSourceDocuments']
assert len({x['sourceId'] for x in queue['documents']})==len(queue['documents'])
for item in queue['documents']:
 assert len(item['targetLanguages'])==len(set(item['targetLanguages']))==8
 assert item['sourceLanguage'].split('-')[0] not in item['targetLanguages']
 assert len(item['completedLanguages'])==(8 if item['status']=='complete-8-languages' else 0)
 if (item.get('sourceOnlyHeadingOrDeletionMarkers') or item.get('sourceHasNoRetainedStatutoryBody') or item.get('retainedStatutoryBodyNonWhitespaceCharacters')==0):
  assert item['status']=='pending-source-no-body' and item['completedLanguages']==[]
  assert not any(d['sourceId']==item['sourceId'] for d in manifest['documents'])
 if item.get('semanticExclusionReviewHold'):
  assert item['status']=='pending-semantic-exclusion-review' and item['completedLanguages']==[]
  assert not any(d['sourceId']==item['sourceId'] for d in manifest['documents'])
no_body=[item['sourceId'] for item in queue['documents'] if (item.get('sourceOnlyHeadingOrDeletionMarkers') or item.get('sourceHasNoRetainedStatutoryBody') or item.get('retainedStatutoryBodyNonWhitespaceCharacters')==0)]
assert queue.get('sourceNoBodyDocuments',[])==no_body and queue.get('blockedSourceNoBodyTranslations',0)==len(no_body)*8
noncanonical_us_empty=[]
if (ROOT/'sources/incremental-source-inventory-us-title3-pl119-154.json').exists():
 from us_title3_projection import PIN as US3_PIN,XML_SHA as US3_XML
 from us_section_projection import NS as US_NS,EXCLUDE as US_EXCLUDE
 inventory=load('sources/incremental-source-inventory-us-title3-pl119-154.json');assert inventory['sourcePublishedCommit']==US3_PIN and inventory['newCanonicalRoutes']==58
 private=ROOT.parent/'.tools/world-law-i18n-us-title3-input/title03-source.xml';raw=private.read_bytes();assert hashof(raw)==US3_XML
 root=ET.fromstring(raw);section_lookup={n.attrib.get('identifier'):n for n in root.iter() if n.tag=='{'+US_NS+'}section'}
 def us_retained(n):
  if n.tag.rsplit('}',1)[-1] in US_EXCLUDE:return ''
  return (n.text or '')+''.join(us_retained(c)+(c.tail or '') for c in n)
 noncanonical_us_empty=inventory['excludedOwnCandidatesNotCanonicalBodyPages'];assert len(noncanonical_us_empty)==6
 assert len({x['sourceIdentifier'] for x in noncanonical_us_empty})==6
 for item in noncanonical_us_empty:
  assert item['canonicalPortalURL'] is None and item['status']=='blocked-source-no-body' and item['completedLanguages']==[] and item['retainedBodyCharacters']==0
  section=section_lookup[item['sourceIdentifier']];assert hashof(ET.tostring(section,encoding='utf-8'))==item['sourceXMLSubtreeSha256']
  assert not ''.join(us_retained(c) for c in section if c.tag.rsplit('}',1)[-1] not in {'num','heading'}).strip()
  assert not any(d.get('sourceOfficialIdentifier')==item['sourceIdentifier'] for d in manifest['documents'])
review_holds=load('source-review-holds.json')
assert hashof((ROOT/review_holds['snapshot']).read_bytes())==review_holds['snapshotSha256']
held_ids=set(review_holds['holdSourceIds']);held_entries={item['sourceId'] for item in queue['documents'] if item.get('semanticExclusionReviewHold')}
assert held_entries==held_ids==set(queue['semanticExclusionReviewHoldDocuments'])
assert not held_ids&set(no_body) and queue['blockedSemanticExclusionReviewTranslations']==len(held_ids)*8
assert not held_ids&{d['sourceId'] for d in manifest['documents']}
cleared_v1={entry['sourceId']:entry for entry in review_holds.get('clearedV1Documents',[])}
assert set(queue['clearedV1SemanticReviewDocuments'])==set(cleared_v1) and not set(cleared_v1)&held_ids
for item in queue['documents']:
 if item['sourceId'] in cleared_v1:
  assert item['semanticExclusionV1Clearance']==cleared_v1[item['sourceId']]
  assert item['sourcePublishedCommit']==cleared_v1[item['sourceId']]['sourcePublishedCommit']
for d in manifest['documents']:
 if d['sourceId'] in cleared_v1:
  assert d['sourceSemanticExclusionV1Clearance']==cleared_v1[d['sourceId']]
  assert d['sourceSha256']==cleared_v1[d['sourceId']]['sourceSha256'] and d['sourceHtmlSha256']==cleared_v1[d['sourceId']]['sourceHtmlSha256']
files=[p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts]
assert all(p.resolve().is_relative_to(ROOT) and not p.is_symlink() for p in files)
assert max(p.stat().st_size for p in files)<95_000_000
total=sum(p.stat().st_size for p in files);assert total<700_000_000
report={'verifiedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ok':True,
 'capacityAccounting':'self-inclusive-final-UTF8-bytes',
 'sourceDocuments':manifest['sourceDocuments'],'translations':len(manifest['documents']),
 'retainedTranslatedLeaves':sum(x['translatedLeafCount'] for x in manifest['documents']),
 'sourceMonetaryQuantityChecks':quantity_checks,
 'sourceUnitBasisChecks':unit_basis_checks,
 'sourceLiteralReferenceChecks':literal_reference_checks,
 'sourceDottedReferenceChecks':sum(len(x.get('sourceDottedReferenceChecks',[])) for x in manifest['documents']),
 'sourceRomanReferenceChecks':sum(len(x.get('sourceRomanReferenceChecks',[])) for x in manifest['documents']),
 'sourceAdditionalKindAuthoritySources':len({x['sourceId'] for x in manifest['documents'] if x.get('sourceAdditionalKindAuthorityReview')}),
 'correctedV2SourcesWithRawSemanticVerification':sum(proof.get('processingCorrectionOnly') is True for proof in semantic_sources_verified.values()),
 'initialV2SourcesWithRawSemanticVerification':sum(proof.get('initialPublishedSnapshot') is True for proof in semantic_sources_verified.values()),
 'correctedV3SourcesWithRawOfficialAnnouncementVerification':len(announcement_sources_verified),
 'USOwnCodeSectionsWithRawNamespaceProjectionVerification':len(us_sources_verified),
 'USSourceBoundAnnualAppropriationChecks':us_amount_checks,
 'USSourceBoundLastSixDaysProcedureChecks':us_procedure_checks['sixDayProcedure'],
 'USSourceBoundTwoThirdsEachHouseChecks':us_procedure_checks['twoThirdsEachHouse'],
 'USSourceBoundTwoDistinctSavingsExceptionChecks':us_procedure_checks['twoDistinctSavingsExceptions'],
 'USSourceBoundPreservedStatutesAtLargeCitations':us_preserved_reference_checks,
 'USSourceBoundISODateTranslations':us_source_date_checks,
 'USSourceBoundCompoundReferenceChecks':us_compound_reference_checks,
 'USSourceBoundRomanArticleChecks':us_roman_reference_checks,
 'USSourceBoundPreservedCodeCitations':us_preserved_code_citations,
 'USSourceBoundClosingCitationPunctuationChecks':us_preserved_citation_punctuation,
 'US112bSourceParenthesizedReferenceChecks':us112b_parenthesized_checks,
 'US112bSourceRomanArticleChecks':us112b_roman_checks,
 'USSourceBoundAppropriationTitleMonthChecks':us_appropriation_month_checks,
 'USSourceBoundCodeEditionIntervalChecks':us_code_edition_interval_checks,
 'USSourceBoundCodeCitationTemplateChecks':us_code_citation_template_checks,
 'USSourceBoundCodeEvidenceDistinctionChecks':us_code_evidence_distinction_checks,
 'USSourceBoundDistributionRuleChecks':dict(us_distribution_checks),
 'USSourceBoundElectoralTemporalQuantityChecks':dict(us_electoral_checks),
 'USSourceBoundTitle4WrittenQuantityRelativeDateChecks':dict(us_flag_checks),
 'USSourceBoundTitle4CivilianCustomPermissionChecks':dict(us_civilian_flag_checks),
 'USSourceBoundTitle4PublicCustomDiscretionOathChecks':dict(us_public_custom_checks),
 'USSourceBoundTitle4PenaltyScopeStateAuthorityChecks':dict(us_penalty_authority_checks),
 'USSourceBoundTitle4MotorFuelExceptionDeadlineChecks':us_motorfuel_checks,
 'USSourceBoundTitle4TaxDatePunctuationExemptionChecks':us_title4_tax_checks,
 'USSourceBoundTitle4TaxClosingPeriods':us_title4_tax_closing_checks,
 'USSourceBoundTitle4TaxAuthorizationJurisdictionLimits':dict(us_tax_limit_checks),
 'USSourceBoundTitle4SealSeatExpressExceptionDiseaseChecks':dict(us_seal_seat_checks),
 'USSourceBoundTitle4FlagCalendarWeekdayLightingWeatherChecks':us_flag_calendar_checks,
 'USSourceBoundTitle4FlagRespectLimitedExceptionPatchDisposalChecks':us_flag_respect_checks,
 'USSourceBoundTitle4FlagPositionAuthorityHalfstaffChecks':us_flag_position_checks,
 'USSourceBoundTitle4FlagPositionLabelsAndReferences':us_flag_position_labels,
 'USSourceBoundTitle4FlagPositionRomanArticleI':us_flag_position_romanI,
 'USSourceBoundTitle4FlagPositionFactualCodeCitations':us_flag_position_code,
 'USSourceBoundTitle4FlagPositionClosingCitationPunctuation':us_flag_position_punctuation,
 'USSourceBoundTitle4CompactCongressResidenceServiceTaxChecks':dict(us_compact_congress_service_tax_checks),
 'USSourceBoundTitle4ConditionalJudgmentAppropriationChecks':dict(us_judgment_appropriation_checks),
 'USSourceBoundTitle4TerritorialArchivesCompletionExpertCooperationChecks':dict(us_territorial_archives_checks),
 'USSourceBoundTitle4ArchivalCostProrationDistributionChecks':dict(us_archival_distribution_checks),
 'USSourceBoundTitle4ArchivalCostClosingPeriods':us_archival_cost_periods,
 'USSourceBoundTitle3CertificateDeliveryWeekdayWrittenEvidenceChecks':dict(us_certificate_transmission_checks),
 'USSourceBoundTitle3DebateLimitsWithdrawalCompoundReferenceChecks':dict(us_debate_limits_checks),
 'USSourceBoundTitle3JointSessionSeatingRecessRelativeCalendarChecks':us_joint_session_recess_checks,
 'USSourceBoundTitle3ActingSuccessionCabinetEligibilityChecks':dict(us_acting_succession_checks),
 'USSourceBoundTitle3TermSalaryAllowanceTravelChecks':dict(us_term_compensation_travel_checks),
 'USSourceBoundTitle3VPSalaryRoundingFiscalCalendarCapChecks':dict(us_vp_salary_adjustment_checks),
 'USSourceBoundTitle4RetirementIncomeResidencePlanUniformServiceSavingsChecks':dict(us_retirement_income_checks),
 'USSourceBoundTitle3ElectoralCountQuorumSeparateChambersDenominatorChecks':dict(us_electoral_count_checks),
 'USSourceBoundTitle3ElectoralCountHeadingSeparators':us_electoral_count_heading_separators,
 'USSourceBoundTitle4DefinitionsEmployeeTaxHydroConditions':dict(us_definitions_employee_checks),
 'USSourceBoundTitle4DefinitionsEmployeePunctuation':dict(us_definitions_employee_punctuation),
 'USSourceBoundTitle4MobileSourcingProspectiveCorrectionChecks':dict(us_mobile_sourcing_checks),
 'USSourceBoundTitle4MobileSourcingHeadingSeparators':dict(us_mobile_sourcing_heading_separators),
 'USSourceBoundTitle4MobilePrimaryUseContractOptionalEvidenceChecks':dict(us_mobile_contract_checks),
 'USSourceBoundTitle4MobileContractHeadingSeparators':dict(us_mobile_contract_separators),
 'USSourceBoundTitle4MobileDatabaseQuarterNonInferenceChecks':dict(us_mobile_database_checks),
 'USSourceBoundTitle4MobileDatabaseHeadingSeparators':dict(us_mobile_database_separators),
 'USSourceBoundTitle4MobileZipDiligenceLaterExpiryChecks':dict(us_mobile_zip_checks),
 'USSourceBoundTitle4MobileZipHeadingSeparators':us_mobile_zip_separators,
 'USSourceBoundTitle4MobileScopeExceptionsReferenceDateChecks':dict(us_mobile_scope_checks),
 'USSourceBoundTitle4MobileScopeNonlexicalReferences':us_mobile_scope_nonlexical,
 'USSourceBoundTitle4MobileDefinitionsExclusionsFixedDateChecks':dict(us_mobile_definitions_checks),
 'USSourceBoundTitle4MobileDefinitionsNonlexicalReferences':us_mobile_definitions_nonlexical,
 'USSourceBoundTitle3ElectionDefinitionsSeverabilityChecks':dict(us_election_definitions_checks),
 'USSourceBoundTitle3PresidentialStaffConsultantAuditSpouseChecks':dict(us_presidential_staff_checks),
 'USSourceBoundTitle3PresidentialStaffNonlexicalReferences':us_presidential_staff_nonlexical,
 'USSourceBoundTitle3EightSourceFiscalPropertyPersonnelDelegationChecks':dict(us_eight_short_checks),
 'USSourceBoundTitle3EightSourceCitationPeriods':dict(us_eight_short_periods),
 'USSourceBoundTitle3DelegationProcedureConfidentialityCommencementChecks':dict(us_t3_employment_procedure_checks),
 'USSourceBoundTitle3DelegationProcedureNonlexicalLeaves':us_procedure_nonlexical,
 'USSourceBoundTitle3EmploymentDefinitionsApplicableLawsAntiReprisalChecks':dict(us_employment_scope_checks),
 'USSourceBoundTitle3EmploymentDefinitionsHeadingTails':us_employment_scope_nonlexical,
 'USSourceBoundTitle3PersonnelReportBandsDetailDaysGroupingChecks':dict(us_personnel_report113_checks),
 'USSourceBoundTitle3LaborPolygraphExceptionsRegulationsEarlierDateChecks':dict(us_labor_polygraph_checks),
 'USSourceBoundTitle3LaborPolygraphNonlexicalLeaves':us_labor_polygraph_nonlexical,
 'USSourceBoundTitle3RemediesExceptionsAgenciesMixedCasesReviewChecks':dict(us_remedies_agencies_checks),
 'USSourceBoundTitle3RemediesAgenciesNonlexicalLeaves':us_remedies_agencies_nonlexical,
 'USSourceBoundTitle3VPDomesticAdministrationPersonnelConsultantsFundsChecks':dict(us_vp_domestic_admin_checks),
 'USSourceBoundTitle3VPDomesticAdministrationCitationPeriods':us_vp_domestic_admin_nonlexical,
 'USSourceBoundTitle3WARNTransitionVeteransEligibilityRuleAlternativesChecks':dict(us_warn_veterans_checks),
 'USSourceBoundTitle3WARNVeteransNonlexicalLeaves':us_warn_veterans_nonlexical,
 'USSourceBoundTitle3CivilRightsRemediesCoverageRegulationAuthorityChecks':dict(us_civil_rights411_checks),
 'USSourceBoundTitle3CivilRightsNonlexicalLeaves':us_civil_rights411_nonlexical,
 'USSourceBoundTitle3FamilyMedicalLeaveEligibilityOptionsRuleDutiesChecks':dict(us_family_leave412_checks),
 'USSourceBoundTitle3FamilyMedicalLeavePreservedReferences':us_family_leave412_preserved,
 'USSourceBoundTitle3AccessibilityOccupationalSafetyLaborRelationsChecks':dict(us_access_safety_labor_checks),
 'USSourceBoundTitle3AccessibilitySafetyLaborNonlexicalLeaves':us_access_safety_labor_nonlexical,
 'USSourceBoundTitle13EightShortCensusAuthorityScopeChecks':dict(us_title13_eight_short_checks),
 'USSourceBoundTitle13ContractSamplingCottonDutyScopeChecks':dict(us_title13_contract_sampling_cotton_checks),
 'USSourceBoundTitle13CensusTimingEvidenceAgencyChecks':dict(us_title13_census_timing_evidence_agency_checks),
 'USSourceBoundTitle13CottonSavingsDelegationPenaltyChecks':dict(us_title13_cotton_savings_delegation_penalty_checks),
 'USSourceBoundTitle13LeasePayDisclosurePopulationChecks':dict(us_title13_lease_pay_disclosure_population_checks),
 'USSourceBoundTitle13TransportResponseMentalStateChecks':dict(us_title13_transport_response_mental_state_checks),
 'USSourceBoundTitle13WorkforceExchangeConfidentialityChecks':dict(us_title13_workforce_exchange_confidentiality_checks),
 'USSourceBoundTitle13CopiesExportPenaltiesAddressChecks':dict(us_title13_copies_export_penalties_address_checks),
 'USSourceBoundTitle13FinancialEmploymentChecks':dict(us_title13_financial_employment_checks),
 'USSourceBoundTitle13ExportPenaltyTradeChecks':dict(us_title13_export_penalty_trade_checks),
 'USSourceBoundTitle13CensusCalendarChecks':dict(us_title13_census_calendar_checks),
 'GermanSourceBoundEightDecreeDelegationChecks':dict(german_eight_decree_delegation_checks),
 'GermanSourceBoundEightPublicInstrumentChecks':dict(german_eight_public_instrument_checks),
 'GermanSourceBoundSixteenDesignationChecks':dict(german_sixteen_designation_checks),
 'GermanSourceBoundEditorialVersionStatusNotices':dict(german_editorial_status_notice_checks),
 'GermanSourceBoundTwentyFourShortScopeChecks':dict(german_twenty_four_short_scope_checks),
 'GermanSourceBoundTwentyFourRateReciprocityScopeChecks':dict(german_twenty_four_rate_reciprocity_checks),
 'GermanSourceBoundTwentyFourFactorProtectionChecks':dict(german_twenty_four_factor_protection_checks),
 'GermanSourceBoundTwentyFourMaintenanceLiabilityChecks':dict(german_twenty_four_maintenance_liability_checks),
 'GermanSourceBoundTwentyFourTradeAuthorityChecks':dict(german_twenty_four_trade_authority_checks),
 'GermanSourceBoundTwentyFourAuthorityCoinsChecks':dict(german_twenty_four_authority_coins_checks),
 'GermanSourceBoundTwentyFourRelocationInsuranceChecks':dict(german_twenty_four_relocation_insurance_checks),
 'GermanSourceBoundTwentyFourFiscalBoundaryChecks':dict(german_twenty_four_fiscal_boundary_checks),
 'GermanSourceBoundTwentyFourPensionConventionsChecks':dict(german_twenty_four_pension_conventions_checks),
 'GermanSourceBoundTwentyFourMarksSocialChecks':dict(german_twenty_four_marks_social_checks),
 'GermanSourceBoundTwentyFourRatesReciprocityChecks':dict(german_twenty_four_rates_reciprocity_checks),
 'GermanSourceBoundTwentyFourProofAuthorityChecks':dict(german_twenty_four_proof_authority_checks),
 'GermanSourceBoundTwentyFourApprovalTransitionChecks':dict(german_twenty_four_approval_transition_checks),
 'GermanSourceBoundTwentyFourMaintenanceTransitionChecks':dict(german_twenty_four_maintenance_transition_checks),
 'GermanSourceBoundTwentyFourHistoricalApprovalChecks':dict(german_twenty_four_historical_approval_checks),
 'GermanSourceBoundTwentyFourFactorsLeviesAuthorityChecks':dict(german_twenty_four_factors_levies_authority_checks),
 'GermanSourceBoundTwentyFourContributionsScopeChecks':dict(german_twenty_four_contributions_scope_checks),'GermanSourceBoundTwentyFourCompetenceReciprocityStatusScopeChecks':dict(german_twenty_four_competence_reciprocity_status_scope_checks),'GermanSourceBoundTwentyFourJurisdictionConditionsAppointmentsScopeChecks':dict(german_twenty_four_jurisdiction_conditions_appointments_scope_checks),'GermanSourceBoundTwentyFourTrainingTreatiesFinancialScopeChecks':dict(german_twenty_four_training_treaties_financial_scope_checks),'GermanSourceBoundTwentyFourFinancialTemporalScopeChecks':dict(german_twenty_four_financial_temporal_scope_checks),'GermanSourceBoundTwentyFourIncomePortfolioCompensationScopeChecks':dict(german_twenty_four_income_portfolio_compensation_scope_checks),'GermanSourceBoundTwentyFourAdministrationTransitionScopeChecks':dict(german_twenty_four_administration_transition_scope_checks),'GermanSourceBoundTwentyFourMarksDelegationScopeChecks':dict(german_twenty_four_marks_delegation_scope_checks),'GermanSourceBoundTwentyFourConditionsContinuityScopeChecks':dict(german_twenty_four_conditions_continuity_scope_checks),'GermanSourceBoundTwentyFourTreasuryProcedureScopeChecks':dict(german_twenty_four_treasury_procedure_scope_checks),'GermanSourceBoundTwentyFourReciprocityScopeChecks':dict(german_twenty_four_reciprocity_scope_checks),'GermanSourceBoundTwentyFourPublicationDesignationScopeChecks':dict(german_twenty_four_publication_designation_scope_checks),
 'German1987DistinctPublicationRelationshipChecks':dict(german_1987_publication_relationship_checks),'GermanCoinDistinctPublicationRelationshipChecks':dict(german_coin_publication_relationship_checks),
 'USTitle13V12SectionsWithRawProjectionVerification':sum(p.get('sourceCodeTitle')==13 for p in manifest['documents'])//8,
 'USOwnSourceTitleAttributionChecks':sum('sourceCodeTitle' in p for p in manifest['documents']),
 'nonCanonicalUSOwnTitle13PlaceholderCandidates':len(load('sources/incremental-source-inventory-us-title13-pl119-154.json')['excludedOwnCandidatesNotCanonicalBodyPages']),
 'USTitle4V2SectionsWithRawProjectionVerification':sum(p.get('sourceCodeTitle')==4 for p in manifest['documents'])//8,
 'USSourceBoundTitle3Section5HeadingPunctuationChecks':us_title3_heading_punctuation_checks,
 'USSourceBoundTitle3Section5ReferenceChecks':us_title3_section5_reference_checks,
 'USSourceBoundTitle3CertificationRuleChecks':dict(us_certification_checks),
 'htmlPages':len(htmlfiles),'localLinksChecked':links,'sitemapUrls':len(sitemap),
 'queueDocuments':len(queue['documents']),'queueTranslations':queue['targetTranslations'],
 'sourceNoBodyDocuments':len(no_body),'blockedSourceNoBodyTranslations':len(no_body)*8,
 'nonCanonicalUSOwnRepealedPlaceholderCandidates':len(noncanonical_us_empty),
 'blockedNonCanonicalUSPlaceholderTranslationCandidates':len(noncanonical_us_empty)*8,
 'semanticExclusionReviewHoldDocuments':len(held_ids),'blockedSemanticExclusionReviewTranslations':len(held_ids)*8,
 'unchangedV1SemanticSourcesCleared':len(cleared_v1),
 'queuedLegacyReview':sum(x['status']=='needs_legacy_source_review' for x in queue['documents']),
 'sourceBytes':total,'maximumFileBytes':max(p.stat().st_size for p in files),
 'writeRoot':str(ROOT),'ownedOutputPathsOnly':True,
 'checks':['source-leaf coverage','escaped translation text','exact source structure and attributes','numeric reference multiset','source metadata dates and revision','language normalization','no identical untranslated non-numeric leaves','self canonical','8 peer-language links and original','all local links','sitemap coverage','GA4/GTM/noscript/Cloudflare/AdSense','shared banner loader','local host CSP guard before external scripts','machine-unreviewed model provenance'],
 'notVerified':['independent human legal review','browser rendering','actual ad delivery','search indexing']}
assert not list(ROOT.rglob('.i18n-*.tmp')),'Atomic output write still in progress'
assert snapshot(ROOT)==generation_start,'Source/body/HTML/control/script bytes or file set changed during validation'
report['generatedOutputCoherence']=snapshot_summary(generation_start)
report_path=ROOT/'validation.json';assert report_path.resolve().is_relative_to(ROOT)
other_files=[p for p in files if p!=report_path]
other_bytes=sum(p.stat().st_size for p in other_files)
other_max=max((p.stat().st_size for p in other_files),default=0)
for attempt in range(10):
 payload=(json.dumps(report,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
 actual_total=other_bytes+len(payload);actual_max=max(other_max,len(payload))
 if report['sourceBytes']==actual_total and report['maximumFileBytes']==actual_max:break
 report['sourceBytes']=actual_total;report['maximumFileBytes']=actual_max
else:raise AssertionError('Validation report byte count did not stabilize')
assert report['sourceBytes']<700_000_000 and report['maximumFileBytes']<95_000_000
report_path.write_bytes(payload)
assert sum(p.stat().st_size for p in other_files)+report_path.stat().st_size==report['sourceBytes']
print(json.dumps(report,ensure_ascii=False))
