"""Capture only a registered, published German source projection; raw XML stays in private owned evidence."""
import datetime,hashlib,html,io,json,pathlib,re,subprocess,sys,urllib.request,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from german_semantic_layout import validate_semantic_layout,xml_source_tree,VERSION as SEMANTIC_RENDERER
from german_announcement_recovery import verify as verify_announcement_recovery,VERSION as ANNOUNCEMENT_RENDERER
from http_origin_equivalence import origin_equivalent_html
W=pathlib.Path(r'C:\Users\needl\Desktop\게임공장');R=pathlib.Path(__file__).resolve().parent.parent
assert R==W/'world-law-i18n-01'
T=r'C:\Users\needl\Documents\Codex\tools\rtk\v1.0.1\rtk.exe';ID=sys.argv[1]
assert re.fullmatch(r'de-gii-[a-z0-9-]+',ID)
review_holds=json.loads((R/'source-review-holds.json').read_text(encoding='utf-8'))
if ID in review_holds['holdSourceIds']:
 raise SystemExit('pending-semantic-exclusion-review: wait for an explicitly cleared immutable processing snapshot')
matches=[]
for inventory_path in (R/'sources').glob('incremental-source-inventory-*.json'):
 candidate=json.loads(inventory_path.read_text(encoding='utf-8'))
 if candidate['repository'] in {'world-law-de','world-law-de-02','world-law-de-03'}:
  matches.extend((candidate,d) for d in candidate['documents'] if d['sourceId']==ID)
if len(sys.argv)>2:
 assert len(sys.argv)==4 and sys.argv[2]=='--candidate-inventory'
 candidate_path=pathlib.Path(sys.argv[3]).resolve()
 assert candidate_path.is_relative_to(W/'.tools') and candidate_path.parts[len(W.parts)+1].startswith('world-law-i18n-')
 candidate=json.loads(candidate_path.read_text(encoding='utf-8'))
 assert candidate['status']=='verified-published-v2-adapter-candidate' and candidate['sourceProjection']==SEMANTIC_RENDERER
 matches.extend((candidate,d) for d in candidate['documents'] if d['sourceId']==ID)
assert len(matches)==1,'Source must occur once in a registered completed publication snapshot'
inventory,entry=matches[0];PIN=entry['sourcePublishedCommit'];SOURCE_REPOSITORY=entry['sourceRepository']
assert SOURCE_REPOSITORY==inventory['repository'] and SOURCE_REPOSITORY in {'world-law-de','world-law-de-02','world-law-de-03'}
assert inventory['exactPagesBuild']['commit']==PIN and inventory['exactPagesBuild']['status']=='built'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
js=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':'))
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(path,obj):
 assert path.resolve().is_relative_to(R) or (path.resolve().is_relative_to(W/'.tools') and path.parts[len(W.parts)+1].startswith('world-law-i18n-'))
 path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def show(path):return subprocess.check_output([T,'bypass','git','show',PIN+':'+path],cwd=W/SOURCE_REPOSITORY)
doc=next(d for d in json.loads(show('content/documents.json'))['documents'] if d['id']==ID)
assert doc['documentLanguage']=='de' and doc['repository']==SOURCE_REPOSITORY
if doc.get('sourceOnlyHeadingOrDeletionMarkers') or entry.get('sourceOnlyHeadingOrDeletionMarkers') or doc.get('retainedStatutoryBodyNonWhitespaceCharacters')==0:
 raise SystemExit('pending-source-no-body: no substantive statutory body; do not create heading-only translation completions')
