"""Only eleven punctuation leaves and one source-dated Jan1,2012 leaf in three immutable Title13 trees; no generic copying/date rule."""
import hashlib,json,re
PIN='c749837c3900a582690bf55dbd5f8b10a633c630'
BOUND={23: {'sourceId': 'us-usc-t13-s23-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s23', 'sourceSectionXMLSha256': '7d818df3701098f889cb0da662135cb0b887764e65683a4f4be427340cbeb539', 'sourceBodySha256': 'edc174cbbbeebaf1a76308937674bc2190c89c93d11739c065d7afd999c8a0b1', 'sourceProjectionSha256': 'b50b3c9867f5ef08182668c425be1ea8ca964f6dbe350d0f63e5b542a8e9652a', 'allSourceLeafRecordsSha256': '55cfa2e658289a6c45ef2411bfa88c28ca3a959264e62ccd7d2005198aca50d8', 'sourceNodesSha256': '120b2090981e847f3c41b822fa41d58171f1769aef3b5e620cad67e929b72ad1', 'preserved': {'13': '.'}, 'date': None}, 401: {'sourceId': 'us-usc-t13-s401-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s401', 'sourceSectionXMLSha256': '2a45c08b98273e57c63ae8464af1dde1eadfa01ae8bfa577e84ddf0a56a4edbf', 'sourceBodySha256': 'b623ac3ba7da88f40fd72cde77c6eb3613484f542bbf1c13b16c29ca8e2b614d', 'sourceProjectionSha256': '7bbc94b4d8c55a082b5bd278cdbec86af5864a100f8c442c7cde5f2fa8c94269', 'allSourceLeafRecordsSha256': 'a5cb34bba0cd12ff1cbc3209af433094713cd72b67a4e60648a60b3d1abcf36e', 'sourceNodesSha256': 'c7dedbc9218f9d5675dcc94b055bd7b092ecc37dd360df13c118bcc1084d1ff9', 'preserved': {'5': '.—', '12': '.—', '19': '.—'}, 'date': None}, 21: {'sourceId': 'us-usc-t13-s21-pl119-154-6bacc3f098e6', 'sourceIdentifier': '/us/usc/t13/s21', 'sourceSectionXMLSha256': 'a1e7323781efe4fc923ff47c54816a50f5a9c5248003735ee8c0221511b2ed74', 'sourceBodySha256': 'a8fc656a973fd7b021732117912a68dbbd906f5e75f100d5acd340c7facd9255', 'sourceProjectionSha256': '64e23f6bf3ae198a1a46da5450bd913377d98d18d7583c87a22b04dd2d4a9170', 'allSourceLeafRecordsSha256': 'e401e4bd63b85d1591ce5e28783c902e74b8d84d8704de6822fe195e55826757', 'sourceNodesSha256': '4e99e221b0fbd1c31f769ce7041796a570b675295ae424a37946d7e21b458d11', 'preserved': {'8': '.—', '15': '.—', '26': '.—', '35': '.—', '42': '.—', '49': '.—', '57': '.—'}, 'date': {'sourceLeafId': 28, 'sourceText': 'January 1, 2012', 'sourceDateISO': '2012-01-01', 'sourceAttribute': 'date', 'rendering': 'ISO-8601-calendar-date'}}}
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
 assert mapping['sourceId']==row['sourceId'] and set(mapping['translations'])=={'ko','ja','zh','es','de','fr','ru','pt'}
 assert mapping.get('sourceDateTranslationChecks',[])==([row['date']] if row['date'] else [])
 return row,{str(x['id']):i for i,x in enumerate(source['leaves'])}
def preserved(source,mapping):
 row,pos=bind(source,mapping);assert mapping['preservedSourceReferenceLeaves']==row['preserved']
 for key,value in row['preserved'].items():
  assert source['leaves'][pos[key]]['text']==value
  assert all(values[pos[key]]==value for values in mapping['translations'].values())
 return dict(row['preserved']),{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':row['sourceSectionXMLSha256'],'sourceBodySha256':row['sourceBodySha256'],'sourceProjectionSha256':row['sourceProjectionSha256'],'allSourceLeafRecordsSha256':row['allSourceLeafRecordsSha256'],'sourceNodesSha256':row['sourceNodesSha256'],'preservedLeaves':row['preserved'],'scope':'Only the fixed section23 closing period and section401/21 seven-plus-three heading separators in exact source-bound trees; no ordinary statutory words, namespace widening or other punctuation may be copied.'}
def date_check(source,mapping,values):
 row,pos=bind(source,mapping);assert row['date'] and row['sourceIdentifier']=='/us/usc/t13/s21'
 leaf=source['leaves'][pos['28']];assert leaf['text']=='January 1, 2012' and leaf['sourceParentTag']=='date' and values[pos['28']]=='2012-01-01'
 expected=[list(map(int,re.findall(r'\d+',x['text']))) for x in source['leaves']];expected[pos['28']]=[2012,1,1];assert mapping['expectedNumericReferences']==expected
 return 1
