"""Two exact Title13 trees: historical5USC837 reference, one date-closing period and Sep30,1990/1995 ISO dates only."""
import hashlib,json,re
PIN='c749837c3900a582690bf55dbd5f8b10a633c630'
BOUND={91: {'sourceId': 'us-usc-t13-s91-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s91', 'sourceSectionXMLSha256': 'baf8f1bbae55ceb2f6bf0d3e4c070717475675746bab0d23d63b6055cda84e35', 'sourceBodySha256': '03593879c69c7f2f36dd95195f6dea7a812258fc270d32f19d42f3b1163eecce', 'sourceProjectionSha256': 'b6e2a87a174ce9a88e28c80e3199a6a027b1e68353c8e200e19834217f68434d', 'allSourceLeafRecordsSha256': 'bfb4d748c837af5b25e427d34d2d1569f25aa7ae85e7b00bd60804161487872b', 'sourceNodesSha256': '59eddc0855060dadb4ea81470af99a98d2e98dda798ca6f650631e482c30bca8', 'preserved': {'47': '.'}, 'dates': [{'sourceLeafId': 29, 'sourceText': 'September 30, 1990', 'sourceDateISO': '1990-09-30', 'sourceAttribute': 'date', 'rendering': 'ISO-8601-calendar-date'}, {'sourceLeafId': 46, 'sourceText': 'September 30, 1995', 'sourceDateISO': '1995-09-30', 'sourceAttribute': 'date', 'rendering': 'ISO-8601-calendar-date'}]}, 24: {'sourceId': 'us-usc-t13-s24-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s24', 'sourceSectionXMLSha256': '53681165d5a44e89479288ed1573d0415100584bb430b4fb63f29ce28c9b3aad', 'sourceBodySha256': 'fd6ef0a987e240ad17326ad87a8204cba55905392fd3695e6fe3d8e91affda3e', 'sourceProjectionSha256': '0b2b4294a41b471860adc7429fd60972893ece8a45c06743d3dcd8d9c7c62bf4', 'allSourceLeafRecordsSha256': 'abbb5701c6ddcd1dc7ec534892e86ea9868da87c6d35e3870679c98f76fe4459', 'sourceNodesSha256': '5678dd47d013fc393970dea511edfe8a7c2aa8a55df4d2f736e704666e23f11b', 'preserved': {'18': '5 U.S.C. 837'}, 'dates': []}}
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def bind(source,mapping):
 from us_reference_review import source_nodes
 d=source['document'];n=int(d['sourceIdentifier'].rsplit('/s',1)[1]);assert n in BOUND;row=BOUND[n]
 assert d['sourceIdentifier']==row['sourceIdentifier'] and d['codeTitle']==13 and d['documentLanguage']=='en'
 assert source['sourcePublishedCommit']==mapping['sourcePublishedCommit']==PIN and source['sourceRepository']==mapping['sourceRepository']=='world-law-us-02'
 assert d['sourceAdapter']==mapping['sourceAdapter']=='uslm-section-text-v12-title13' and d['sourceSha256']=='6bacc3f098e6536c37ffb6565769f7ccce7449a56b8a6f11cdf33765ec3aa75e'
 assert d['sourceSectionXMLSha256']==row['sourceSectionXMLSha256'] and d['retainedStatutoryBodySha256']==row['sourceBodySha256'] and d['retainedStatutoryBodyNonWhitespaceCharacters']>0
 assert sha(source['originalSourceProjectionHtml'].encode())==row['sourceProjectionSha256'] and sha(canonical(source['leaves']))==row['allSourceLeafRecordsSha256'] and sha(canonical(source_nodes(source)))==row['sourceNodesSha256']
 assert mapping['sourceId']==row['sourceId'] and set(mapping['translations'])=={'ko','ja','zh','es','de','fr','ru','pt'} and mapping.get('sourceDateTranslationChecks',[])==row['dates']
 return row,{str(x['id']):i for i,x in enumerate(source['leaves'])}
def preserved(source,mapping):
 row,pos=bind(source,mapping);assert mapping['preservedSourceReferenceLeaves']==row['preserved']
 for key,value in row['preserved'].items():
  assert source['leaves'][pos[key]]['text']==value and all(values[pos[key]]==value for values in mapping['translations'].values())
 return dict(row['preserved']),{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':row['sourceSectionXMLSha256'],'sourceBodySha256':row['sourceBodySha256'],'sourceProjectionSha256':row['sourceProjectionSha256'],'allSourceLeafRecordsSha256':row['allSourceLeafRecordsSha256'],'sourceNodesSha256':row['sourceNodesSha256'],'preservedLeaves':row['preserved'],'scope':'Only section91 period immediately after the September30,1995 date, and section24 literal historical5USC837 bounded by TravelExpenseAct1949section4 and rate cap. No modern5704 replacement, ordinary prose copying or other source permission.'}
def date_check(source,mapping,values):
 from us_reference_review import source_nodes
 row,pos=bind(source,mapping);assert row['sourceIdentifier']=='/us/usc/t13/s91' and len(row['dates'])==2;nodes=source_nodes(source);expected=[list(map(int,re.findall(r'\d+',x['text']))) for x in source['leaves']]
 for item in row['dates']:
  key=str(item['sourceLeafId']);leaf=source['leaves'][pos[key]];assert leaf['text']==item['sourceText'] and leaf['sourceParentTag']=='date' and nodes[leaf['sourceParentNode']][2]=={'date':item['sourceDateISO']} and values[pos[key]]==item['sourceDateISO'];expected[pos[key]]=list(map(int,item['sourceDateISO'].split('-')))
 assert mapping['expectedNumericReferences']==expected
 return 2
