"""Capture immutable published source data; never read another repo's worktree files."""
import datetime, email.utils, hashlib, html, json, pathlib, re, subprocess, time, urllib.error, urllib.request
from german_semantic_layout import validate_semantic_layout,xml_source_tree

WORKSPACE = pathlib.Path(r'C:\Users\needl\Desktop\게임공장')
ROOT = WORKSPACE / 'world-law-i18n-01'
assert pathlib.Path(__file__).resolve().parent.parent == ROOT
RTK = r'C:\Users\needl\Documents\Codex\tools\rtk\v1.0.1\rtk.exe'
PINS = {
 'world-law-portal': '257c695dc2b9d6eb775225fd38ac2e22c619c2e0',
 'world-law-jp-01': '36f9a13ea6851e0257927a488a532bf178dd2d29',
 'world-law-jp-02': '48e69913b81647417b84eb4a66688770871eab7c',
 'world-law-jp-03': '99dd6312f94f14296c4f3399c6226b494e450446',
 'world-law-jp-04': 'ce617d20ab4733ef7b2d9e70d88b438d1bbaf2e8',
}
LANGS = ['ko', 'en', 'ja', 'zh', 'es', 'de', 'fr', 'ru', 'pt']
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
sha = lambda b: hashlib.sha256(b).hexdigest()

def source_get(request):
 errors=[]
 for attempt in range(1,5):
  try:
   with urllib.request.urlopen(request,timeout=90) as response:return response.read(),response.status,errors
  except urllib.error.HTTPError as error:
   retry=error.headers.get('Retry-After');delay=min(2**(attempt-1),4)
   if retry:
    try:delay=max(delay,float(retry))
    except ValueError:
     try:
      retry_at=email.utils.parsedate_to_datetime(retry)
      if retry_at.tzinfo is None:retry_at=retry_at.replace(tzinfo=datetime.timezone.utc)
      delay=max(delay,(retry_at-datetime.datetime.now(datetime.timezone.utc)).total_seconds())
     except (ValueError,TypeError,OverflowError):pass
   record={'url':request.full_url,'httpStatus':error.code,'attempt':attempt,'retryAfter':retry,'plannedDelaySeconds':delay,'observedAt':now()}
   errors.append(record)
   evidence=WORKSPACE/'.tools/world-law-i18n-source-http-errors.jsonl'
   assert evidence.resolve().parent==WORKSPACE/'.tools' and evidence.name.startswith('world-law-i18n-')
   with evidence.open('a',encoding='utf-8') as stream:stream.write(json.dumps(record,ensure_ascii=False)+'\n')
   if error.code not in {429,500,502,503,504} or attempt==4 or delay>60:raise RuntimeError(json.dumps({'status':'source-readback-failed-or-deferred','errors':errors})) from error
   while delay>0:pause=min(delay,15);time.sleep(pause);delay-=pause
def write(rel, value):
 p = ROOT / rel
 assert p.resolve().is_relative_to(ROOT)
 p.parent.mkdir(parents=True, exist_ok=True)
 if rel=='translation-queue.json' and p.exists():
  previous_queue=json.loads(p.read_bytes())
  for retained_field in ('pendingPublishedCatalogIntakes','lastIncrementalSourceIntakeAt'):
   if retained_field in previous_queue:value[retained_field]=previous_queue[retained_field]
 p.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def show(repo, path, pin=None):
 assert repo in PINS
 commit=pin or PINS[repo];assert re.fullmatch(r'[a-f0-9]{40}',commit)
 return subprocess.check_output([RTK,'bypass','git','show',commit+':'+path], cwd=WORKSPACE/repo)
documents = {}
for name in ['catalog.json', 'additions-catalog.json']:
 for d in json.loads(show('world-law-portal',name))['documents']:
  if d.get('repository') and d['repository'] != 'world-law-portal': continue
  documents[d['id']] = (d, 'world-law-portal')
for repo in list(PINS)[1:]:
 for d in json.loads(show(repo,'document-manifest.json'))['documents']:
  documents[d['id']] = (d, repo)
