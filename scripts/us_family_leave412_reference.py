"""Only exact fixed412 nonlexical source leaves and its historical1998commencement date."""
from us_title3_projection import PIN,XML_SHA
BOUND={'hashes': {'sourceSectionXMLSha256': 'cea8007a825f41cf6d75e83643201c2fe018b514a4e9b6874c1106771967c48e', 'retainedStatutoryBodySha256': 'bdf5c55eaeb48452ebd91905e3afa2de411e5911f59b9bc5b39a53979a7e0302'}, 'rows': [(8, 'heading:9', 'paragraph:7', '.—', 'heading', {}), (15, 'heading:14', 'paragraph:12', '.—', 'heading', {}), (29, 'heading:25', 'paragraph:23', '.—', 'heading', {}), (39, 'heading:31', 'subsection:29', '.—', 'heading', {}), (49, 'heading:40', 'paragraph:38', '.—', 'heading', {}), (58, 'heading:46', 'paragraph:44', '.—', 'heading', {}), (67, 'heading:52', 'paragraph:50', '.—', 'heading', {}), (80, 'heading:62', 'paragraph:60', '.—', 'heading', {}), (87, 'heading:67', 'paragraph:65', '.—', 'heading', {}), (113, 'heading:87', 'subsection:85', '.—', 'heading', {}), (32, 'content:27', 'paragraph:23', ').', 'content', {}), (122, 'content:95', 'paragraph:93', '.', 'content', {}), (31, 'ref:28', 'content:27', '29 U.S.C. 2612(a)(1)', 'ref', {'href': '/us/usc/t29/s2612/a/1'}), (51, 'ref:43', 'content:42', '29 U.S.C. 2612(a)(1)', 'ref', {'href': '/us/usc/t29/s2612/a/1'})], 'date': (121, 'date:96', 'content:95', {'date': '1998-10-01'})}
def bind(source):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t3/s412' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND['hashes'].items())
 from us_reference_review import source_nodes
 return source_nodes(source),{x['id']:x for x in source['leaves']}
def preserved(source,mapping):
 nodes,leaves=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag,attrs in BOUND['rows']}
 from us_section_projection import sha
 rows=[]
 for index,node,parent,text,tag,attrs in BOUND['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,attrs)
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'kind':'exact-source-bound-nonlexical-or-factual-Code-reference'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only these exact twelve nonlexical and two factual Code-citation source leaves. No lexical heading, statutory prose, other source/date, generic punctuation or namespace exemption.'}
def date_check(source,mapping,values):
 nodes,leaves=bind(source);index,node,parent,attrs=BOUND['date'];expected=[{'sourceLeafId':121,'sourceText':'October 1, 1998','sourceDateISO':'1998-10-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'}];assert mapping.get('sourceDateTranslationChecks')==expected
 leaf=leaves[index];assert leaf['text']=='October 1, 1998' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',attrs) and attrs=={'date':'1998-10-01'}
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1998-10-01' and mapping['expectedNumericReferences'][pos]==[1998,10,1]
 return 1
