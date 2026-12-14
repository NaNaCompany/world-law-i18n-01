"""Only exact WARN/veterans nonlexical source leaves and two bound historical dates."""
from us_title3_projection import PIN,XML_SHA
BOUND={'415': {'hashes': {'sourceSectionXMLSha256': 'efe5d3af0404016292ac12dbd10ae88d688b6f6103e326e1b003009ab06416ef', 'retainedStatutoryBodySha256': 'ba16e811c648eef1bfca3a6935fa62ec88d1b2d6b5cef7e98f7dd1c3fdbf1d7a'}, 'rows': [(8, 'heading:9', 'paragraph:7', '.—', 'heading', {}), (18, 'heading:18', 'subparagraph:16', '.—', 'heading', {}), (32, 'heading:29', 'subparagraph:27', '.—', 'heading', {}), (48, 'heading:40', 'subsection:38', '.—', 'heading', {}), (58, 'heading:49', 'paragraph:47', '.—', 'heading', {}), (65, 'heading:54', 'paragraph:52', '.—', 'heading', {}), (73, 'heading:59', 'subsection:57', '.—', 'heading', {}), (82, 'content:67', 'paragraph:65', '.', 'content', {})], 'date': (81, 'date:68', 'content:67', {'date': '1998-10-01'})}, '416': {'hashes': {'sourceSectionXMLSha256': '45514e52dcabcbc4dac1a93bade8f7c0816764ca8fb48c4a9eb69486e7431688', 'retainedStatutoryBodySha256': '45597a60fbc5c2dc983d877ee8730b6ee8e129df80685c6706d0d0cd476009fe'}, 'rows': [(8, 'heading:9', 'paragraph:7', '.—', 'heading', {}), (28, 'heading:24', 'paragraph:22', '.—', 'heading', {}), (38, 'heading:30', 'subsection:28', '.—', 'heading', {}), (50, 'heading:40', 'paragraph:38', '.—', 'heading', {}), (57, 'heading:45', 'paragraph:43', '.—', 'heading', {}), (79, 'heading:62', 'subsection:60', '.—', 'heading', {}), (41, 'content:32', 'subsection:28', '.', 'content', {}), (88, 'content:70', 'paragraph:68', '.', 'content', {})], 'date': (87, 'date:71', 'content:70', {'date': '1998-10-01'})}}
def bind(source):
 d=source['document'];n=d['sourceIdentifier'].rsplit('s',1)[-1];assert n in BOUND and d['sourceIdentifier']=='/us/usc/t3/s'+n and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND[n]['hashes'].items())
 from us_reference_review import source_nodes
 return n,source_nodes(source),{x['id']:x for x in source['leaves']}
def preserved(source,mapping):
 n,nodes,leaves=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag,attrs in BOUND[n]['rows']}
 from us_section_projection import sha
 rows=[]
 for index,node,parent,text,tag,attrs in BOUND[n]['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,attrs)
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'kind':'exact-nonlexical-heading-tail-or-citation/date-closing-period'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only these sixteen exact nonlexical source leaves. No lexical heading, statutory prose, other source/date, generic punctuation or namespace exemption.'}
def date_check(source,mapping,values):
 n,nodes,leaves=bind(source);index,node,parent,attrs=BOUND[n]['date'];expected=[{'sourceLeafId':index,'sourceText':'October 1, 1998','sourceDateISO':'1998-10-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'}];assert mapping.get('sourceDateTranslationChecks')==expected
 leaf=leaves[index];assert leaf['text']=='October 1, 1998' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',attrs) and attrs=={'date':'1998-10-01'}
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1998-10-01' and mapping['expectedNumericReferences'][pos]==[1998,10,1]
 return 1
