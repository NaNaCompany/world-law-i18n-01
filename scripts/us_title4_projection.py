"""Only the exact independently reviewed Title4snapshot and47full section trees.

Qualified XHTML is admitted solely inside the bound omitted note subtrees.
Existing Title1/3 adapters and other-title namespace policies are unchanged.
"""
import re,xml.etree.ElementTree as ET
from us_section_projection import NS,EXCLUDE,ALLOWED,POLICY,Projection,tree,sha,js,local
VERSION='uslm-section-text-v2-omitted-xhtml'
PIN='2f9fccd9e2b68aaad429fbd8396cbe88a48da130'
XML_SHA='fb8bb2cac04aefd358c6026c3a0f369cba732a4154fae3c7e3a74491e518aec9'
APPROVED_TREES=frozenset(['01a2fa4abda54cb70eb5cac1cb5fedf7868359be7f4fccdfabbbee246d9a507f', '038140c3e145aa7488e7fff84f31f76008d8c9e0420caaf5423691d71a840bcd', '08df780120d2977dbccee90838141ef15a134c8ea28210f68a1ad2a99a5a79d1', '0c0da0404e392379ef092f66fc2528f40b7c08c4a69b4fa658b535d459cd5043', '0d258bc13e8a63b10dc84f6e4f5d429a68f020c782cb8a955dcb07bac4ca3218', '1c82d2c0b5c00288fe71334a93ac7ebf16a1c858c705e0e66d391ec3e274bbee', '2398a250ba4b97b0abac6d59052ecbf520f198759bc187b068b418be5a276fa8', '267a1eb16afa4226e583ae6f6ccdf6055d8017353b645d4092b819df889be133', '26d40261ab1ed7231d3f8997d802c069320c857324e08c8886dee0528d964308', '296b71d2f9d3a5c999f0bc82f3f757a33535a57b95e1ae7ec465b7b56fcd3949', '2c46207cf6331b4fa6833e06ce45f68ee48ba1fefffa6e753474abe05df80616', '2dc7377ae8af6ecfc62493df3d6e25e6e3ef7fa209905b8ef59c69788b75cce2', '3c5f78dd18e0d8ed35af9fb57f104ecdd13a186894cf6abb8a26e302436b216c', '3f541c1733dd2032a6793bb5d9c7f904f74a05c6f8575b8fe14e1252c73d473f', '47602f225d03bd9ae4c4bcbb9e53903ecf38428b389962ae4f155f8bae47b85f', '4ca202cf45e4b6491419b0df39dc1a7de0ac5e9c1e25a9ec189d3c383ccb8a5c', '4df359016e56473f3c83460e51fa1438a878e88a5757a12274c2fba2aa108cb4', '502bf88efdbe98e41e7972d5e7166767829074345f612fe4a2d22218583baa8c', '50e5bb4f3e987a31c030b8a170c7a8e0dbae06a8cbf4fa6379bd3b51e33ec8ac', '545764eeb9a6228d33db3bb76dd366746a6bff9295e75f5877e3cd114b680f38', '572f92c00c40f8abb1dd96ffac949535099af0ff8d74697f40e31406caacab45', '65b83b81fb613742eece1d9ebe79153187b1351b132fc3cda38c3ad74c8c978e', '6acf8af542f334f1e02b91b2f62c26837b7ea75f71b9a88d2e2d73f88cc4cb3f', '6ec98ea89dc84e28df3251af4aecbddeb4fc12fd944c1c0994dc2b10005e32d9', '76e80de4665460f968825e9c8577b7d588af2287921efa0871c8aebe9e12ae76', '79339e9a6c649118c77f6ba34cef625ee7f1666ebcf576055dc5c3f6b55dbdab', '7b3adf286de796178807c812434e117158255acf5459be6d78384f5bb34f5668', '89902b1444407808f7e6efe4c985ee341724b271097522b58c62f1bbb4a8463f', '8b6dab8ce8aae3c27574a631a6faf5c68eb7420de0778bd8ec82ac74994f28cd', '8b8f5a0ffc5de22ac3ebaa09f9cc51dc3cd72c226f066b039a187c5530447aca', '8c6f5534d5246a83264764b09e9c779233c531bb720efda2a91399acf70723cc', '93a75e5a342f43175d983621ca4127736bb10a98b86f4b35f2af68b75ed2d586', '95871e9893ef8af6bd8ae14a91e5dbc60f6511f4cb32a00a97450d681881387e', '9be17adbf0fabb8661b8f755ed3a34e6a5f1c7d1dda50f5ba1a5f136dd8120a0', '9ef4685ed2595c2c1fde4d0fbf44ce0fd473e014e10ae9acdeff81e5d8b0c11f', 'a0617cf8c7fe4f3fb09e49f693ffa5b532e8bdbcbd1ab164e20c4ec0444829a1', 'b3834401c2774907b75c996d737fb223ccb96cf368001c531de9c5b3b286cb77', 'b541197f60db7760642a3155c195a4ea8dfb7774e2cb2267b825917a33450fdb', 'bff83ee935c96d7da9281741c1f3fd6d63c33f2966f259753581c6604ad44b25', 'c00df475d7fe89852a06dba696cb7752f8c36ec43612fe69fb1d79f3fdc2b0f5', 'cca2a818e7852b251541473550bef286efd71fd0704534026f0e96ae7e52aa49', 'ed3e05c2567f52ac541f05e93d650d7f1bebcd3a1452d44324438427baa338eb', 'eecfb62f9cc46666c7f532fe25010950eb82f9bbebb42eef8a693def008c18d8', 'f2e60c635ac04c4b47bed851fff912c558efda8f78e09f81da1e04a405ff1605', 'f75a835a44007b3a026c2f9ee242cda06be88e78476e2171e626df16754a770d', 'fbbae9ea72081c859dc5f41211f4b07073f297058d9fe06d81ff9d4f02beedeb', 'fe4fa7d686cff14c2d736adff8e1bfb0ef00243b4ca28f46de578206ef75d52a'])
APPROVED_OMITTED_XHTML=frozenset(['{http://www.w3.org/1999/xhtml}a', '{http://www.w3.org/1999/xhtml}b', '{http://www.w3.org/1999/xhtml}col', '{http://www.w3.org/1999/xhtml}colgroup', '{http://www.w3.org/1999/xhtml}i', '{http://www.w3.org/1999/xhtml}p', '{http://www.w3.org/1999/xhtml}span', '{http://www.w3.org/1999/xhtml}sub', '{http://www.w3.org/1999/xhtml}sup', '{http://www.w3.org/1999/xhtml}table', '{http://www.w3.org/1999/xhtml}tbody', '{http://www.w3.org/1999/xhtml}td', '{http://www.w3.org/1999/xhtml}th', '{http://www.w3.org/1999/xhtml}thead', '{http://www.w3.org/1999/xhtml}tr'])

