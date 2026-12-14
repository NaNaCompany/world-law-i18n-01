"""Exact historical5USC837 identifier in one immutable transport-contract section."""
import hashlib
PIN='c749837c3900a582690bf55dbd5f8b10a633c630'
XML='6bacc3f098e6536c37ffb6565769f7ccce7449a56b8a6f11cdf33765ec3aa75e'
TREE='ed7446249ea530158eeab306b871e2444f1450e4879e6687267adda2f8905684'
BODY='5a0c0a9b785cf42126d6c9b00e969522c7cdc4013d26b384d0edab0f297eb4cd'
PROJECTION='66d9116ec3924bf2c2bbad36f5dfffcc516cc52a2f02ab7b68abf654921fdeef'
def preserved(source,mapping):
 from us_reference_review import source_nodes
 d=source['document'];assert source['sourceRepository']==mapping['sourceRepository']=='world-law-us-02' and source['sourcePublishedCommit']==mapping['sourcePublishedCommit']==PIN
 assert d['sourceIdentifier']=='/us/usc/t13/s26' and d['codeTitle']==13 and d['documentLanguage']=='en' and d['sourceAdapter']==mapping['sourceAdapter']=='uslm-section-text-v12-title13' and d['sourceSha256']==XML and d['sourceSectionXMLSha256']==TREE and d['retainedStatutoryBodySha256']==BODY
 assert hashlib.sha256(source['originalSourceProjectionHtml'].encode()).hexdigest()==PROJECTION and mapping['sourceId']=='us-usc-t13-s26-pl119-154-6bacc3f098e6' and mapping['preservedSourceReferenceLeaves']=={'4':'5 U.S.C. 837'} and set(mapping['translations'])=={'ko','ja','zh','es','de','fr','ru','pt'}
 leaves={x['id']:x for x in source['leaves']};nodes=source_nodes(source);leaf=leaves[4];pos=next(i for i,x in enumerate(source['leaves']) if x['id']==4)
 assert leaf['text']=='5 U.S.C. 837' and leaf['sourceParentNode']=='ref:5' and leaf['sourceParentTag']=='ref' and leaf['sourceInStatutoryContent'] and leaf['role']=='translatable-text'
 assert nodes['ref:5']==('p:4','{http://xml.house.gov/schemas/uslm/1.0}ref',{'href':'/us/usc/t5/s837'}) and nodes['p:4']==('content:3','{http://xml.house.gov/schemas/uslm/1.0}p',{'style':'-uslm-lc:I11','class':'indent0'})
 assert source['leaves'][pos-1]['id']==3 and source['leaves'][pos+1]['id']==5 and 'section 4 of the Travel Expense Act of 1949, as amended (' in leaves[3]['text'] and leaves[5]['text'].startswith('). The rentals')
 assert all(values[pos]=='5 U.S.C. 837' for values in mapping['translations'].values())
 return {'4':'5 U.S.C. 837'},{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':TREE,'sourceBodySha256':BODY,'sourceProjectionSha256':PROJECTION,'preservedLeaves':[{'sourceLeafId':4,'kind':'factual-historical-Code-citation','sourceTextSha256':hashlib.sha256(b'5 U.S.C. 837').hexdigest(),'sourceParentNode':'ref:5','sourceGrandparentNode':'p:4','sourceParentAttributes':{'href':'/us/usc/t5/s837'},'immediatelyPrecedingLeaf':3,'immediatelyFollowingLeaf':5}],'scope':'Only the exact historical5USC837 citation identifier in this fixed Title13section26 tree. No update to a modern code provision, no private transport material, no general citation/prose/date/namespace exemption.'}