additional_kind_review=None
if doc['kind'] not in {'act','ordinance','official-notice','official-decree'}:
 if doc['kind']=='ordinance-annex' and ID=='de-gii-rheinlotso-20220802213018-ba7b1a71d7f7' and PIN=='4c0c8cc241ab31d12386f0fd852c2f922571cd06':
  assert doc['kind']=='ordinance-annex' and ID=='de-gii-rheinlotso-20220802213018-ba7b1a71d7f7' and PIN=='4c0c8cc241ab31d12386f0fd852c2f922571cd06'
  proof_path=(R/entry['ownedAdditionalKindAuthorityReviewPath']).resolve();assert proof_path.is_relative_to(R/'sources');proof_raw=proof_path.read_bytes();assert sha(proof_raw)==entry['ownedAdditionalKindAuthorityReviewSha256'];proof=json.loads(proof_raw)
  assert proof['sourceId']==ID and proof['sourcePublishedCommit']==PIN and proof['sourceSha256']==doc['sourceSha256'] and proof['officialDocumentKind']==doc['kind']
  assert proof['sourceReusePolicy']==doc['sourceReuseReview']['policy']=='UrhG-5-1' and proof['currentParentEditionEquivalenceCertified'] is False and proof['currentLegalForceCertified'] is False and proof['privateBylawsStandardsArtworkExternalFilesCleared'] is False
  relation=doc['parentSourceRelationship'];assert relation==doc['sourceLawTypeReview']['parentSourceRelationship'] and relation['parentSourceSha256']==proof['parentSourceSha256'] and relation['notice']==proof['scope']
  assert re.fullmatch(r'[a-z0-9_-]+',proof['parentSourceSlug'])
  authority_root=(W/entry['sourceRawXmlEvidenceRoot']).resolve();assert authority_root.is_relative_to(W/'.tools');authority_raw=(authority_root/proof['parentSourceSlug']/'source.xml').read_bytes();assert sha(authority_raw)==proof['parentSourceSha256']
  authority_tree=ET.fromstring(authority_raw);authority_nodes=[n for n in authority_tree.findall('norm') if proof['parentNormIdentifier'] in n.attrib.values()];assert len(authority_nodes)==1 and authority_nodes[0].findtext('metadaten/enbez')==proof['parentNormLabel']=='Art 1'
  authority_text=''.join(authority_nodes[0].find('textdaten/text').itertext()).strip();assert authority_text==proof['parentNormText'] and sha(authority_text)==proof['parentNormRawTextSha256'] and proof['exactAdoptionMarker'] in authority_text
  additional_kind_review={'proofPath':proof_path.relative_to(R).as_posix(),'proofSha256':sha(proof_raw),'sourceId':ID,'sourceSha256':doc['sourceSha256'],'parentSourceSha256':proof['parentSourceSha256'],'parentNormRawTextSha256':sha(authority_text),'officialAnnexAdoptionIndependentlyVerified':True,'currentParentEditionEquivalenceCertified':False,'currentLegalForceCertified':False,'privateMaterialsCleared':False}
 else:
  from german_additional_authority import verify as verify_additional_authority
  additional_kind_review=verify_additional_authority(R,W,doc,entry,PIN)
renderer=doc['structuredRendering']['renderer'];assert renderer in {'de-xml-text-structure-v1',SEMANTIC_RENDERER,ANNOUNCEMENT_RENDERER}
if len(sys.argv)>2:assert renderer==SEMANTIC_RENDERER
initial_publication=None
recovery_review=None
if renderer==ANNOUNCEMENT_RENDERER:
 assert PIN=='19af0520cd4e079ca1c9ce1e42eba78daa8caa20' and inventory['processingCorrectionOnly'] is True and entry['sourceProjection']==ANNOUNCEMENT_RENDERER and entry['renderingRevision']==doc['renderingRevision']
