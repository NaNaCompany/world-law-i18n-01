"""Only exact four citation-closing periods in fixed Vice-President/Domestic/Admin sources."""
from us_title3_projection import PIN,XML_SHA
BOUND={'106': {'hashes': {'sourceSectionXMLSha256': 'e9141fdc91460f8429e54a728f495834b4dc58fdfef87b463add17375012d753', 'retainedStatutoryBodySha256': '5de56788c612842e5877c8fbab89f9ed06e5dc5f5e78c4e73f7e40921f99e3bc'}, 'rows': [(36, 'content:27', 'paragraph:25', '.', 'content', {})]}, '107': {'hashes': {'sourceSectionXMLSha256': 'd50ab2ab1f522577308465376a2645546f4ed55fa87bee35b834aad57ed721d3', 'retainedStatutoryBodySha256': 'deef96b20ca3bf54e4c33b4605abb84c8f65d45fa0b797b574e5306f41506bc8'}, 'rows': [(30, 'content:23', 'paragraph:21', '.', 'content', {}), (57, 'content:44', 'subparagraph:42', '.', 'content', {}), (66, 'content:49', 'paragraph:47', '.', 'content', {})]}}
def preserved(source,mapping):
 d=source['document'];n=d['sourceIdentifier'].rsplit('s',1)[-1];assert n in BOUND and d['sourceIdentifier']=='/us/usc/t3/s'+n and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND[n]['hashes'].items())
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag,attrs in BOUND[n]['rows']};rows=[]
 for index,node,parent,text,tag,attrs in BOUND[n]['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,attrs)
  pos=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert source['leaves'][pos-1]['sourceParentTag']=='ref'
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'immediatelyPrecedingReferenceLeaf':source['leaves'][pos-1]['id'],'kind':'exact-citation-closing-period'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only four exact citation-closing periods. No lexical heading, statutory prose, other source/date, generic punctuation or namespace exemption.'}
