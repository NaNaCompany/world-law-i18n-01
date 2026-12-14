"""Only fixed116 section-number heading, two separators, date punctuation and one1999 reference date."""
from us_flag_review import PIN,XML
BOUND={'hashes': {'sourceSectionXMLSha256': 'a49320e39b1403596f2c11c251677372012f984b7484b1824b44d7a832c936c3', 'retainedStatutoryBodySha256': '0f529399d9441fd48e7a7949eb08864be815594ddb2a850ec398a6b00fc20df9'}, 'rows': [(5, 'heading:5', 'subsection:3', '126.—', 'heading'), (16, 'heading:13', 'subsection:11', '.—', 'heading'), (50, 'heading:38', 'subsection:36', '.—', 'heading'), (65, 'content:50', 'paragraph:48', '.', 'content')], 'date': (64, 'date:51', 'content:50')}
def bind(source):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t4/s116' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BOUND['hashes'].items())
 from us_reference_review import source_nodes
 return source_nodes(source),{x['id']:x for x in source['leaves']}
def preserved(source,mapping):
 nodes,leaves=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag in BOUND['rows']}
 from us_section_projection import sha
 rows=[]
 for index,node,parent,text,tag in BOUND['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,{})
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{},'kind':'exact-numeric-section-heading' if index==5 else 'exact-date-closing-punctuation' if index==65 else 'exact-heading-tail-separator'})
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==65);assert source['leaves'][position-1]['id']==64
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only fixed116 numeric126 heading, two nonlexical heading tails and period immediately after the bound1999 source date. No statutory prose, lexical headings, other references, punctuation or namespace waived.'}
def date_check(source,mapping,values):
 nodes,leaves=bind(source);index,node,parent=BOUND['date'];leaf=leaves[index];expected=[{'sourceLeafId':64,'sourceText':'June 1, 1999','sourceDateISO':'1999-06-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'}]
 assert mapping.get('sourceDateTranslationChecks')==expected and leaf['text']=='June 1, 1999' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',{'date':'1999-06-01'})
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1999-06-01' and mapping['expectedNumericReferences'][pos]==[1999,6,1]
 return 1
