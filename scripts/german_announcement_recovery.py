"""Only three exact source-bound own official notices may retain one reviewed noindex node."""
import collections,hashlib,json,pathlib,re,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from german_semantic_layout import CLASSIC_EXCLUSIONS,xml_source_tree
VERSION='de-xml-text-structure-v3-official-announcement'
PIN='19af0520cd4e079ca1c9ce1e42eba78daa8caa20'
CLASSIFICATION_SHA='fe7bfbc659bfeb123cb31c77f41e12e5882bc999c24c4cbf0c17953d266a67d3'
ALLOWED={
 'de-gii-fzulbvinkrbek-official-notice-v3-20200824213004-fd0eddf9d78f':('fd0eddf9d78f554707f17c80c21a2fd7a43c5945bfc2e7c00f50622b566189b7',229),
 'de-gii-hochseeschginkrbek-official-notice-v3-20261022215511-ba8ca4cb13c6':('ba8ca4cb13c60529f4d0b1e2f9d0a00e3faefb977f1fb1a01ec5926b16ecce01',476),
 'de-gii-stvgart9s1inkrbek-official-notice-v3-20261022215512-6a77fc43b6a2':('6a77fc43b6a24afb87086ad4526e8638a0070dbb503c91a12a9ab7b29437654b',447)}
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes) else b.encode('utf-8')).hexdigest()
compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
class NormativeText(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.depth=0;self.values=[]
 def handle_starttag(self,tag,attrs):
  if self.depth or 'jurAbsatz' in dict(attrs).get('class','').split():self.depth+=1
 def handle_endtag(self,tag):
  if self.depth:self.depth-=1
 def handle_data(self,value):
  if self.depth:self.values.append(value)

def verify(tree,document,entry,commit,root):
 workspace=pathlib.Path(r'C:\Users\needl\Desktop\게임공장');assert root==workspace/'world-law-i18n-01'
 identifier=document['id'];assert commit==PIN and identifier in ALLOWED and document['repository']=='world-law-de-03'
 assert document['documentLanguage']=='de' and document['kind']=='official-notice' and document['structuredRendering']['renderer']==VERSION
 expectedsha,characters=ALLOWED[identifier];assert document['sourceSha256']==expectedsha and document['retainedStatutoryBodyNonWhitespaceCharacters']==characters and document['sourceOnlyHeadingOrDeletionMarkers'] is False and document['officialSourceExcerpt'] is False
 assert document['sourceReuseReview']['policy']=='UrhG-5-1' and document['sourceReuseReview']['sourceSha256']==expectedsha
 reviewpath=(root/entry['ownedOfficialAnnouncementClassificationPath']).resolve();assert reviewpath.is_relative_to(root/'sources');reviewraw=reviewpath.read_bytes();assert sha(reviewraw)==CLASSIFICATION_SHA==entry['ownedOfficialAnnouncementClassificationSha256'];classification=json.loads(reviewraw)
 assert classification['passed'] and classification['sourceBodiesReviewed']==3 and classification['newLegalAmendments']==0
 review=document['officialAnnouncementReview'];assert review in classification['documents'] and review['sourceSha256']==expectedsha and review['newLegalAmendment'] is False and review['currentLegalForceCertified'] is False
 proofpath=(root/entry['ownedOfficialAnnouncementInputProofPath']).resolve();assert proofpath.is_relative_to(root/'sources');proofraw=proofpath.read_bytes();assert sha(proofraw)==entry['ownedOfficialAnnouncementInputProofSha256'];proof=json.loads(proofraw)
 assert proof['status']=='independently-verified-published-v3-input-candidate' and proof['sourcePublishedCommit']==PIN and proof['classificationReviewSha256']==CLASSIFICATION_SHA and proof['newCompleteTranslations']==0 and proof['generalNoindexRetentionPermitted'] is False
 records=[r for r in proof['documents'] if r['sourceId']==identifier];assert len(records)==1;record=records[0];assert record['review']==review and record['exactOfficialNoticeWordingMatchesJurAbsatz'] and all(document[k]==v for k,v in record['document'].items())
 revision=document['renderingRevision'];assert revision['renderer']==VERSION and revision['newLegalAmendment'] is False and revision['officialEditionOrRetrievalChanged'] is False and revision['sourceSha256Unchanged']==expectedsha and revision['reviewSha256']==CLASSIFICATION_SHA
 assert document['originalSourceRevisionIdentifier']==revision['officialSourceRevisionIdentifierUnchanged'] and revision['previousDocumentId']==review['id'] and revision['previousCanonicalUrl']!=document['canonicalUrl']
 queue=json.loads((root/'translation-queue.json').read_bytes());assert revision['previousDocumentId'] in queue['sourceNoBodyDocuments']
 previous=next(x for x in queue['documents'] if x['sourceId']==revision['previousDocumentId']);assert previous['sourceSha256']==expectedsha and previous['originalCanonicalUrl']==revision['previousCanonicalUrl'] and previous['sourceRetrievedAt']==document['retrievedAt'] and previous['sourceBuildDate']==document['sourceBuildDate'] and previous['completedLanguages']==[]
 private=(workspace/record['sourceRawXmlPath']).resolve();evidence_root=workspace/'.tools/world-law-i18n-de-announcement-v3-input';assert private.is_relative_to(evidence_root/'raw-sources');xml=private.read_bytes();assert sha(xml)==expectedsha and xml_source_tree(xml)==tree
 assert sha(compact(tree))==review['sourceTreeSha256']==document['structuredRendering']['sourceTreeSha256']
 paths={};noindexes=[];omissions=[];ni=0
 def walk(value,position,xpath,excluded=False):
  nonlocal ni
  if isinstance(value,str):return
  index=ni;ni+=1;paths[position]=(value,xpath,index);assert value['tag']!='pre','No pre-layout exception is approved in this adapter'
  if value['tag']=='noindex':noindexes.append(position)
  omit=value['tag'] in CLASSIC_EXCLUSIONS and position!=review['sourcePosition']
  if omit and not excluded:omissions.append((position,CLASSIC_EXCLUSIONS[value['tag']],index,sha(compact(value))))
  siblings=collections.Counter()
  for j,child in enumerate(value['children']):
   childxpath=xpath
   if not isinstance(child,str):siblings[child['tag']]+=1;childxpath+='/'+child['tag']+'['+str(siblings[child['tag']])+']'
   walk(child,position+'/children/'+str(j),childxpath,excluded or omit)
 walk(tree,'/dokumente','/dokumente');assert noindexes==[review['sourcePosition']]
 node,xpath,index=paths[review['sourcePosition']];assert xpath==review['sourceXPath'] and node['tag']=='noindex' and node['attr']=={} and len(node['children'])==1 and isinstance(node['children'][0],str)
 wording=node['children'][0];assert sha(compact(node))==review['subtreeSha256'] and sha(wording)==review['textSha256'] and len(''.join(wording.split()))==characters
 assert wording.startswith('Nach ') and 'wird hiermit bekannt gemacht' in wording and 'Kraft' in wording
 assert omissions==[(o['position'],o['type'],o['sourceNode'],o['subtreeSha256']) for o in document['omissions']]
 publications=[{'type':n.get('typ'),'periodical':n.findtext('periodikum'),'citation':n.findtext('zitstelle')} for n in ET.fromstring(xml).findall('norm/metadaten/fundstelle')]
 assert publications==review['ownOfficialPromulgation']==document['sourceLawTypeReview']['officialPromulgationReferences']
 htmlpath=evidence_root/'http'/(document['sourceSlug']+'.official.html');htmlraw=htmlpath.read_bytes();receipt=json.loads(htmlpath.with_name(htmlpath.name+'.receipt.json').read_bytes());assert all(receipt[k]==record['officialHTMLVerification'][k] for k in ['url','resolvedUrl','status','bytes','sha256','verifiedAt']) and receipt['url']==receipt['resolvedUrl']==review['officialHTMLURL'] and receipt['status']==200 and sha(htmlraw)==receipt['sha256']==review['officialHTMLSha256']
 assert {k:v for k,v in receipt['responseHeaders'].items() if k.lower()=='content-type'}==record['officialHTMLVerification']['responseHeaders']
 header=' '.join(v for k,v in receipt['responseHeaders'].items() if k.lower()=='content-type');match=re.search(r'charset=["\x27]?([A-Za-z0-9_-]+)',header+' '+htmlraw[:2048].decode('ascii',errors='ignore'),re.I);parser=NormativeText();parser.feed(htmlraw.decode(match[1] if match else 'utf-8',errors='strict'));assert ''.join(wording.split()) in ''.join(''.join(parser.values).split())
 rights=(evidence_root/'http/urhg5.html').read_bytes();assert sha(rights)==review['rightsHTMLSha256']==proof['rightsVerification']['sha256']=='0d1230ebb389ebdfdd0cb265ac74ee91345d19787520507c4db51cf85e375524'
 return {'sourcePublishedCommit':PIN,'sourceId':identifier,'sourceSha256':expectedsha,'reviewPath':reviewpath.relative_to(root).as_posix(),'reviewSha256':CLASSIFICATION_SHA,'independentInputProofPath':proofpath.relative_to(root).as_posix(),'independentInputProofSha256':sha(proofraw),'reviewedOfficialAnnouncementNodes':1,'sourcePosition':review['sourcePosition'],'sourceXPath':xpath,'subtreeSha256':review['subtreeSha256'],'textSha256':review['textSha256'],'recoveredNonWhitespaceCharacters':characters,'ownOfficialPromulgationIndependentlyChecked':True,'exactOfficialNormativeHTMLMatched':True,'allOtherExclusionsAndOuterOmissionPartitionVerified':True,'previousEmptySourceStillBlocked':True,'processingCorrectionOnly':True,'newLegalAmendment':False,'officialEditionOrRetrievalChanged':False,'generalNoindexRetentionAllowed':False,'referencedOrUnprovidedOtherWorksCleared':False,'rawXmlPublished':False}
