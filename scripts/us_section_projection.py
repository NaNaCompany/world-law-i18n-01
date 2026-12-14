"""Independently verify the registered Title 1 USLM section partition and text mapping.

This adapter admits only the separately reviewed immutable Title 1 release. It
does not authorize note-contained laws, other titles, or private source material.
"""
import hashlib,html,json,pathlib,re,xml.etree.ElementTree as ET
from html.parser import HTMLParser

VERSION='uslm-section-text-v1'
PIN='cbf7cb1904bdbbda7717c6798cae8278e912a40d'
XML_SHA='0a8058de6a64014bbd16d68e3c697b15b1c6b527e8551cb49d1a445820f3853e'
NS='http://xml.house.gov/schemas/uslm/1.0'
POLICY='US-government-legislative-text-17USC105'
EXCLUDE={'note':'editorial-or-separately-classifiable-note','notes':'editorial-or-separately-classifiable-notes','sourceCredit':'factual-source-credit-outside-statutory-body','toc':'editorial-navigation','table':'table','figure':'figure','img':'figure','math':'formula','formula':'formula','svg':'figure','object':'external-object','file':'external-file'}
ALLOWED={'section','num','heading','content','p','subsection','paragraph','subparagraph','clause','subclause','chapeau','continuation','ref','date','i','b','inline','sup','sub'}
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes) else b.encode('utf-8')).hexdigest()
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
local=lambda tag:tag.rsplit('}',1)[-1]

def tree(n):
 children=[]
 if n.text is not None:children.append(n.text)
 for c in n:
  children.append(tree(c))
  if c.tail is not None:children.append(c.tail)
 return {'tag':n.tag,'attr':dict(n.attrib),'children':children}

def section_from_xml(raw,doc,pin):
 assert pin==PIN and sha(raw)==XML_SHA==doc['sourceSha256']
 root=ET.fromstring(raw);assert root.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')=='en' and root.attrib['identifier']=='/us/usc/t1'
 main=root.find('{'+NS+'}main');title=main.find('{'+NS+'}title')
 assert title is not None and title.attrib.get('identifier')=='/us/usc/t1'
 # Only immediate chapter children are own Code sections. Nested note sections
 # cannot be promoted merely because they share the local XML element name.
 own=[s for chapter in title.findall('{'+NS+'}chapter') for s in chapter.findall('{'+NS+'}section')]
 assert len(own)==39 and len({n.attrib['identifier'] for n in own})==39
 found=[s for s in own if s.attrib['identifier']==doc['sourceIdentifier']];assert len(found)==1
 section=found[0];assert doc['codeTitle']==1 and doc['documentLanguage']=='en' and doc['kind']=='statutory-code-section'
 meta=root.find('{'+NS+'}meta');assert meta.findtext('{'+NS+'}docPublicationName')==doc['sourceReleaseIdentifier']==doc['revisionIdentifier']=='Online@119-154'
 assert meta.find("{http://xml.house.gov/schemas/uslm/1.0}property[@role='is-positive-law']").text=='yes'
 assert doc['releasePointDate']=='2026-12-02' and doc['sourceXMLCreatedMetadata']==meta.findtext('{http://purl.org/dc/terms/}created')=='2026-09-09T11:00:02'
 assert doc['effectiveDate'] is None and doc['originalExecutionDate'] is None
 assert doc['sourceReuseReview']['policy']==POLICY and doc['sourceReuseReview']['retainedBodyOnlyApproved'] is True
 assert sha(ET.tostring(section,encoding='utf-8'))==doc['sourceSectionXMLSha256']
 def body(n):
  if local(n.tag) in EXCLUDE:return ''
  return (n.text or '')+''.join(body(c)+(c.tail or '') for c in n)
 text=''.join(body(c) for c in section if local(c.tag) not in {'num','heading'})
 assert sha(text)==doc['retainedStatutoryBodySha256'] and len(''.join(text.split()))==doc['retainedStatutoryBodyNonWhitespaceCharacters']>0
 assert re.search(r'[A-Za-z]{3}',text) and not re.fullmatch(r'\s*\[?Repealed\.?\]?\s*',text,re.I),'pending-source-no-body'
 return tree(section),text

