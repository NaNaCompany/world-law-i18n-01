"""One exact closing period after44USC3576(e); no prose-copy or generic punctuation permission."""
import hashlib
def preserved(source,mapping):
 from us_reference_review import source_nodes
 d=source['document'];assert source['sourceRepository']==mapping['sourceRepository']=='world-law-us-02' and source['sourcePublishedCommit']==mapping['sourcePublishedCommit']=='c749837c3900a582690bf55dbd5f8b10a633c630'
 assert d['sourceIdentifier']=='/us/usc/t13/s402' and d['codeTitle']==13 and d['sourceAdapter']==mapping['sourceAdapter']=='uslm-section-text-v12-title13' and d['sourceSha256']=='6bacc3f098e6536c37ffb6565769f7ccce7449a56b8a6f11cdf33765ec3aa75e'
 assert d['sourceSectionXMLSha256']=='b8b8d1e2203121815dbcdd1b001493ace588b0fbebc64bc078a46794425422b6' and d['retainedStatutoryBodySha256']=='bf40ff2607a392d67db1fdff30163ad49f21afb5955c5296469dd4de5e2576a8'
 assert hashlib.sha256(source['originalSourceProjectionHtml'].encode()).hexdigest()=='30bc51e5f0e1b06bcdac7efcedcbf07d92d5ba25f8482d69fe1c9e131e05ceb4'
 assert mapping['sourceId']=='us-usc-t13-s402-pl119-154-6bacc3f098e6' and mapping['preservedSourceReferenceLeaves']=={'5':'.'} and set(mapping['translations'])=={'ko','ja','zh','es','de','fr','ru','pt'}
 leaves={x['id']:x for x in source['leaves']};nodes=source_nodes(source);period=leaves[5];ref=leaves[4];position=next(i for i,x in enumerate(source['leaves']) if x['id']==5)
 assert period['text']=='.' and period['sourceParentTag']=='p' and period['sourceParentNode']=='p:4' and source['leaves'][position-1]['id']==4
 assert ref['text']=='section 3576(e) of title 44' and ref['sourceParentNode']=='ref:5' and ref['sourceParentTag']=='ref'
 assert nodes['p:4']==('content:3','{http://xml.house.gov/schemas/uslm/1.0}p',{'style':'-uslm-lc:I11','class':'indent0'}) and nodes['ref:5']==('p:4','{http://xml.house.gov/schemas/uslm/1.0}ref',{'href':'/us/usc/t44/s3576/e'})
 assert all(values[position]=='.' for values in mapping['translations'].values())
 return {'5':'.'},{'sourcePublishedCommit':source['sourcePublishedCommit'],'sourceSectionXMLSha256':d['sourceSectionXMLSha256'],'sourceBodySha256':d['retainedStatutoryBodySha256'],'sourceProjectionSha256':'30bc51e5f0e1b06bcdac7efcedcbf07d92d5ba25f8482d69fe1c9e131e05ceb4','preservedLeaves':[{'sourceLeafId':5,'kind':'closing-citation-punctuation','sourceTextSha256':hashlib.sha256(b'.').hexdigest(),'sourceParentNode':'p:4','sourceGrandparentNode':'content:3','sourceParentAttributes':{'style':'-uslm-lc:I11','class':'indent0'},'immediatelyPrecedingReferenceLeaf':4,'referenceHref':'/us/usc/t44/s3576/e'}],'scope':'Only one exact standalone closing period after the translated44USC3576(e) reference in this fixed Title13section402 tree. No statutory words, general punctuation, foreign namespaces or new source approval.'}
