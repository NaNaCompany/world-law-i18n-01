"""Only five fixed nonlexical heading tails in own Title4sections122/123."""
from us_flag_review import PIN,XML
BINDINGS={'122': {'hashes': {'sourceSectionXMLSha256': '97680b47f3a45cbcce2e8afb9d3f8de478f626ba834360cb5d24f0127ea34b2e', 'retainedStatutoryBodySha256': '04e97ed9852e24d7d5ca80d7813620164346049aa34705dc40fdeeb00c55269f'}, 'rows': [(5, 'heading:5', 'subsection:3'), (19, 'heading:16', 'subsection:14')]}, '123': {'hashes': {'sourceSectionXMLSha256': '60f38d6e15650e793344148b24fbe74edc8991ccf023cb52949da0fb61b4e644', 'retainedStatutoryBodySha256': '43cc1a23e40db6bacda0535721119cf86e52867340ab7b8bc1b06dac40212886'}, 'rows': [(5, 'heading:5', 'subsection:3'), (12, 'heading:10', 'subsection:8'), (19, 'heading:15', 'subsection:13')]}}
def preserved(source,mapping):
 d=source['document'];cases={'/us/usc/t4/s122':'122','/us/usc/t4/s123':'123'};assert d['sourceIdentifier'] in cases;n=cases[d['sourceIdentifier']]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BINDINGS[n]['hashes'].items())
 requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):'.—' for i,node,parent in BINDINGS[n]['rows']}
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
 for index,node,parent in BINDINGS[n]['rows']:
  leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':index,'kind':'exact-heading-tail-separator','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BINDINGS[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BINDINGS[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only two exact heading tails in fixed122 and three in fixed123. No title/heading words, statutory prose, citations, dates, general punctuation or namespaces waived.'}
