"""Only two fixed citation-closing periods in source108/114 of the eight-section group."""
from us_title3_projection import PIN,XML_SHA
BOUND={'108': {'hashes': {'sourceSectionXMLSha256': 'eb2a6f559ba88be3b308fe6e3981b13017b3bf58bfa7b1f3d498a3a3ebd1556f', 'retainedStatutoryBodySha256': '0ce8565baec129da038f80a5ab7386c87790c2cbd32272458a6e0314dc20019b'}, 'rows': [(15, 'content:12', 'subsection:10', '.', 'content', {})]}, '114': {'hashes': {'sourceSectionXMLSha256': '2862861ab367ddc6285b872bf4cc58192c24a9e2f8bf5a69b9cab494cc0a0dcc', 'retainedStatutoryBodySha256': 'a09c4a18b51755bea8dc339ebd206c107a0ce8a75fa210dcf447ff98cc976663'}, 'rows': [(7, 'p:4', 'content:3', '.', 'p', {'style': '-uslm-lc:I11', 'class': 'indent0'})]}}
def preserved(source,mapping):
 d=source['document'];cases={'/us/usc/t3/s108':'108','/us/usc/t3/s114':'114'};assert d['sourceIdentifier'] in cases;n=cases[d['sourceIdentifier']]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND[n]['hashes'].items())
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):text for i,node,parent,text,tag,attrs in BOUND[n]['rows']};rows=[]
 for index,node,parent,text,tag,attrs in BOUND[n]['rows']:
  leaf=leaves[index];assert leaf['text']==text and leaf['sourceParentTag']==tag and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}'+tag,attrs)
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert source['leaves'][position-1]['id']==index-1 and source['leaves'][position-1]['sourceParentTag']=='ref'
  rows.append({'sourceLeafId':index,'sourceTextSha256':sha(text),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':attrs,'immediatelyPrecedingReferenceLeaf':index-1,'kind':'exact-citation-closing-period'})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BOUND[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only fixed108 period immediately after5313 reference and fixed114 period immediately after5332 reference. No statutory prose, lexical heading, other source text, general punctuation or namespace waived.'}
