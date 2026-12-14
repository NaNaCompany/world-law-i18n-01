"""Only exact Title4section7 factual Code citation and closing punctuation."""
import hashlib,re
from us_flag_review import PIN,XML
TREE='6b8494979a9ce07030716866537da765c7bb62ef196f80f446b687eb08926ffe'
BODY='9dd3bdf25a50b64ec4ff5b36a5cf62daa92494e6186302c13817702fe853cc30'
def preserved(source,mapping):
 d=source['document'];assert d['sourceIdentifier']=='/us/usc/t4/s7' and source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceSectionXMLSha256']==TREE and d['retainedStatutoryBodySha256']==BODY
 assert d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml';expected={'70':'34 U.S.C. 10284','71':').'};assert mapping.get('preservedSourceReferenceLeaves')==expected
 from us_reference_review import source_nodes
 nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};p={x['id']:i for i,x in enumerate(source['leaves'])}
 assert nodes['ref:56']==('content:55','{http://xml.house.gov/schemas/uslm/1.0}ref',{'href':'/us/usc/t34/s10284'})
 assert nodes['content:55']==('paragraph:53','{http://xml.house.gov/schemas/uslm/1.0}content',{})
 assert leaves[69]['text'].endswith('Act of 1968 (') and leaves[69]['sourceParentNode']=='content:55' and p[70]==p[69]+1 and p[71]==p[70]+1
 assert leaves[70]['text']==expected['70'] and leaves[70]['sourceParentTag']=='ref' and leaves[70]['sourceParentNode']=='ref:56'
 assert leaves[71]['text']==expected['71'] and leaves[71]['sourceParentTag']=='content' and leaves[71]['sourceParentNode']=='content:55'
 rows=[{'sourceLeafId':70,'kind':'factual-Code-citation','sourceTextSha256':hashlib.sha256(expected['70'].encode()).hexdigest(),'sourceParentNode':'ref:56','sourceParentAttributes':{'href':'/us/usc/t34/s10284'}},{'sourceLeafId':71,'kind':'closing-citation-punctuation','sourceTextSha256':hashlib.sha256(expected['71'].encode()).hexdigest(),'sourceParentNode':'content:55','immediatelyPrecedingReferenceLeaf':70}]
 return expected,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':TREE,'sourceBodySha256':BODY,'preservedLeaves':rows,'scope':'Only exact factual citation34USC10284 leaf70 and immediately following closing parenthesis/period leaf71 bound to fixed Title4section7/sourceXML/tree/body/parent/attrs/href/leaforder. No statutory prose, general punctuation or foreign namespace waived.'}
def reference_checks(source,values):
 if source['document']['sourceIdentifier']!='/us/usc/t4/s7':return 0,0
 preserved(source,{'preservedSourceReferenceLeaves':{'70':'34 U.S.C. 10284','71':').'}})
 p={x['id']:i for i,x in enumerate(source['leaves'])};pattern=r'\([A-Za-z0-9]+\)(?:\([A-Za-z0-9]+\))*';count=0
 for leaf,value in zip(source['leaves'],values):
  expected=re.findall(pattern,leaf['text']);assert sorted(expected)==sorted(re.findall(pattern,value));count+=len(expected)
 assert count==20 and 'subsection (i)' in source['leaves'][p[5]]['text']
 assert re.search(r'title I of the Omnibus',source['leaves'][p[69]]['text']) and len(re.findall(r'(?<![A-Za-z])I(?![A-Za-z])',values[p[69]]))==1
 assert values[p[70]]=='34 U.S.C. 10284' and values[p[71]]==').'
 return 20,1