if renderer==SEMANTIC_RENDERER:
 if doc.get('renderingRevision'):
  assert entry['renderingRevision']==doc['renderingRevision'] and inventory['processingCorrectionOnly'] is True
  assert doc['renderingRevision']['previousDocumentId'] in review_holds['holdSourceIds']
  assert entry['semanticLayoutReviewSha256']==doc['renderingRevision']['reviewSha256']
 else:
  assert entry['sourceSemanticRenderingMode']=='initial-published-snapshot-not-rendering-correction' and entry['semanticLayoutReview']==doc['semanticLayoutReview']
  review_path=entry['semanticLayoutReviewPath'];assert review_path in {'content/semantic-layout-review-batch5.json','content/semantic-layout-review-batch6.json','content/semantic-layout-review-batch7.json','content/semantic-layout-review-batch8.json','content/semantic-layout-review-batch9.json','content/semantic-layout-review-batch10.json','content/semantic-layout-review-batch11.json','content/semantic-layout-review-batch12.json','content/semantic-layout-review-batch13.json','content/semantic-layout-review-batch14.json'}
  review_raw=show(review_path);assert sha(review_raw)==entry['semanticLayoutReviewSha256']
  local_path=entry.get('localSemanticLayoutReviewPath')
  if local_path is None:assert SOURCE_REPOSITORY=='world-law-de' and review_path=='content/semantic-layout-review-batch5.json';local_path='sources/semantic-layout-review-de-batch5.json'
  local_review=(R/local_path).resolve();assert local_review.is_relative_to(R/'sources') and local_review.read_bytes()==review_raw
  initial_publication={'mode':'initial-published-snapshot','sourcePublishedCommit':PIN,'sourceDocumentId':ID,'sourceReviewPath':review_path,'localEvidencePath':local_review.relative_to(R).as_posix(),'rawSha256':sha(review_raw)}
if doc['kind']=='official-decree':assert doc.get('sourceLawTypeReview'),'Official decree authority/self-identification review must be preserved'
assert doc['sourceReuseReview']['policy']=='UrhG-5-1' and doc['sourceReuseReview']['sourceSha256']==doc['sourceSha256']
raw=show(doc['localPath']);assert sha(raw)==entry['sourceHtmlSha256']
full_article=re.search(r'<article\b.*?</article>',raw.decode('utf-8'),re.S).group()
assert re.search(r'<article\b[^>]*\blang="de"',full_article)
fragment=re.search(r'(<div class="de-structured-source"[^>]*>.*)</article>',full_article,re.S).group(1)
assert sha(fragment)==doc['structuredRendering']['htmlSha256']
private=W/'.tools'/('world-law-i18n-de-source-'+ID);assert private.resolve().parent==W/'.tools' and private.name.startswith('world-law-i18n-')
source_root=(W/entry.get('sourceRawXmlEvidenceRoot',inventory.get('sourceRawXmlEvidenceRoot','.tools/world-law-de-20261213-batch1/sources'))).resolve()
if renderer==ANNOUNCEMENT_RENDERER:assert source_root==W/'.tools/world-law-i18n-de-announcement-v3-input/raw-sources'
else:assert source_root.is_relative_to(W/'.tools') and source_root.name=='sources' and source_root.parent.name.startswith('world-law-de-')
assert re.fullmatch(r'[a-z0-9_-]+',doc['sourceSlug'])
source_xml=(source_root/doc['sourceSlug']/'source.xml').read_bytes()
assert sha(source_xml)==doc['sourceSha256']
if renderer==ANNOUNCEMENT_RENDERER:recovery_review=verify_announcement_recovery(xml_source_tree(source_xml),doc,entry,PIN,R)
private.mkdir(exist_ok=True);xml_out=private/'source.xml';assert xml_out.resolve().is_relative_to(private)
if xml_out.exists():assert xml_out.read_bytes()==source_xml
else:xml_out.write_bytes(source_xml)
def xml_value(node):
 children=[]
 if node.text is not None:children.append(node.text)
 for child in node:
  children.append(xml_value(child))
  if child.tail is not None:children.append(child.tail)
 return {'tag':node.tag,'attr':dict(node.attrib),'children':children}
tree=xml_value(ET.fromstring(source_xml));assert sha(js(tree))==doc['structuredRendering']['sourceTreeSha256']
semantic_review=validate_semantic_layout(tree,doc,initial_publication) if renderer==SEMANTIC_RENDERER else None
allowed_omissions={'table','figure','external-file','formula','editorial-note','source-annotation','note-reference','editorial-navigation','editorial-version-note'}
omissions={x['position']:x for x in doc['omissions']};assert all(x['type'] in allowed_omissions for x in omissions.values())
nodes=[];leaves=[];all_leaves=[];omitted=[];ni=0
identifier_tags={'jurabk','amtabk','periodikum','zitstelle','ausfertigung-datum'}
def walk(value,position,parent=None,excluded=False,parent_tag=None,ancestors=()):
 global ni
 if isinstance(value,str):
  index=len(all_leaves);all_leaves.append(value)
  if not excluded:leaves.append({'id':index,'text':value,'sourceParentNode':parent,'sourceParentTag':parent_tag,'sourceInStatutoryContent':'Content' in ancestors,'role':'structural-whitespace' if not value.strip() else 'source-identifier' if parent_tag in identifier_tags else 'translatable-text'})
  return
 index=ni;ni+=1;node=value['tag']+':'+str(index);omit=position in omissions
 if omit and not excluded:
  evidence=omissions[position];assert evidence['sourceNode']==index and evidence['subtreeSha256']==sha(js(value));omitted.append(index)
 if not excluded and not omit:nodes.append((node,parent,value['attr']))
 for i,child in enumerate(value['children']):walk(child,position+'/children/'+str(i),node,excluded or omit,value['tag'],ancestors+(value['tag'],))
