"""Only five fixed nonlexical heading tails and one bound numeric year in own Title4sections119/126."""
from us_flag_review import PIN,XML
BINDINGS={'119': {'hashes': {'sourceSectionXMLSha256': 'bbfd31630793679d2f9ee21f131bb27d382bc51642cc7ca82ae86b2072ca60c1', 'retainedStatutoryBodySha256': 'bd96f937b0681926fa7475ad8e337b3cfbd63a169ae92dce1eb0f05173eae812'}, 'rows': [(8, 'heading:9', 'paragraph:7'), (15, 'heading:14', 'paragraph:12'), (33, 'heading:27', 'subsection:25'), (40, 'heading:32', 'subsection:30')]}, '126': {'hashes': {'sourceSectionXMLSha256': 'd2c9d4e21202d2225a6aa44e79e02b4a06a7f76186587a94a0fed13ebb50b561', 'retainedStatutoryBodySha256': 'b8cb2b5faa4d267bc3857dcb37dfbee8b755f3bfc039e91e51e5cf7469a3ad7e'}, 'rows': [(5, 'heading:5', 'subsection:3')]}}
def preserved(source,mapping):
 d=source['document'];cases={'/us/usc/t4/s119':'119','/us/usc/t4/s126':'126'};assert d['sourceIdentifier'] in cases;n=cases[d['sourceIdentifier']]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and all(d[k]==v for k,v in BINDINGS[n]['hashes'].items())
 requested=mapping.get('preservedSourceReferenceLeaves',{});expected={str(i):'.—' for i,node,parent in BINDINGS[n]['rows']}
 if n=='126':expected['12']='1996.—'
 assert requested==expected
 from us_reference_review import source_nodes
 from us_section_projection import sha
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
 for index,node,parent in BINDINGS[n]['rows']:
  leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node and nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':index,'kind':'exact-heading-tail-separator','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
 if n=='126':
  leaf=leaves[12];assert leaf['text']=='1996.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']=='heading:10' and nodes['heading:10']==('subsection:8','{http://xml.house.gov/schemas/uslm/1.0}heading',{})
  rows.append({'sourceLeafId':12,'kind':'exact-numeric-year-heading','sourceTextSha256':sha('1996.—'),'sourceParentNode':'heading:10','sourceGrandparentNode':'subsection:8','sourceParentAttributes':{}})
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BINDINGS[n]['hashes']['sourceSectionXMLSha256'],'sourceBodySha256':BINDINGS[n]['hashes']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only four exact heading tails in fixed119, one in fixed126 and the exact numeric year1996 in fixed126 heading12. No lexical title/heading words, statutory prose, citations, dates, general punctuation or namespaces waived.'}
