"""Dispatch only separately reviewed immutable own-code snapshots and versions."""
from us_section_projection import verify as verify_title1,PIN as PIN1,XML_SHA as XML1
from us_title3_projection import verify as verify_title3,PIN as PIN3,XML_SHA as XML3
from us_title4_projection import verify as verify_title4,PIN as PIN4,XML_SHA as XML4
from us_title13_projection import verify as verify_title13,PIN as PIN13,XML_SHA as XML13
CASES={1:{'pin':PIN1,'xmlSha256':XML1,'adapter':'uslm-section-text-v1','privateDirectory':'world-law-i18n-us-title1-input','xmlFile':'title01-source.xml','inventory':'sources/incremental-source-inventory-us-title1-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title1-17usc105.json'},3:{'pin':PIN3,'xmlSha256':XML3,'adapter':'uslm-section-text-v1','privateDirectory':'world-law-i18n-us-title3-input','xmlFile':'title03-source.xml','inventory':'sources/incremental-source-inventory-us-title3-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title3-17usc105.json'},4:{'pin':PIN4,'xmlSha256':XML4,'adapter':'uslm-section-text-v2-omitted-xhtml','privateDirectory':'world-law-i18n-us-title4-input','xmlFile':'title04-source.xml','inventory':'sources/incremental-source-inventory-us-title4-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title4-17usc105.json'}}
CASES[13]={'pin':PIN13,'xmlSha256':XML13,'adapter':'uslm-section-text-v12-title13','privateDirectory':'world-law-i18n-us-title13-input','xmlFile':'title13-source.xml','inventory':'sources/incremental-source-inventory-us-title13-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title13-17usc105.json','sourceRepository':'world-law-us-02'}

def case(doc,pin):
 assert doc['codeTitle'] in CASES,'Unapproved source title'
 result=CASES[doc['codeTitle']];assert pin==result['pin'] and doc['sourceSha256']==result['xmlSha256']
 assert doc['structuredRendering']['renderer']==result['adapter'] and doc.get('sourceAdapter',result['adapter'])==result['adapter'],'Source title/renderer mismatch'
 return result
def verify(raw,doc,pin,fragment):
 case(doc,pin)
 return {1:verify_title1,3:verify_title3,4:verify_title4,13:verify_title13}[doc['codeTitle']](raw,doc,pin,fragment)
