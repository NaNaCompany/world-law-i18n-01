"""Fifteen exact heading-tail separators in the immutable own Title3section15 tree."""
from us_title3_projection import PIN,XML_SHA
BINDINGS=[(5, 'heading:5', 'subsection:3'), (15, 'heading:14', 'paragraph:12'), (22, 'heading:19', 'paragraph:17'), (30, 'heading:24', 'subsection:22'), (40, 'heading:33', 'paragraph:31'), (57, 'heading:48', 'subparagraph:46'), (67, 'heading:57', 'clause:55'), (85, 'heading:71', 'clause:69'), (103, 'heading:86', 'clause:84'), (110, 'heading:91', 'clause:89'), (118, 'heading:96', 'subparagraph:94'), (133, 'heading:109', 'subparagraph:107'), (147, 'heading:120', 'subparagraph:118'), (162, 'heading:131', 'paragraph:129'), (169, 'heading:136', 'paragraph:134')]
BOUND={'sourceSectionXMLSha256': 'cc965179a0d8a5cae1d5d236fa34c7c63e197c4c92b89116cd66061c5ab9fa90', 'retainedStatutoryBodySha256': '07b630a54724406850fe3959cdc06e7765f428ea1e7004a2f3a85ae5ea5cd52b'}
def preserved(source,mapping):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t3/s15' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BOUND.items())
 requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):'.—' for i,node,parent in BINDINGS}
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
 for index,node,parent in BINDINGS:
  leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node
  assert nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':index,'kind':'exact-source-heading-tail-separator','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BOUND['sourceSectionXMLSha256'],'sourceBodySha256':BOUND['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only fifteen explicitly listed period/em-dash heading-tail leaves in fixed own Title3section15. No heading words, statutory sentences, general punctuation, citations or foreign namespaces are exempted from actual translation.'}
