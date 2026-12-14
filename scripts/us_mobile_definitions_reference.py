"""Only fixed124 twelve separators, date-closing period and two exact1999 reference dates."""
from us_flag_review import PIN,XML
BOUND={'hashes': {'sourceSectionXMLSha256': '63302f6ec7877eaa91481eb02ed1ffe460fff7214ee9b7d33b135e9603dd20b4', 'retainedStatutoryBodySha256': 'deeeb9f0eb8fbb8ec42b4c2855e0893b3fd6f5d9154238bb0a4511ff7c0de8d2'}, 'rows': [(7, 'heading:6', 'paragraph:4', '.—', 'heading'), (19, 'heading:16', 'subparagraph:14', '.—', 'heading'), (45, 'heading:36', 'paragraph:34', '.—', 'heading'), (59, 'heading:47', 'paragraph:45', '.—', 'heading'), (66, 'heading:52', 'paragraph:50', '.—', 'heading'), (73, 'heading:57', 'paragraph:55', '.—', 'heading'), (80, 'heading:62', 'paragraph:60', '.—', 'heading'), (89, 'heading:68', 'paragraph:66', '.—', 'heading'), (103, 'heading:79', 'paragraph:77', '.—', 'heading'), (110, 'heading:84', 'paragraph:82', '.—', 'heading'), (124, 'heading:95', 'paragraph:93', '.—', 'heading'), (131, 'heading:100', 'paragraph:98', '.—', 'heading'), (83, 'content:64', 'paragraph:60', '.', 'content')], 'dates': [(9, 'date:9', 'content:8'), (82, 'date:65', 'content:64')]}
def bind(source):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t4/s124' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BOUND['hashes'].items())
 from us_reference_review import source_nodes
 return source_nodes(source),{x['id']:x for x in source['leaves']}
def preserved(source,mapping):
 nodes,leaves=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag in BOUND['rows']}
 from us_section_projection import sha
 rows=[]
 for index,node,parent,text,tag in BOUND['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,{})
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{},'kind':'exact-date-closing-punctuation' if index==83 else 'exact-heading-tail-separator'})
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==83);assert source['leaves'][position-1]['id']==82
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only fixed124 twelve nonlexical heading tails and period immediately after the second bound1999 reference date. No lexical heading, statutory prose, other date/reference, general punctuation or namespace waived.'}
def date_check(source,mapping,values):
 nodes,leaves=bind(source);expected=[{'sourceLeafId':i,'sourceText':'June 1, 1999','sourceDateISO':'1999-06-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'} for i,node,parent in BOUND['dates']];assert mapping.get('sourceDateTranslationChecks')==expected
 for index,node,parent in BOUND['dates']:
  leaf=leaves[index];assert leaf['text']=='June 1, 1999' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',{'date':'1999-06-01'})
  pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1999-06-01' and mapping['expectedNumericReferences'][pos]==[1999,6,1]
 return 2