walk(tree,'/dokumente')
assert sha(js(all_leaves))==doc['structuredRendering']['sourceLeafSequenceSha256']
assert sha(js([x['text'] for x in leaves]))==doc['structuredRendering']['retainedLeafSequenceSha256']
assert sha(''.join(x['text'] for x in leaves))==doc['textSha256']
assert len(leaves)==doc['structuredRendering']['retainedLeafCount'] and len(omitted)==len(doc['omissions'])
body=''.join(x['text'] for x in leaves if x['sourceInStatutoryContent'] and not re.fullmatch(r'\s*\(?\s*(?:weggefallen|aufgehoben|gestrichen)\s*\)?\s*',x['text'],re.I))
assert len(re.findall(r'[A-Za-zÄÖÜäöüß]',body))>10,'pending-source-no-body: headings/deletion markers alone are not a complete legal-body translation'
class Projection(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.stack=[];self.nodes=[];self.leaves=[];self.omitted=[];self.current=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);parent=next((n for _,n in reversed(self.stack) if n is not None),None);node=a.get('data-dn')
  if node:self.nodes.append((node,parent,json.loads(a['data-da'])))
  if 'data-omitted-node' in a:self.omitted.append(int(a['data-omitted-node']))
  if 'data-dl' in a:assert self.current is None;self.current=[int(a['data-dl']),parent,'']
  if tag not in {'br','meta','link','img','hr','input'}:self.stack.append((tag,node))
 def handle_data(self,data):
  if self.current is not None:self.current[2]+=data
 def handle_endtag(self,tag):
  assert self.stack and self.stack[-1][0]==tag
  if self.current is not None and tag=='span' and self.stack[-1][1] is None:self.leaves.append(tuple(self.current));self.current=None
  self.stack.pop()
p=Projection();p.feed(fragment);p.close();assert not p.stack and p.current is None
assert p.nodes==nodes and p.leaves==[(x['id'],x['sourceParentNode'],x['text']) for x in leaves] and p.omitted==omitted
request=urllib.request.Request(doc['canonicalUrl'],headers={'Accept-Encoding':'identity','Cache-Control':'no-cache','User-Agent':'NaNaLawTranslationSourceVerification/1.0'})
with urllib.request.urlopen(request,timeout=90) as response:live=response.read();http_status=response.status
normalized,edge_counts=origin_equivalent_html(live)
assert http_status==200 and normalized==raw
policy_path='sources/reuse-policy-de-urhg5-'+ID+'.json';references=[]
for url in ['https://www.gesetze-im-internet.de/urhg/__5.html','https://www.gesetze-im-internet.de/hinweise.html']:
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'NaNaLawTranslationReuseReview/1.0'}),timeout=90) as response:body=response.read();status=response.status
 assert status==200;references.append({'url':url,'sha256':sha(body),'httpStatus':status,'verifiedAt':now()})
