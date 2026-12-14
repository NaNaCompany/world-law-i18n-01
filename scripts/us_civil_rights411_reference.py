"""Only exact fixed411 nonlexical source leaves and its historical1997commencement date."""
from us_title3_projection import PIN,XML_SHA
BOUND={'hashes': {'sourceSectionXMLSha256': '1b5c8ee42926e64b81df595d94b4329274b0ed6e873b6475026144d4e7a5e31e', 'retainedStatutoryBodySha256': '3bca06fc6b3cbd6e75d5dc767ccea6cd2ca8363eeba61c505e0621e0cf2ea382'}, 'rows': [(5, 'heading:5', 'subsection:3', '.—', 'heading', {}), (26, 'heading:23', 'paragraph:21', '.—', 'heading', {}), (40, 'heading:34', 'paragraph:32', '.—', 'heading', {}), (56, 'heading:46', 'paragraph:44', '.—', 'heading', {}), (71, 'heading:57', 'subsection:55', '.—', 'heading', {}), (76, 'heading:62', 'paragraph:60', '.—', 'heading', {}), (96, 'heading:77', 'paragraph:75', '.—', 'heading', {}), (107, 'heading:86', 'paragraph:84', '.—', 'heading', {}), (114, 'heading:91', 'paragraph:89', '.—', 'heading', {}), (136, 'heading:108', 'subsection:106', '.—', 'heading', {}), (143, 'heading:113', 'subsection:111', '.—', 'heading', {}), (146, 'content:115', 'subsection:111', '.', 'content', {})], 'date': (145, 'date:116', 'content:115', {'date': '1997-10-01'})}
def bind(source):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t3/s411' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND['hashes'].items())
 from us_reference_review import source_nodes
 return source_nodes(source),{x['id']:x for x in source['leaves']}
def preserved(source,mapping):
 nodes,leaves=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag,attrs in BOUND['rows']}
 from us_section_projection import sha
 rows=[]
 for index,node,parent,text,tag,attrs in BOUND['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,attrs)
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'kind':'exact-nonlexical-heading-tail-or-date-closing-period'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only these exact twelve nonlexical source leaves. No lexical heading, statutory prose, other source/date, generic punctuation or namespace exemption.'}
def date_check(source,mapping,values):
 nodes,leaves=bind(source);index,node,parent,attrs=BOUND['date'];expected=[{'sourceLeafId':145,'sourceText':'October 1, 1997','sourceDateISO':'1997-10-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'}];assert mapping.get('sourceDateTranslationChecks')==expected
 leaf=leaves[index];assert leaf['text']=='October 1, 1997' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',attrs) and attrs=={'date':'1997-10-01'}
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1997-10-01' and mapping['expectedNumericReferences'][pos]==[1997,10,1]
 return 1
