"""Replay narrowly registered official incorporation proofs; no general private-work clearance."""
import hashlib,json,pathlib,xml.etree.ElementTree as ET
PIN='bc3f064ad3476eba29597fd7449e49112af6f532'
ALLOWED={
 'de-gii-telekagsa-20120625152048-e637664c94f4':'statutory-bylaw',
 'de-gii-tvmindestlohn-ger-stb-9-20260506175455-e7d1ba26ad89':'ordinance-annex',
 'de-gii-tvmindestlohn-maler-12-20260506175305-a4ae5edb59ce':'ordinance-annex',
 'de-gii-tvmindestlohn-vflughsik-4-20260506175456-a4cd8d229c3a':'ordinance-annex',
 'de-gii-tvmindestlohndachd-13-20260506175455-a933a6af44c6':'ordinance-annex',
 'de-gii-tvmindestlohngeb-ude-2024-20250131223033-44af2cc6d42d':'ordinance-annex',
 'de-gii-tvmindestlohnp-da-6-20230427213002-e3fb4b7e0592':'ordinance-annex',
 'de-gii-verdordenstat-20250305223032-27d3bbe3d850':'official-award-statute'}
def verify(root,workspace,document,entry,commit):
 identifier=document['id'];message='pending-source-kind-authority-review: exact official adoption and reproduced-scope proof required before capture'
 if commit!=PIN or ALLOWED.get(identifier)!=document['kind'] or not entry.get('ownedAdditionalKindAuthorityReviewPath'):raise SystemExit(message)
 assert root==workspace/'world-law-i18n-01' and document['repository']==entry['sourceRepository']=='world-law-de-03'
 path=(root/entry['ownedAdditionalKindAuthorityReviewPath']).resolve();assert path.is_relative_to(root/'sources');raw=path.read_bytes();sha=lambda b:hashlib.sha256(b).hexdigest();assert sha(raw)==entry['ownedAdditionalKindAuthorityReviewSha256']
 proof=json.loads(raw);assert proof['sourcePublishedCommit']==PIN and proof['sourceDocuments']==8 and {r['sourceId']:r['officialDocumentKind'] for r in proof['documents']}==ALLOWED
 rows=[r for r in proof['documents'] if r['sourceId']==identifier];assert len(rows)==1;row=rows[0]
 assert row['sourcePublishedCommit']==PIN and row['sourceSha256']==document['sourceSha256'] and row['sourceReusePolicy']==document['sourceReuseReview']['policy']=='UrhG-5-1'
 assert row['sourceLawTypeReview']==document['sourceLawTypeReview'] and row['parentSourceRelationship']==document['parentSourceRelationship']
 assert row['currentParentEditionEquivalenceCertified'] is False and row['currentLegalForceCertified'] is False and row['privateAmendmentsStandardsInsigniaArtworkOrExternalFilesCleared'] is False
 sourcepath=(workspace/row['sourceRawXmlPath']).resolve();base=(workspace/'.tools/world-law-de-20261213-batch12').resolve();assert sourcepath.is_relative_to(base);assert sha(sourcepath.read_bytes())==document['sourceSha256']
 verified=[]
 for evidence in row['evidence']:
  source=(workspace/evidence['rawXmlPath']).resolve();assert source.is_relative_to(base);data=source.read_bytes();assert sha(data)==evidence['sourceSha256'];tree=ET.fromstring(data)
  nodes=[n for n in tree.findall('norm') if n.get('doknr')==evidence['normIdentifier']];assert len(nodes)==1;node=nodes[0]
  label=node.findtext('metadaten/enbez') or node.findtext('metadaten/gliederungseinheit/gliederungsbez');assert label==evidence['normLabel']
  text=''.join(node.find('textdaten/text').itertext());assert sha(text.encode('utf-8'))==evidence['normTextSha256'] and sha(ET.tostring(node,encoding='utf-8'))==evidence['normParsedXmlSha256'] and evidence['exactMarker'] in text
  assert evidence['registeredPublishedSourceBindings'] and all(x['sourceSha256']==sha(data) for x in evidence['registeredPublishedSourceBindings'])
  verified.append({'sourceSlug':evidence['sourceSlug'],'sourceSha256':sha(data),'normIdentifier':evidence['normIdentifier'],'normLabel':label,'normTextSha256':sha(text.encode('utf-8'))})
 assert any(e['sourceSha256']==document['parentSourceRelationship']['parentSourceSha256'] for e in verified)
 return {'proofPath':path.relative_to(root).as_posix(),'proofSha256':sha(raw),'sourceId':identifier,'sourceSha256':document['sourceSha256'],'officialDocumentKind':document['kind'],'officialAdoptionOrApplicationIndependentlyVerified':True,'scope':row['verifiedNormativeReuseScope'],'sourceScopeNotice':row['sourceOriginalScopeNotice'],'authorityNorms':verified,'currentParentEditionEquivalenceCertified':False,'currentLegalForceCertified':False,'privateMaterialsCleared':False,'independentHumanLegalReview':False}
