"""One exact closing period after the section146 cross-reference in fixed section143."""
from us_flag_review import PIN,XML
TREE='9cbe2a1e1e111f1a77b3a0262f114174d323852ede83775342f1b60e0fde01f1'
BODY='195b0689f56dbc8266cd87c3aecaf9ffb8eab004b371307453ce9b5eba6c5527'
def preserved(source,mapping):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t4/s143' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml' and d['sourceSectionXMLSha256']==TREE and d['retainedStatutoryBodySha256']==BODY
 requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={'11':'.'}
 from us_reference_review import source_nodes
 nodes=source_nodes(source);p={x['id']:i for i,x in enumerate(source['leaves'])};period=source['leaves'][p[11]];ref=source['leaves'][p[10]]
 assert nodes['content:8']==('subsection:6','{http://xml.house.gov/schemas/uslm/1.0}content',{})
 assert nodes['ref:10']==('content:8','{http://xml.house.gov/schemas/uslm/1.0}ref',{'href':'/us/usc/t4/s146'})
 assert ref['text']=='section 146 of this title' and ref['sourceParentNode']=='ref:10' and ref['sourceParentTag']=='ref'
 assert period['text']=='.' and period['sourceParentNode']=='content:8' and period['sourceParentTag']=='content' and p[11]==p[10]+1
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':TREE,'sourceBodySha256':BODY,'preservedLeaves':[{'sourceLeafId':11,'kind':'exact-section146-reference-closing-period','sourceTextSha256':'cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8','sourceParentNode':'content:8','sourceGrandparentNode':'subsection:6','sourceParentAttributes':{},'immediatelyPrecedingReferenceLeaf':10,'referenceHref':'/us/usc/t4/s146'}],'scope':'Only exact period11 immediately after section146 cross-reference10 within fixed Title4section143. Both cross-reference words are translated. No prose, citations, other punctuation or namespaces are waived.'}