queue = []
for id, (d, repo) in documents.items():
 lang = d.get('documentLanguage','').replace('_','-').split('-')[0].lower()
 assert lang
 targets = [x for x in LANGS if x != lang][:8]
 assert len(targets)==8 and lang not in targets
 queue.append({'sourceId':id,'title':d['title'],'sourceRepository':repo,
 'sourcePublishedCommit':PINS[repo], 'sourceLanguage':lang,
 'originalCanonicalUrl':d.get('canonicalUrl',f"https://nanalab.kr/{repo}/{d['html']}"),
 'revisionIdentifier':d.get('revisionIdentifier'), 'effectiveDate':d.get('effectiveDate'),
 'targetLanguages':targets, 'status':'pending', 'completedLanguages':[],
 'sourceRightsReview':'required-before-translation'})
legacy_inventory=json.loads((WORKSPACE/'.tools/world-law-jp-20261213-base400-translation-inventory.json').read_text(encoding='utf-8'))
assert legacy_inventory['sourcePublishedCommit']==PINS['world-law-portal']
for legacy in legacy_inventory['documents']:
 id=pathlib.PurePosixPath(legacy['path']).stem
 assert id not in documents
 queue.append({'sourceId':id,'title':None,'titlePendingSourceReview':True,
 'sourceRepository':'world-law-portal','sourcePublishedCommit':PINS['world-law-portal'],
 'sourceGitBlob':legacy['gitBlob'],'sourceHtml':legacy['path'],'sourceLanguage':'ja',
 'sourceLanguageEvidence':'Parent fixed-SHA inventory of Japanese original article pages; recheck article lang before translating.',
 'originalCanonicalUrl':legacy['canonicalUrl'],'revisionIdentifier':None,'effectiveDate':None,
 'targetLanguages':[x for x in LANGS if x!='ja'],'status':'needs_legacy_source_review',
 'completedLanguages':[],'sourceRightsReview':'required-before-translation',
 'sourceStructureReview':'Flat source text/table-tabs may lack leaf structure; not translated until verified.'})
root_inventory=json.loads((WORKSPACE/'.tools/world-law-i18n-bootstrap/root-source-inventory.json').read_text(encoding='utf-8'))
korean_inventory=json.loads((WORKSPACE/'.tools/world-law-i18n-bootstrap/korean-source-inventory.json').read_text(encoding='utf-8'))
assert root_inventory['sourcePublishedCommit']==PINS['world-law-portal'] and root_inventory['articlePages']==2517
known={x['originalCanonicalUrl'] for x in queue}
for entry in root_inventory['documents']:
 if entry['originalCanonicalUrl'] in known:continue
 assert entry['sourceLanguage']
 queue.append(entry|{'targetLanguages':[x for x in LANGS if x!=entry['sourceLanguage']][:8],
 'revisionIdentifier':None,'effectiveDate':None,'completedLanguages':[],
 'sourceRightsReview':'required-before-translation',
 'sourceStructureReview':'Retained article text, omissions, original legal wording and editorial additions require per-document review.'})
 known.add(entry['originalCanonicalUrl'])
for entry in korean_inventory['documents']:
 assert entry['originalCanonicalUrl'] not in known
 queue.append(entry|{'revisionIdentifier':None,'effectiveDate':None})
 known.add(entry['originalCanonicalUrl'])
pins=PINS|{r['repository']:r['sourcePublishedCommit'] for r in korean_inventory['repositories']}
assert len(queue)==15152 and len(known)==len(queue)
incremental_snapshots=[]
for incremental_path in sorted((ROOT/'sources').glob('incremental-source-inventory-*.json')):
 incremental=json.loads(incremental_path.read_text(encoding='utf-8'))
 assert incremental['oldSourcePinsPreserved'] and incremental['exactPagesBuild']['status']=='built'
 assert incremental['sourcePublishedCommit']==incremental['exactPagesBuild']['commit']
 assert len(incremental['documents'])==incremental['newCanonicalRoutes']
 for entry in incremental['documents']:
  assert entry['originalCanonicalUrl'] not in known
  queue.append(entry);known.add(entry['originalCanonicalUrl'])
 incremental_snapshots.append({k:v for k,v in incremental.items() if k!='documents'})