def section_from_xml(raw,doc,pin):
 assert pin==PIN and sha(raw)==XML_SHA==doc['sourceSha256']
 root=ET.fromstring(raw);assert root.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')=='en' and root.attrib['identifier']=='/us/usc/t4'
 main=root.find('{'+NS+'}main');title=main.find('{'+NS+'}title')
 assert title is not None and title.attrib.get('identifier')=='/us/usc/t4'
 # Only immediate chapter children are own Code sections. Nested note sections
 # cannot be promoted merely because they share the local XML element name.
 own=[s for chapter in title.findall('{'+NS+'}chapter') for s in chapter.findall('{'+NS+'}section')]
 assert len(own)==47 and len({n.attrib['identifier'] for n in own})==47
 found=[s for s in own if s.attrib['identifier']==doc['sourceIdentifier']];assert len(found)==1
 section=found[0];assert doc['codeTitle']==4 and doc['documentLanguage']=='en' and doc['kind']=='statutory-code-section'
 meta=root.find('{'+NS+'}meta');assert meta.findtext('{'+NS+'}docPublicationName')==doc['sourceReleaseIdentifier']==doc['revisionIdentifier']=='Online@119-154'
 assert meta.find("{http://xml.house.gov/schemas/uslm/1.0}property[@role='is-positive-law']").text=='yes'
 assert doc['releasePointDate']=='2026-12-02' and doc['sourceXMLCreatedMetadata']==meta.findtext('{http://purl.org/dc/terms/}created')=='2025-03-03T05:15:53'
 assert doc['effectiveDate'] is None and doc['originalExecutionDate'] is None
 assert doc['sourceReuseReview']['policy']==POLICY and doc['sourceReuseReview']['retainedBodyOnlyApproved'] is True
 enacting=title.find("{"+NS+"}note[@topic='enacting']");assert sha(''.join(enacting.itertext()))=='3ecb1e4e6c17dd20fb3ec7e67a709ad184e0260138700fbf8182c20df55dfc35'
 assert sum(n.tag=='{'+NS+'}section' for n in title.iter())==51
 assert sha(ET.tostring(section,encoding='utf-8'))==doc['sourceSectionXMLSha256']
 def body(n):
  if local(n.tag) in EXCLUDE:return ''
  return (n.text or '')+''.join(body(c)+(c.tail or '') for c in n)
 text=''.join(body(c) for c in section if local(c.tag) not in {'num','heading'})
 assert sha(text)==doc['retainedStatutoryBodySha256'] and len(''.join(text.split()))==doc['retainedStatutoryBodyNonWhitespaceCharacters']>0
 assert re.search(r'[A-Za-z]{3}',text) and not re.fullmatch(r'\s*\[?Repealed\.?\]?\s*',text,re.I),'pending-source-no-body'
 return tree(section),text

