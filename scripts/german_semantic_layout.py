"""Bind reviewed v2 exclusions to the complete original XML tree, never to tag names alone."""
import collections,datetime,hashlib,json,pathlib,xml.etree.ElementTree as ET

CLASSIC_EXCLUSIONS={'table':'table','IMG':'figure','FILE':'external-file','math':'formula','ArithFormula':'formula','fussnoten':'editorial-note','Footnotes':'editorial-note','Footnote':'editorial-note','kommentar':'editorial-note','noindex':'source-annotation','FnR':'note-reference','FnArea':'note-reference','TOC':'editorial-navigation','standangabe':'editorial-version-note'}
VERSION='de-xml-text-structure-v2'
compact=lambda value:json.dumps(value,ensure_ascii=False,separators=(',',':'))
digest=lambda value:hashlib.sha256(value if isinstance(value,bytes) else value.encode('utf-8')).hexdigest()

def xml_source_tree(source_bytes):
 def value(element):
  children=[]
  if element.text is not None:children.append(element.text)
  for child in element:
   children.append(value(child))
   if child.tail is not None:children.append(child.tail)
  return {'tag':element.tag,'attr':dict(element.attrib),'children':children}
 return value(ET.fromstring(source_bytes))

def validate_semantic_layout(tree,document,initial_publication_evidence=None):
 revision=document.get('renderingRevision');review=document['semanticLayoutReview'];structured=document['structuredRendering']
 assert structured['renderer']==VERSION
 if revision:
  assert revision['renderer']==VERSION and initial_publication_evidence is None
  assert revision['newLegalAmendment'] is False and revision['officialEditionOrRetrievalChanged'] is False
  assert revision['previousDocumentId']==review['id'] and document['id']!=review['id']
  assert document['canonicalUrl']!=revision['previousCanonicalUrl']
  assert document['sourceSha256']==revision['sourceSha256Unchanged']==review['sourceSha256']
  official=revision['officialSourceRevisionIdentifierUnchanged']
  assert document['originalSourceRevisionIdentifier']==official
  assert document['revisionIdentifier']==official+'_render_textonly_v2'
  assert datetime.datetime.fromisoformat(revision['processingCorrectedAt'])>=datetime.datetime.fromisoformat(document['retrievedAt'])
  global_review_sha=revision['reviewSha256']
 else:
  evidence=initial_publication_evidence;assert evidence and evidence['mode']=='initial-published-snapshot'
  assert document['id']==review['id'] and document['sourceSha256']==review['sourceSha256']
  assert document['revisionIdentifier']==document['lawIdentifier']+'_'+document['sourceBuildDate']+'_'+document['sourceSha256'][:12]
  assert re_full_sha(evidence['sourcePublishedCommit'],40) and evidence['sourceDocumentId']==document['id']
  root=pathlib.Path(__file__).resolve().parent.parent
  assert root==pathlib.Path(r'C:\Users\needl\Desktop\게임공장\world-law-i18n-01')
  path=(root/evidence['localEvidencePath']).resolve();assert path.is_relative_to(root/'sources')
  raw=path.read_bytes();global_review_sha=digest(raw);assert global_review_sha==evidence['rawSha256']
  publication=json.loads(raw);assert publication['status']=='reviewed' and publication['renderer']==VERSION
  matching=[row for row in publication['sourceDocuments'] if row['id']==document['id']]
  assert matching==[review],'Embedded per-source review must exactly match the verified immutable publication'
 assert digest(compact(tree))==review['sourceTreeSha256']==structured['sourceTreeSha256']
 nodes={};eligible=set();number=0
 def index(node,position,xpath,blocked=False):
  nonlocal number
  if isinstance(node,str):return
  assert set(node)=={'tag','attr','children'}
  nodes[position]=(node,xpath,number);number+=1
  if node['tag']=='pre' and not blocked:eligible.add(position)
  siblings=collections.Counter()
  for i,child in enumerate(node['children']):
   if isinstance(child,str):continue
   siblings[child['tag']]+=1
   index(child,position+'/children/'+str(i),xpath+'/'+child['tag']+'['+str(siblings[child['tag']])+']',blocked or node['tag'] in CLASSIC_EXCLUSIONS)
 index(tree,'/dokumente','/dokumente')
 def text(node):return node if isinstance(node,str) else ''.join(text(child) for child in node['children'])
 decisions={}
 for row in review['decisions']:
  position=row['sourcePosition'];assert position in eligible and position not in decisions
  node,xpath,_=nodes[position]
  assert node['tag']=='pre' and row['id']==review['id']
  assert row['sourceSlug']==document['sourceSlug'] and row['sourceSha256']==document['sourceSha256']
  assert row['sourceTreeSha256']==structured['sourceTreeSha256']
  assert row['sourceXPath']==xpath and row['subtreeSha256']==digest(compact(node))
  assert row['preTextSha256']==digest(text(node)) and row['characters']==len(text(node))
  assert row['decision'] in {'retain','omit-table','omit-formula','omit-figure'} and row['reason'].strip()
  decisions[position]=row
 assert set(decisions)==eligible,'Every pre outside existing exclusions needs one explicit bound review decision'
 selected={position:row for position,row in decisions.items() if row['decision']!='retain'}
 retained={position for position,row in decisions.items() if row['decision']=='retain'}
 assert all(not any(position.startswith(parent+'/children/') for parent in selected) for position in retained),'Ordinary retained text is hidden by a broader semantic exclusion'
 expected=[]
 def partition(node,position,blocked=False):
  if isinstance(node,str):return
  selected_here=position in selected;classic=node['tag'] in CLASSIC_EXCLUSIONS
  if not blocked and (selected_here or classic):expected.append(position)
  for i,child in enumerate(node['children']):partition(child,position+'/children/'+str(i),blocked or selected_here or classic)
 partition(tree,'/dokumente')
 actual=document['omissions'];assert [entry['position'] for entry in actual]==expected
 semantic_seen=set()
 for entry in actual:
  position=entry['position'];node,xpath,index_value=nodes[position]
  assert entry['sourceNode']==index_value and entry['subtreeSha256']==digest(compact(node))
  assert entry['officialUrl']==document['sourcePage']
  if position in selected:
   row=selected[position];semantic_seen.add(position)
   assert entry['semanticReview'] is True and entry['type']==row['decision'][5:]
   assert entry['sourceXPath']==xpath and entry['preTextSha256']==row['preTextSha256']
   assert entry['scope']==row['reason']
  else:
   assert not entry.get('semanticReview') and entry['type']==CLASSIC_EXCLUSIONS[node['tag']]
 assert semantic_seen==set(selected),'A reviewed omission is hidden or missing'
 assert structured['semanticOmittedNodes']==len(selected)
 result={'renderer':VERSION,'sourceSha256':document['sourceSha256'],'sourceTreeSha256':structured['sourceTreeSha256'],'reviewSha256':digest(compact(review)),'globalReviewSha256':global_review_sha,'allEligiblePreNodesReviewed':True,'reviewedPreNodes':len(decisions),'semanticOmittedNodes':len(selected),'ordinaryPreNodesRetained':len(retained),'decisionCounts':dict(collections.Counter(row['decision'] for row in decisions.values())),'allSourcePositionsXpathsSubtreesAndTextHashesBound':True,'outermostOmissionPartitionVerified':True}
 if revision:result.update(processingCorrectionOnly=True,newLegalAmendment=False,officialEditionAndRetrievalUnchanged=True)
 else:result.update(processingCorrectionOnly=False,initialPublishedSnapshot=True,officialRevisionIdentifier=document['revisionIdentifier'],sourceRetrievalAt=document['retrievedAt'])
 return result

def re_full_sha(value,length):
 return isinstance(value,str) and len(value)==length and all(c in '0123456789abcdef' for c in value)