put(R/policy_path,{'verifiedAt':now(),'policy':'UrhG-5-1','references':references,'reviewScope':'Official legislative wording and factual identifiers only. UrhG 5(1) excludes the listed official laws, ordinances and notices from copyright; private standards remain separately protected under 5(3). The official portal describes non-authentic consolidation and supplies XML for automated processing. No reliance on 5(2) to modify other official works.','excluded':'Omitted editorial notes, private referenced standards, media, tables/formulas/figures, external files, website design and logos are not reconstructed or republished.','noAuthenticityOrCurrentForceCertification':True})
doc['html']=doc['localPath'];doc['sourceAdapter']=renderer;doc['titleLeafIndex']=next(i for i,x in enumerate(leaves) if x['sourceParentTag']=='langue')
doc['promulgationDate']=None;doc['amendmentPromulgationDate']=None
review=dict(doc['sourceReuseReview']);review['policyEvidence']=policy_path;review['independentSourceProjectionReview']='Raw private XML hash and complete tree/leaf/attribute/omission projection independently checked against immutable published source.'
capture={'document':doc,'sourceRepository':SOURCE_REPOSITORY,'sourcePublishedCommit':PIN,'sourceHtmlSha256':sha(raw),'originalPublishedArticleHtml':full_article,'originalArticleHtml':'<article lang="de" class="law-document">'+fragment+'</article>','originalSourceProjectionHtml':fragment,'leaves':leaves,'translationSourceReuseReview':review,'adapterVerification':{'allRetainedLeavesCovered':True,'substantiveBodyPresent':True,'sourceProjectionSha256':sha(fragment),'rawSourceXmlSha256':sha(source_xml),'sourceTreeSha256':sha(js(tree)),'retainedLeafSequenceSha256':sha(js([x['text'] for x in leaves])),'retainedTextSha256':sha(''.join(x['text'] for x in leaves)),'sourceNodesParentsAttributesAndOmissionPartitionVerified':True,'privateXmlEvidence':xml_out.relative_to(W).as_posix(),'rawXmlPublished':False,'translatableSourceLeaves':sum(x['role']=='translatable-text' for x in leaves)},'sourceLiveVerification':{'url':doc['canonicalUrl'],'httpStatus':http_status,'entitySha256':sha(live),'originEquivalentSha256':sha(normalized),'normalization':'Only known Cloudflare edge-injected module beacon removed; no statutory source normalization.','verifiedAt':now()}}
if additional_kind_review:capture['adapterVerification']['additionalDocumentKindAuthorityReview']=additional_kind_review
if recovery_review:
 capture['adapterVerification']['officialAnnouncementRecoveryReview']=recovery_review
 capture['sourceRenderingRevision']=doc['renderingRevision']
if semantic_review:
 capture['adapterVerification']['semanticLayoutReview']=semantic_review
 if doc.get('renderingRevision'):capture['sourceRenderingRevision']=doc['renderingRevision']
 else:capture['sourceSemanticLayoutReviewPublication']=initial_publication
capture['sourceLiveVerification']['edgeTransformCounts']=edge_counts
capture['sourceLiveVerification']['normalization']='Only validated publisher-token edge beacon and exact Cloudflare XOR/UTF-8 email protection/decoder substitutions; no CSS/EOL/source-content normalization.'
clearance=next((entry for entry in review_holds.get('clearedV1Documents',[]) if entry['sourceId']==ID),None)
if clearance:
 assert clearance['sourcePublishedCommit']==PIN and clearance['sourceSha256']==doc['sourceSha256']
 assert clearance['sourceHtmlSha256']==sha(raw) and clearance['sourceTreeSha256']==capture['adapterVerification']['sourceTreeSha256']
 capture['semanticExclusionV1Clearance']=clearance
 capture['semanticExclusionReviewSnapshot']={'path':review_holds['snapshot'],'sha256':review_holds['snapshotSha256']}
put(R/'sources'/f'{ID}.json',capture)
css=R/'de-structured.css'
if css.exists():assert css.read_bytes()==show('de-structured.css')
else:assert css.resolve().is_relative_to(R);css.write_bytes(show('de-structured.css'))
put(private/'projection-review.json',capture['adapterVerification'])
print(json.dumps({'sourceId':ID,'sourceLanguage':'de','retainedLeaves':len(leaves),'translatableSourceLeaves':capture['adapterVerification']['translatableSourceLeaves'],'omissions':len(omitted),'rawXMLAndProjectionVerified':True,'httpStatus':http_status,'writeRoots':[str(R),str(private)]},ensure_ascii=False))
