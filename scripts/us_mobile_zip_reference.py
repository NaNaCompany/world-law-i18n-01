"""Only two fixed nonlexical heading tails in own Title4section120."""
from us_flag_review import PIN,XML
BINDINGS={'120': {'hashes': {'sourceSectionXMLSha256': '942ea1fde4c3aa906b899e95e6d85f8a76dbc0396de4ad7b9aab77ac6b5c4008', 'retainedStatutoryBodySha256': '534652bb8307c63fee21116beb3d087a61088963db5ad7c2a468630f539770f9'}, 'rows': [(5, 'heading:5', 'subsection:3'), (23, 'heading:19', 'subsection:17')]}}
def preserved(source,mapping):
 d=source['document'];cases={'/us/usc/t4/s120':'120'};assert d['sourceIdentifier'] in cases;n=cases[d['sourceIdentifier']]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BINDINGS[n]['hashes'].items())
 requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):'.—' for i,node,parent in BINDINGS[n]['rows']}
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
 for index,node,parent in BINDINGS[n]['rows']:
  leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':index,'kind':'exact-heading-tail-separator','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BINDINGS[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BINDINGS[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only two exact heading tails in fixed120. No title/heading words, statutory prose, citations, dates, general punctuation or namespaces waived.'}
