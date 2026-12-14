"""Only three fixed nonlexical heading tails in own Title4sections117/121."""
from us_flag_review import PIN,XML
BINDINGS={'117': {'hashes': {'sourceSectionXMLSha256': '94cee00708d138ce831fac034877c17e1ff38e5b39932500b63591f3e10c99d0', 'retainedStatutoryBodySha256': 'eaa1b0d688359152ca70091f3b1aa4d5ba0125db16e3e6e4285e7fa3cc4302c0'}, 'rows': [(5, 'heading:5', 'subsection:3'), (12, 'heading:10', 'subsection:8')]}, '121': {'hashes': {'sourceSectionXMLSha256': '4527ddb91403e43dc4166f79f4f0abadf6825f3a0422f76d055edb1e6e872f65', 'retainedStatutoryBodySha256': '26231f61c10095776f52e5630b2b93fbca1343e8a44de2314ea7d6b7163dba0b'}, 'rows': [(9, 'heading:5', 'subsection:3')]}}
def preserved(source,mapping):
 d=source['document'];cases={'/us/usc/t4/s117':'117','/us/usc/t4/s121':'121'};assert d['sourceIdentifier'] in cases;n=cases[d['sourceIdentifier']]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BINDINGS[n]['hashes'].items())
 requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={str(i):'.—' for i,node,parent in BINDINGS[n]['rows']}
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
 for index,node,parent in BINDINGS[n]['rows']:
  leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':index,'kind':'exact-heading-tail-separator','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BINDINGS[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BINDINGS[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only two exact heading tails in fixed117 and one exact heading tail in fixed121. No title/heading words, statutory prose, citations, dates, general punctuation or namespaces waived.'}
