"""Draft exact-source policy for the1980lease section. Not registered in the live renderer."""
import hashlib,re
PIN='c749837c3900a582690bf55dbd5f8b10a633c630'
XML='6bacc3f098e6536c37ffb6565769f7ccce7449a56b8a6f11cdf33765ec3aa75e'
TREE='01ee531a29a829b03899e8a6823b11199621ef397a826062e555ae11f55efc55'
BODY='b90b4195f9efbf58497d7b196ffa5e9e6c6f9e39a271d7748018b723291dd94a'
PROJECTION='34c7039815f942b76c22bc4ab3ea3552925cb59ff601ea6d3e0a7004cec82d88'
DATES={'ko':'1932년 유월 30일','ja':'1932年六月30日','zh':'1932年六月30日','es':'30 de junio de 1932','de':'30. Juni 1932','fr':'30 juin 1932','ru':'30 июня 1932 года','pt':'30 de junho de 1932'}
def bind(source,mapping):
 d=source['document'];assert source['sourceRepository']==mapping['sourceRepository']=='world-law-us-02' and source['sourcePublishedCommit']==mapping['sourcePublishedCommit']==PIN
 assert d['sourceIdentifier']=='/us/usc/t13/s15' and d['codeTitle']==13 and d['documentLanguage']=='en' and d['sourceAdapter']==mapping['sourceAdapter']=='uslm-section-text-v12-title13' and d['sourceSha256']==XML and d['sourceSectionXMLSha256']==TREE and d['retainedStatutoryBodySha256']==BODY
 assert hashlib.sha256(source['originalSourceProjectionHtml'].encode()).hexdigest()==PROJECTION and mapping['sourceId']=='us-usc-t13-s15-pl119-154-6bacc3f098e6' and set(mapping['translations'])==set(DATES)
 return {x['id']:i for i,x in enumerate(source['leaves'])}
def preserved(source,mapping):
 from us_reference_review import source_nodes
 positions=bind(source,mapping);nodes=source_nodes(source);byid={x['id']:x for x in source['leaves']};assert mapping['preservedSourceReferenceLeaves']=={'9':' (','10':'47 Stat. 412'}
 assert byid[9]['text']==' (' and byid[9]['sourceParentNode']=='p:4' and byid[9]['sourceParentTag']=='p' and byid[10]['text']=='47 Stat. 412' and byid[10]['sourceParentNode']=='ref:9' and byid[10]['sourceParentTag']=='ref'
 assert byid[4]['text']=='1' and byid[4]['sourceParentNode']=='ref:5' and byid[8]['text']=='June 30, 1932' and byid[8]['sourceParentNode']=='date:8'
 assert nodes['p:4']==('content:3','{http://xml.house.gov/schemas/uslm/1.0}p',{'style':'-uslm-lc:I11','class':'indent0'})
 assert nodes['ref:9']==('p:4','{http://xml.house.gov/schemas/uslm/1.0}ref',{'href':'/us/stat/47/412'}) and nodes['ref:5']==('p:4','{http://xml.house.gov/schemas/uslm/1.0}ref',{'class':'footnoteRef','idref':'fn002010'}) and nodes['date:8']==('p:4','{http://xml.house.gov/schemas/uslm/1.0}date',{'date':'1932-06-30'})
 assert source['leaves'][positions[9]-1]['id']==8 and source['leaves'][positions[10]-1]['id']==9 and source['leaves'][positions[11]-1]['id']==10
 assert all(values[positions[4]]=='1' and values[positions[9]]==' (' and values[positions[10]]=='47 Stat. 412' for values in mapping['translations'].values())
 return {'9':' (','10':'47 Stat. 412'},{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':TREE,'sourceBodySha256':BODY,'sourceProjectionSha256':PROJECTION,'preservedLeaves':[{'sourceLeafId':9,'kind':'opening-citation-punctuation','sourceTextSha256':hashlib.sha256(b' (').hexdigest(),'sourceParentNode':'p:4','immediatelyFollowingReferenceLeaf':10},{'sourceLeafId':10,'kind':'factual-Statutes-at-Large-citation','sourceTextSha256':hashlib.sha256(b'47 Stat. 412').hexdigest(),'sourceParentNode':'ref:9','sourceParentAttributes':{'href':'/us/stat/47/412'}}],'scope':'Only two exact punctuation/Statutes at Large citation leaves in fixed historical Title13section15. Footnote1 retained separately. No prose-copy, generic date, new foreign namespace or other source permission.'}
def dates_and_numbers(source,mapping,lang,values):
 positions=bind(source,mapping);preserved(source,mapping);assert lang in DATES and values[positions[8]]==DATES[lang]
 assert mapping['expectedNumericReferences']==[list(map(int,re.findall(r'\d+',x['text']))) for x in source['leaves']]
 for leaf,value,expected in zip(source['leaves'],values,mapping['expectedNumericReferences']):assert sorted(map(int,re.findall(r'\d+',value)))==sorted(expected)
 assert '1980' in values[positions[1]] and '1980' in values[positions[11]] and '105' in values[positions[11]] and '15' in values[positions[3]] and '322' in values[positions[3]]
 return {'exact1932June30ActDate':1,'historical1980LeasePurpose':1,'source15PercentAnd105Percent':1,'exact47Stat412Citation':1,'retainedFootnote1':1}
