"""Exact separately approved Title 3 case; no general descendant-section intake."""
import re,xml.etree.ElementTree as ET
from us_section_projection import NS,EXCLUDE,POLICY,Projection,partition,tree,sha,js
PIN='12d40d4b78c289c66ef3f3cc16fbc14dd2651beb'
XML_SHA='0df1529b3d3819bf6f1c779572e791c313e859cebc7706314c37948070a22326'

def section_from_xml(raw,doc,pin):
 assert pin==PIN and sha(raw)==XML_SHA==doc['sourceSha256']
 root=ET.fromstring(raw);assert root.attrib['identifier']=='/us/usc/t3' and root.attrib['{http://www.w3.org/XML/1998/namespace}lang']=='en'
 meta=root.find('{'+NS+'}meta');title=root.find('{'+NS+'}main/{'+NS+'}title');assert title is not None
 assert meta.findtext('{'+NS+'}docPublicationName')==doc['sourceReleaseIdentifier']==doc['revisionIdentifier']=='Online@119-154'
 assert meta.find("{http://xml.house.gov/schemas/uslm/1.0}property[@role='is-positive-law']").text=='yes'
 assert meta.findtext('{http://purl.org/dc/terms/}created')==doc['sourceXMLCreatedMetadata']=='2026-03-26T12:24:07'
 assert doc['releasePointDate']=='2026-12-02' and doc['effectiveDate'] is None and doc['originalExecutionDate'] is None
 enacting=title.find("{http://xml.house.gov/schemas/uslm/1.0}note[@topic='enacting']");assert sha(''.join(enacting.itertext()))=='40ffc7dfc7862a3c6e062cbbcea00c236d8109e9d22e8bd37d16cde724e22e96'
 chapters=title.findall('{'+NS+'}chapter');direct=[s for c in chapters for s in c.findall('{'+NS+'}section')];subs=[s for c in chapters for s in c.findall('{'+NS+'}subchapter')];nested=[s for c in subs for s in c.findall('{'+NS+'}section')];parts=[s for c in subs for p in c.findall('{'+NS+'}part') for s in p.findall('{'+NS+'}section')]
 assert (len(direct),len(nested),len(parts))==(44,9,11)
 own=direct+nested+parts;assert len({s.attrib['identifier'] for s in own})==64
 # The24 sections within notes are never candidates, regardless of identifiers.
 assert sum(n.tag=='{'+NS+'}section' for n in title.iter())==88
 def retain(n):
  if n.tag.rsplit('}',1)[-1] in EXCLUDE:return ''
  return (n.text or '')+''.join(retain(c)+(c.tail or '') for c in n)
 def body(s):return ''.join(retain(c) for c in s if c.tag.rsplit('}',1)[-1] not in {'num','heading'})
 assert sum(bool(body(s).strip()) for s in own)==58
 found=[s for s in own if s.attrib['identifier']==doc['sourceIdentifier']];assert len(found)==1;section=found[0]
 assert doc['codeTitle']==3 and doc['documentLanguage']=='en' and doc['kind']=='statutory-code-section'
 assert doc['sourceReuseReview']['policy']==POLICY and doc['sourceReuseReview']['retainedBodyOnlyApproved'] is True
 assert sha(ET.tostring(section,encoding='utf-8'))==doc['sourceSectionXMLSha256']
 text=body(section);assert len(''.join(text.split()))==doc['retainedStatutoryBodyNonWhitespaceCharacters']>0,'pending-source-no-body'
 assert sha(text)==doc['retainedStatutoryBodySha256'] and re.search(r'[A-Za-z]{3}',text)
 return tree(section),text

def verify(raw,doc,pin,fragment):
 source,body=section_from_xml(raw,doc,pin);nodes,leaves,omissions=partition(source,doc);assert sha(fragment)==doc['structuredRendering']['htmlSha256']
 p=Projection();p.feed(fragment);p.close();assert not p.stack and p.capture is None
 assert p.nodes==nodes and p.leaves==[(x['id'],x['sourceParentNode'],x['text']) for x in leaves] and p.omissions==[x['sourceNode'] for x in omissions]
 assert fragment.count('data-us-renderer="uslm-section-text-v1"')==1
 return leaves,{'sourceAdapter':'uslm-section-text-v1','sourcePublishedCommit':pin,'rawSourceXmlSha256':sha(raw),'ownSectionSubtreeXmlSha256':doc['sourceSectionXMLSha256'],'sourceTreeSha256':sha(js(source)),'retainedTextSha256':sha(''.join(x['text'] for x in leaves)),'retainedLeafSequenceSha256':sha(js([x['text'] for x in leaves])),'retainedStatutoryBodySha256':sha(body),'retainedStatutoryBodyNonWhitespaceCharacters':len(''.join(body.split())),'allRetainedLeavesCovered':True,'sourceNodesParentsNamespacesAttributesAndOmissionPartitionVerified':True,'ownCodeSectionNotNoteContainedSection':True,'rawXmlPublished':False,'currentLegalForceCertified':False}
