"""Only exact fixed labor/polygraph heading tails, closing periods and two historical dates."""
from us_title3_projection import PIN,XML_SHA
BOUND={'413': {'hashes': {'sourceSectionXMLSha256': '6f3debf81a84491ee5dbe9376b3d55c3868f26e3cfce3f8492d379afce4d4a62', 'retainedStatutoryBodySha256': '9fb3aceb22218a2ffbb3a7e5816d5f994aa9a5b0266ff9c2dbfce96ebe06ebb5'}, 'rows': [(8, 'heading:9', 'paragraph:7', '.—', 'heading', {}), (15, 'heading:14', 'paragraph:12', '.—', 'heading', {}), (22, 'heading:19', 'paragraph:17', '.—', 'heading', {}), (30, 'heading:24', 'subsection:22', '.—', 'heading', {}), (40, 'heading:33', 'paragraph:31', '.—', 'heading', {}), (47, 'heading:38', 'paragraph:36', '.—', 'heading', {}), (54, 'heading:43', 'paragraph:41', '.—', 'heading', {}), (62, 'heading:48', 'subsection:46', '.—', 'heading', {}), (71, 'content:56', 'paragraph:54', '.', 'content', {})], 'date': (70, 'date:57', 'content:56', {'date': '1998-10-01'})}, '414': {'hashes': {'sourceSectionXMLSha256': '39521e0b263cecab976f1e906fc1560c7b6dd18123f3f42ebb4c274616ef52c3', 'retainedStatutoryBodySha256': 'd2aa3cd5d60e0f566711dd53a54608f42f67de2e506f8184954be970dfe81940'}, 'rows': [(5, 'heading:5', 'subsection:3', '.—', 'heading', {}), (12, 'heading:10', 'subsection:8', '.—', 'heading', {}), (22, 'heading:19', 'paragraph:17', '.—', 'heading', {}), (29, 'heading:24', 'paragraph:22', '.—', 'heading', {}), (37, 'heading:29', 'subsection:27', '.—', 'heading', {}), (46, 'content:37', 'paragraph:35', '.', 'content', {})], 'date': (45, 'date:38', 'content:37', {'date': '1998-10-01'})}}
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
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'kind':'exact-nonlexical-heading-tail-or-date-closing-period'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only these exact nonlexical source leaves. No lexical heading, statutory prose, other source/date, generic punctuation or namespace exemption.'}
def date_check(source,mapping,values):
 n,nodes,leaves=bind(source);index,node,parent,attrs=BOUND[n]['date'];expected=[{'sourceLeafId':index,'sourceText':'October 1, 1998','sourceDateISO':'1998-10-01','sourceAttribute':'date','rendering':'ISO-8601-calendar-date'}];assert mapping.get('sourceDateTranslationChecks')==expected
 leaf=leaves[index];assert leaf['text']=='October 1, 1998' and leaf['sourceParentTag']=='date' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}date',attrs) and attrs=={'date':'1998-10-01'}
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert values[pos]=='1998-10-01' and mapping['expectedNumericReferences'][pos]==[1998,10,1]
 return 1