def partition(source,doc):
 assert sha(js(source)) in APPROVED_TREES and doc['structuredRendering']['renderer']==VERSION,'Unreviewed Title4tree or renderer'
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
  assert set(n)=={'tag','attr','children'}
  if not n['tag'].startswith('{'+NS+'}'):
   assert blocked and any(t in {'note','notes'} for t in ancestors) and n['tag'] in APPROVED_OMITTED_XHTML,'Unapproved foreign namespace or omission location'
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

def verify(raw,doc,pin,fragment):
 source,body=section_from_xml(raw,doc,pin);nodes,leaves,omissions=partition(source,doc)
 assert sha(fragment)==doc['structuredRendering']['htmlSha256']
 p=Projection();p.feed(fragment);p.close();assert not p.stack and p.capture is None
 assert p.nodes==nodes and p.leaves==[(x['id'],x['sourceParentNode'],x['text']) for x in leaves] and p.omissions==[x['sourceNode'] for x in omissions]
 assert len(re.findall(r'\bdata-us-renderer="'+VERSION+'"',fragment))==1
 foreign=[]
 def visit(n):
  if isinstance(n,str):return
  if not n['tag'].startswith('{'+NS+'}'):foreign.append(n['tag'])
  for c in n['children']:visit(c)
 visit(source)
 return leaves,{'sourceAdapter':VERSION,'sourcePublishedCommit':pin,'rawSourceXmlSha256':sha(raw),'ownSectionSubtreeXmlSha256':doc['sourceSectionXMLSha256'],'sourceTreeSha256':sha(js(source)),'retainedTextSha256':sha(''.join(x['text'] for x in leaves)),'retainedLeafSequenceSha256':sha(js([x['text'] for x in leaves])),'retainedStatutoryBodySha256':sha(body),'retainedStatutoryBodyNonWhitespaceCharacters':len(''.join(body.split())),'allRetainedLeavesCovered':True,'sourceNodesParentsNamespacesAttributesAndOmissionPartitionVerified':True,'ownCodeSectionNotNoteContainedSection':True,'rawXmlPublished':False,'currentLegalForceCertified':False,'qualifiedNamespaceReview':{'boundTitle4Trees':47,'qualifiedNodesInThisOwnSection':len(foreign),'qualifiedTagsInThisOwnSection':sorted(set(foreign)),'foreignNodesOnlyWithinBoundOmittedNotes':True,'retainedForeignNodes':0,'generalForeignNamespacePermission':False}}
