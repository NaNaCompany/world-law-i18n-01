"""Exact section305 separators and numeric footnote; section301 historical1981 date only."""
import hashlib,json,re
PIN='c749837c3900a582690bf55dbd5f8b10a633c630'
BOUND={305: {'sourceId': 'us-usc-t13-s305-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s305', 'sourceSectionXMLSha256': '8694f5c6105223a3b49a58cd9e7c308390f1f9818671825667377694ec33280a', 'sourceBodySha256': '36dace5ac26ef18f21933bad97e7895b298d276ecec5283beab981b3d7d33451', 'sourceProjectionSha256': '56f7c3c307f2320e027681649f560c2bc7bbfbeb8b729b49898fda2581cbcf9b', 'allSourceLeafRecordsSha256': 'ce8e2ca6a00865dcc2382556df4516b96d08f0da73a2dc56da590d5a731497fb', 'sourceNodesSha256': 'd2b6336bfde0be135a539b1901426b1b0c2509546830a4137fb5ceb0deee41b7', 'preserved': {'8': '.—', '15': '.—', '22': '.—', '41': '.—', '51': '.—', '58': '.—', '65': '.—', '79': '.—', '86': '.—', '97': '.—', '104': '.—', '116': '.—', '123': '.—', '106': '1'}, 'dates': []}, 301: {'sourceId': 'us-usc-t13-s301-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s301', 'sourceSectionXMLSha256': '9d8d7a18a093fcb6345f47a384b5a2e498aaeeee8df30423dccbfe3dd323e62a', 'sourceBodySha256': '881214442dc9c72443f777b7035a1b532d99a49172298ba1d218dd8effa92503', 'sourceProjectionSha256': 'aa3504ed714fea9c522a2fa280449299e2666fe9f91a6d258ae7a192a8dcfb7a', 'allSourceLeafRecordsSha256': '3fc7c3359c77394da67891ebc6e1206d02ec19ee62d5731c79be48b77840c599', 'sourceNodesSha256': 'fcff5548ed34dcd1ccfb5503092175b372d8dc3e693e0abd9ea81899071f35b5', 'preserved': {}, 'dates': [{'sourceLeafId': 73, 'sourceText': 'January 1, 1981', 'sourceDateISO': '1981-01-01', 'sourceAttribute': 'date', 'rendering': 'ISO-8601-calendar-date'}]}}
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
 return dict(row['preserved']),{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':row['sourceSectionXMLSha256'],'sourceBodySha256':row['sourceBodySha256'],'sourceProjectionSha256':row['sourceProjectionSha256'],'allSourceLeafRecordsSha256':row['allSourceLeafRecordsSha256'],'sourceNodesSha256':row['sourceNodesSha256'],'preservedLeaves':row['preserved'],'scope':'Only thirteen section305 original heading separators and numeric footnote marker1; the excluded editorial note is not reconstructed. Section301 date January1,1981 maps to exact ISO1981-01-01. No ordinary prose copying, unknown date or generic punctuation allowance.'}
def date_check(source,mapping,values):
 from us_reference_review import source_nodes
 row,pos=bind(source,mapping);assert row['sourceIdentifier']=='/us/usc/t13/s301' and len(row['dates'])==1;nodes=source_nodes(source);expected=[list(map(int,re.findall(r'\d+',x['text']))) for x in source['leaves']]
 for item in row['dates']:
  key=str(item['sourceLeafId']);leaf=source['leaves'][pos[key]];assert leaf['text']==item['sourceText'] and leaf['sourceParentTag']=='date' and nodes[leaf['sourceParentNode']][2]=={'date':item['sourceDateISO']} and values[pos[key]]==item['sourceDateISO'];expected[pos[key]]=list(map(int,item['sourceDateISO'].split('-')))
 assert mapping['expectedNumericReferences']==expected
 return 1