def partition(source,doc):
 nodes=[];leaves=[];all_text=[];omissions=[];ni=0;tags={}
 def walk(n,path,parent=None,blocked=False,ancestors=()):
  nonlocal ni
  if isinstance(n,str):
   index=len(all_text);all_text.append(n)
   if not blocked:
    tag=parent.split(':')[0]
    role='structural-whitespace' if not n.strip() else 'source-identifier' if tag=='num' else 'translatable-text'
    if role=='source-identifier':assert re.fullmatch(r'\s*(?:§\s*\d+[a-z]?\.|\((?:[a-zA-Z]+|\d+)\))\s*',n),('Unreviewed USLM number label',n)
    leaves.append({'id':index,'text':n,'sourceParentNode':parent,'sourceParentTag':tag,'sourceInStatutoryContent':not (len(ancestors)==2 and tag in {'num','heading'}),'role':role})
   return
  assert set(n)=={'tag','attr','children'} and n['tag'].startswith('{'+NS+'}')
  index=ni;ni+=1;tag=local(n['tag']);tags[tag]=tags.get(tag,0)+1;identity=tag+':'+str(index);omit=tag in EXCLUDE
  if omit and not blocked:
   omissions.append({'sourcePosition':path,'sourceNode':index,'tag':tag,'reason':EXCLUDE[tag],'subtreeSha256':sha(js(n)),'officialURL':doc['sourcePage'],'notice':'Portal omission. This notice is not statutory wording.'})
  if not blocked and not omit:
   assert tag in ALLOWED,('Unreviewed USLM tag',tag,path)
   nodes.append((identity,parent,n['tag'],n['attr']))
  for i,c in enumerate(n['children']):walk(c,path+'/children/'+str(i),identity,blocked or omit,ancestors+(tag,))
 walk(source,'/section')
 s=doc['structuredRendering'];assert sha(js(source))==s['sourceTreeSha256']
 assert sha(js(all_text))==s['sourceLeafSequenceSha256'] and sha(js([x['text'] for x in leaves]))==s['retainedLeafSequenceSha256']
 assert sha(''.join(x['text'] for x in leaves))==doc['textSha256']==s['textSha256']
 assert len(all_text)==s['sourceLeaves'] and ni==s['sourceNodes'] and tags==s['sourceTagCounts']
 assert len(leaves)==s['retainedLeaves'] and omissions==doc['omissions'] and len(omissions)==s['omittedSubtrees']
 return nodes,leaves,omissions

class Projection(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.stack=[];self.nodes=[];self.leaves=[];self.omissions=[];self.capture=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);parent=next((n for _,n in reversed(self.stack) if n is not None),None);node=a.get('data-un')
  if node:self.nodes.append((node,parent,a['data-ut'],json.loads(a['data-ua'])))
  if 'data-uo' in a:self.omissions.append(int(a['data-uo']))
  if 'data-ul' in a:assert self.capture is None;self.capture=[int(a['data-ul']),parent,'']
  assert tag not in {'script','img','svg','table','math','iframe','object','embed','style'}
  self.stack.append((tag,node))
 def handle_data(self,s):
  if self.capture is not None:self.capture[2]+=s
 def handle_endtag(self,tag):
  assert self.stack and self.stack[-1][0]==tag,('Unbalanced USLM projection',tag)
  if self.capture is not None and tag=='span' and self.stack[-1][1] is None:self.leaves.append(tuple(self.capture));self.capture=None
  self.stack.pop()

def verify(raw,doc,pin,fragment):
 source,body=section_from_xml(raw,doc,pin);nodes,leaves,omissions=partition(source,doc)
 assert sha(fragment)==doc['structuredRendering']['htmlSha256']
 p=Projection();p.feed(fragment);p.close();assert not p.stack and p.capture is None
 assert p.nodes==nodes and p.leaves==[(x['id'],x['sourceParentNode'],x['text']) for x in leaves] and p.omissions==[x['sourceNode'] for x in omissions]
 assert len(re.findall(r'\bdata-us-renderer="'+VERSION+'"',fragment))==1
 return leaves,{'sourceAdapter':VERSION,'sourcePublishedCommit':pin,'rawSourceXmlSha256':sha(raw),'ownSectionSubtreeXmlSha256':doc['sourceSectionXMLSha256'],'sourceTreeSha256':sha(js(source)),'retainedTextSha256':sha(''.join(x['text'] for x in leaves)),'retainedLeafSequenceSha256':sha(js([x['text'] for x in leaves])),'retainedStatutoryBodySha256':sha(body),'retainedStatutoryBodyNonWhitespaceCharacters':len(''.join(body.split())),'allRetainedLeavesCovered':True,'sourceNodesParentsNamespacesAttributesAndOmissionPartitionVerified':True,'ownCodeSectionNotNoteContainedSection':True,'rawXmlPublished':False,'currentLegalForceCertified':False}