# Keep previously committed completed translations visible while new sources are ingested.
# New draft mappings are not counted here; the build/independent validator must complete them.
review_holds=json.loads((ROOT/'source-review-holds.json').read_text(encoding='utf-8'))
held_ids=set(review_holds['holdSourceIds'])
cleared_v1={entry['sourceId']:entry for entry in review_holds.get('clearedV1Documents',[])}
assert not held_ids&set(cleared_v1)
assert len(held_ids)==review_holds['holdSourceDocuments']
assert sha((ROOT/review_holds['snapshot']).read_bytes())==review_holds['snapshotSha256']
assert held_ids.issubset({entry['sourceId'] for entry in queue})
committed_completion={};committed_total=0
if (ROOT/'.git').exists():
 previous=subprocess.run([RTK,'bypass','git','show','HEAD:batch-manifest.json'],cwd=ROOT,capture_output=True)
 if previous.returncode==0:
  previous_manifest=json.loads(previous.stdout)
  for translated in previous_manifest['documents']:
   committed_completion.setdefault(translated['sourceId'],[]).append(translated)
  committed_total=len(previous_manifest['documents'])
for entry in queue:
 completed=committed_completion.get(entry['sourceId'],[])
 if entry['sourceId'] in cleared_v1:
  clearance=cleared_v1[entry['sourceId']]
  assert entry['sourcePublishedCommit']==clearance['sourcePublishedCommit']
  entry['semanticExclusionV1Clearance']=clearance
  entry['sourceStructureReview']='Preformatted nodes independently cleared as retained prose/list/plain-text forms; raw XML/tree/leaf/omission checks and actual translation remain required.'
 if entry['sourceId'] in held_ids:
  assert not completed and not (entry.get('sourceOnlyHeadingOrDeletionMarkers') or entry.get('sourceHasNoRetainedStatutoryBody') or entry.get('retainedStatutoryBodyNonWhitespaceCharacters')==0)
  entry.update(status='pending-semantic-exclusion-review',completedLanguages=[],semanticExclusionReviewHold=True,semanticExclusionReviewSnapshot=review_holds['snapshot'])
  entry['sourceStructureReview']=review_holds['reason']
  continue
 if (entry.get('sourceOnlyHeadingOrDeletionMarkers') or entry.get('sourceHasNoRetainedStatutoryBody') or entry.get('retainedStatutoryBodyNonWhitespaceCharacters')==0):
  assert not completed,'A no-body source cannot be counted as eight complete translations'
  entry['status']='pending-source-no-body';entry['completedLanguages']=[]
  continue
 if len(completed)==8:
  entry['completedLanguages']=[p['targetLanguage'] for p in completed]
  entry['status']='complete-8-languages'
  policy=completed[0]['sourceReuseReview']['policy']
  entry['sourceRightsReview']={'PDL1.0':'official-wording-Article13-and-PDL1.0-verified','OGL-3.0':'official-wording-OGL-3.0-verified','UrhG-5-1':'official-wording-UrhG-5-1-verified','US-government-legislative-text-17USC105':'own-federal-statutory-wording-17USC105-verified'}[policy]
write('sources/route-inventory-root.json',root_inventory)
write('sources/route-inventory-korean.json',korean_inventory)
write('translation-queue.json',{'schemaVersion':1,'snapshotAt':now(), 'publishedPins':pins,
 'additionalPublishedSourceSnapshots':incremental_snapshots,
 'totalSourceDocuments':len(queue),'targetTranslations':len(queue)*8,
 'completedTranslations':committed_total,'sourceInventoryComplete':False,
 'sourceNoBodyDocuments':[entry['sourceId'] for entry in queue if (entry.get('sourceOnlyHeadingOrDeletionMarkers') or entry.get('sourceHasNoRetainedStatutoryBody') or entry.get('retainedStatutoryBodyNonWhitespaceCharacters')==0)],
 'blockedSourceNoBodyTranslations':8*sum(bool((entry.get('sourceOnlyHeadingOrDeletionMarkers') or entry.get('sourceHasNoRetainedStatutoryBody') or entry.get('retainedStatutoryBodyNonWhitespaceCharacters')==0)) for entry in queue),
 'semanticExclusionReviewHoldDocuments':review_holds['holdSourceIds'],
 'blockedSemanticExclusionReviewTranslations':8*len(held_ids),
 'semanticExclusionReviewSnapshot':review_holds['snapshot'],
 'clearedV1SemanticReviewDocuments':list(cleared_v1),
 'enumeratedCanonicalRoutes':len(queue),
 'routeInventoryStatus':'All original article routes enumerated for the listed immutable root and Japanese pins; Korean routes verified against immutable publication/sitemap and current built commits without cloning. Per-document source and reuse review remains pending. No global repository-discovery guarantee.',
 'scope':'Published original canonical routes at the listed fixed pins, pending complete source/rights/structure review. New publications require a separate verified snapshot.',
 'documents':queue})
