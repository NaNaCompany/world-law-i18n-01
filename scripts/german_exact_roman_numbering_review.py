"""Exactly four Roman section-number leaves in two frozen German sources; no generic unchanged-text or proper-name exception."""
import hashlib,json
BIND={'de-gii-bbig2005-73ano-2014-20141027221015-0c55a28e87f6': {'sourceCanonicalSha256': 'a8dd6edac693696712748b4dabf1f77978d0b1856c2800ee0abd49a36f5b8e04', 'mappingCanonicalSha256': '20fc9757cc1f5386e07a2416fcdc35167220c8e87741b4fbf6650a6a31104eb2', 'labels': {'9': 'I.', '13': 'II.'}, 'sourcePublishedCommit': '7c2db4a2da173c4a3b8bfebd9c81e0ad4df51f0d'}, 'de-gii-bdo-35deutschepostagano-1999-20260506175533-4958d23f4771': {'sourceCanonicalSha256': 'fb4f60a3775e6bc57c51f179f5f30158bcff3736d81d8a0b83516bfb58a22c40', 'mappingCanonicalSha256': '7ef729d00a4b376c495258df656415cd65b9a169fd51ab785571f8bd8c12ea53', 'labels': {'8': 'I.', '13': 'II.'}, 'sourcePublishedCommit': '7c2db4a2da173c4a3b8bfebd9c81e0ad4df51f0d'}}
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(raw):return hashlib.sha256(raw).hexdigest()
def preserved_roman_labels(source,mapping,lang,values):
 ID=mapping['sourceId']
 if ID not in BIND:return {}
 b=BIND[ID];assert sha(canonical(source))==b['sourceCanonicalSha256'] and sha(canonical(mapping))==b['mappingCanonicalSha256'] and source['sourcePublishedCommit']==mapping['sourcePublishedCommit']==b['sourcePublishedCommit']
 assert source['document']['documentLanguage']=='de' and mapping['sourceAdapter']==source['document']['sourceAdapter']=='de-xml-text-structure-v1' and set(mapping['translations'])=={'ko','en','ja','zh','es','fr','ru','pt'} and lang in mapping['translations'] and values==mapping['translations'][lang]
 assert mapping['preservedNumericListLabels']==b['labels'];pos={str(x['id']):j for j,x in enumerate(source['leaves'])}
 for k,v in b['labels'].items():assert source['leaves'][pos[k]]['text']==values[pos[k]]==v and source['leaves'][pos[k]]['sourceParentTag']=='enbez'
 return dict(b['labels'])