receipts=[]
registered_pins={(repo,pin) for repo,pin in PINS.items()}|{(item['repository'],item['sourcePublishedCommit']) for item in incremental_snapshots}
selected_manifest_cache={}
for mapping_path in sorted((ROOT/'translations').glob('*.json')):
 mapping=json.loads(mapping_path.read_text(encoding='utf-8'))
 assert mapping['sourceId'] not in held_ids,'Source held pending semantic exclusion review; wait for a cleared snapshot'
 if mapping.get('sourceAdapter') in {'uslm-section-text-v1','uslm-section-text-v2-omitted-xhtml','uslm-section-text-v12-title13'}:
  from us_registered_sections import verify as verify_us, case as us_case
  from us_section_projection import POLICY as US_POLICY
  capture=json.loads((ROOT/('sources/'+mapping['sourceId']+'.json')).read_bytes());d=capture['document']
  configuration=us_case(d,capture['sourcePublishedCommit']);US_PIN=configuration['pin'];assert mapping['sourceAdapter']==d['sourceAdapter']==configuration['adapter']
  assert mapping['sourceRepository']==capture['sourceRepository']==configuration.get('sourceRepository','world-law-us') and mapping['sourcePublishedCommit']==capture['sourcePublishedCommit']==US_PIN
  assert (configuration.get('sourceRepository','world-law-us'),US_PIN) in registered_pins
  original_raw=subprocess.check_output([RTK,'bypass','git','show',US_PIN+':'+d['localPath']],cwd=WORKSPACE/configuration.get('sourceRepository','world-law-us'));assert sha(original_raw)==capture['sourceHtmlSha256']
  private=(WORKSPACE/capture['adapterVerification']['privateXmlEvidence']).resolve();assert private==WORKSPACE/'.tools'/configuration['privateDirectory']/configuration['xmlFile']
  leaves,verification=verify_us(private.read_bytes(),d,US_PIN,capture['originalSourceProjectionHtml']);assert leaves==capture['leaves']
  assert all(capture['adapterVerification'][k]==v for k,v in verification.items())
  policy=json.loads((ROOT/capture['translationSourceReuseReview']['policyEvidence']).read_bytes());assert policy['policy']==US_POLICY and policy['retainedStatutoryBodyOnlyApproved'] and all(x['status']==200 for x in policy['references'])
  assert set(mapping['translations'])==set(x for x in LANGS if x!='en')
  receipts.append(capture['sourceLiveVerification']);continue
 if mapping.get('sourceAdapter') in {'de-xml-text-structure-v1','de-xml-text-structure-v2','de-xml-text-structure-v3-official-announcement'}:
  capture=json.loads((ROOT/('sources/'+mapping['sourceId']+'.json')).read_text(encoding='utf-8'))
  assert mapping['sourceRepository']==capture['sourceRepository'] and capture['sourceRepository'] in {'world-law-de','world-law-de-02','world-law-de-03'}
  assert mapping['sourcePublishedCommit']==capture['sourcePublishedCommit']
  assert (capture['sourceRepository'],capture['sourcePublishedCommit']) in registered_pins
  d=capture['document'];assert d['documentLanguage']=='de' and d['sourceAdapter']==mapping['sourceAdapter']
  original_raw=subprocess.check_output([RTK,'bypass','git','show',capture['sourcePublishedCommit']+':'+d['localPath']],cwd=WORKSPACE/capture['sourceRepository'])
  assert sha(original_raw)==capture['sourceHtmlSha256']
  assert d['sourceReuseReview']['policy']=='UrhG-5-1' and capture['translationSourceReuseReview']['sourceSha256']==d['sourceSha256']
  verification=capture['adapterVerification'];assert verification['allRetainedLeavesCovered'] and verification['sourceNodesParentsAttributesAndOmissionPartitionVerified'] and verification['rawXmlPublished'] is False
  xml_path=(WORKSPACE/verification['privateXmlEvidence']).resolve();assert xml_path.is_relative_to(WORKSPACE/'.tools') and xml_path.parts[len(WORKSPACE.parts)+1].startswith('world-law-i18n-')
  assert sha(xml_path.read_bytes())==d['sourceSha256']
  if d['sourceAdapter']=='de-xml-text-structure-v2':
   assert validate_semantic_layout(xml_source_tree(xml_path.read_bytes()),d,capture.get('sourceSemanticLayoutReviewPublication'))==verification['semanticLayoutReview']
  if d['sourceAdapter']=='de-xml-text-structure-v3-official-announcement':
   from german_announcement_recovery import verify as verify_announcement_recovery
   registered=next(entry for entry in queue if entry['sourceId']==mapping['sourceId'])
   assert verify_announcement_recovery(xml_source_tree(xml_path.read_bytes()),d,registered,capture['sourcePublishedCommit'],ROOT)==verification['officialAnnouncementRecoveryReview']
  policy_path=(ROOT/capture['translationSourceReuseReview']['policyEvidence']).resolve();assert policy_path.is_relative_to(ROOT/'sources')
  policy=json.loads(policy_path.read_text(encoding='utf-8'));assert policy['policy']=='UrhG-5-1' and all(r['httpStatus']==200 for r in policy['references'])
  assert set(mapping['translations'])==set(x for x in LANGS if x!='de')
  assert set(mapping.get('omissionTranslations',{}))==set(mapping['translations']) if d['omissions'] else True
  receipts.append(capture['sourceLiveVerification'])
  continue
 if mapping.get('sourceAdapter')=='flat-source-page-v1':
  capture=json.loads((ROOT/('sources/'+mapping['sourceId']+'.json')).read_text(encoding='utf-8'))
  assert mapping['sourceRepository']==capture['sourceRepository']=='world-law-portal'
  assert mapping['sourcePublishedCommit']==capture['sourcePublishedCommit']==PINS['world-law-portal']
  d=capture['document'];assert d['documentLanguage']=='en' and d['sourceAdapter']=='flat-source-page-v1'
  assert sha(show('world-law-portal',d['html']))==capture['sourceHtmlSha256']==d['htmlSha256']
  assert d['sourceReuseReview']['policy']=='OGL-3.0' and capture['adapterVerification']['allTextLinesCovered']
  policy_file=ROOT/d['sourceReuseReview']['policyEvidence'];assert policy_file.resolve().is_relative_to(ROOT/'sources')
  policy=json.loads(policy_file.read_text(encoding='utf-8'))
  assert policy['commercialUsePermitted'] and policy['adaptationPermitted'] and policy['officialHttpStatus']==200
  assert set(mapping['translations'])==set(x for x in LANGS if x!='en')
  receipts.append(capture['sourceLiveVerification'])
  continue
 repo=mapping['sourceRepository'];selected_pin=mapping['sourcePublishedCommit']
 assert (repo,selected_pin) in registered_pins,'Source pin must have immutable published evidence before translation'
 if selected_pin==PINS[repo]:
  d, original_repo=documents[mapping['sourceId']];assert original_repo==repo
 else:
  key=(repo,selected_pin)
  if key not in selected_manifest_cache:
   selected_manifest_cache[key]={item['id']:item for item in json.loads(show(repo,'document-manifest.json',selected_pin))['documents']}
  d=selected_manifest_cache[key][mapping['sourceId']]
 assert d['translation'] is False and d['documentLanguage'].split('-')[0]=='ja'
 reuse_review=d.get('sourceReuseReview') or mapping.get('sourceReuseReview')
 assert reuse_review and reuse_review['policy']=='PDL1.0'
 assert reuse_review['sourceSha256']==d['sourceSha256']
 if mapping.get('sourceOfficialLawType'):assert mapping['sourceOfficialLawType']==d['officialLawType']
 if mapping.get('sourceDocumentNature'):assert mapping['sourceDocumentNature']==reuse_review['documentNature']
 assert reuse_review['documentNature'] in {'official-ministerial-ordinance','official-cabinet-order','official-rule'}
 if reuse_review['documentNature']=='official-cabinet-order':
  assert d['officialLawType']=='CabinetOrder' and '第十三条第一号' in d['rights']
  assert d['rightsUrl']=='https://laws.e-gov.go.jp/law/345AC0000000048'
 if reuse_review['documentNature']=='official-rule':
  assert d['officialLawType']=='Rule' and d['documentNature']=='official-rule'
  assert '第十三条第一号' in d['rights'] and d['rightsUrl']=='https://laws.e-gov.go.jp/law/345AC0000000048'
 raw=show(repo,d['html'],selected_pin); text=raw.decode('utf-8')
 assert sha(raw)==d['htmlSha256']
 request=urllib.request.Request(d['canonicalUrl'],headers={'Accept-Encoding':'identity','User-Agent':'NaNaLawTranslationVerification/1.0'})
 live,status,source_read_errors=source_get(request)
 # Cloudflare inserts its own beacon immediately before </body>; retain its entity hash
 # and compare the complete origin-equivalent page after removing only that known script.
 live_normalized=re.sub(rb'<script type="module" src="https://static\.cloudflareinsights\.com/beacon\.min\.js/[^"<>]+"[^>]*data-cf-beacon=[\'\"][^<>]*></script>\n?(?=</body>)',b'',live)
 assert status==200 and sha(live_normalized)==sha(raw), (d['id'],sha(live),sha(raw))
 article=re.search(r'<article\b[^>]*>.*?</article>',text,re.S).group()
 leaves=[{'id':int(i),'text':html.unescape(t)} for i,t in re.findall(r'<span data-jl="(\d+)">(.*?)</span>',article,re.S)]
 assert len(leaves)==d['structuredRendering']['retainedLeafCount']
 if d['omissions']:
  assert set(mapping.get('omissionTranslations',{}))==set(mapping['translations']), 'Each source omission requires target-language notices'
  assert article.count('class="jp-omission"')==len(d['omissions'])
 capture={'document':d,'sourceRepository':repo,'sourcePublishedCommit':selected_pin,
 'translationSourceReuseReview':reuse_review,
 'sourceHtmlSha256':sha(raw),'originalArticleHtml':article,'leaves':leaves,
 'sourceLiveVerification':{'url':d['canonicalUrl'],'httpStatus':status,'entitySha256':sha(live),'originEquivalentSha256':sha(live_normalized),'normalization':'Remove only Cloudflare edge-injected type=module beacon immediately before body end; no source content changes.','verifiedAt':now()}}
 if source_read_errors:capture['sourceLiveVerification']['readErrorsBeforeSuccess']=source_read_errors
 write('sources/'+d['id']+'.json',capture)
 receipts.append(capture['sourceLiveVerification'])
 if not (ROOT/'templates/publisher-head.html.txt').exists():
  head=re.search(r'<head>(.*?)</head>',text,re.S).group(1)
  scripts='\n'.join(re.findall(r'<script\b.*?</script>',head,re.S))
  assert scripts.index('data-nana-local-guard') < scripts.index('astra.js')
  for rel,body in [('templates/publisher-head.html.txt',scripts),
   ('templates/publisher-noscript.html.txt',re.search(r'<noscript\b.*?</noscript>',text,re.S).group()),
   ('templates/publisher-footer.html.txt',re.search(r'<script data-nana-publisher="cloudflare-fallback".*?</script>',text,re.S).group())]:
   (ROOT/rel).write_text(body,encoding='utf-8')
  for name in ['style.css','jp-structured.css']:(ROOT/name).write_bytes(show(repo,name))
write('sources/published-source-receipts.json',{'verifiedAt':now(),'sources':receipts})
write('sources/reuse-policy-source-receipts.json',json.loads((WORKSPACE/'.tools/world-law-jp-20261213-next-types-review/reuse-policy-source-receipts.json').read_text(encoding='utf-8')))
print(json.dumps({'queuedDocuments':len(queue),'queuedTranslations':len(queue)*8,'capturedSources':len(receipts),'writeRoot':str(ROOT)},ensure_ascii=False))
