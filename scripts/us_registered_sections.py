"""Dispatch only the two exact independently reviewed official release cases."""
from us_section_projection import verify as verify_title1,PIN as PIN1,XML_SHA as XML1
from us_title3_projection import verify as verify_title3,PIN as PIN3,XML_SHA as XML3
CASES={1:{'pin':PIN1,'xmlSha256':XML1,'privateDirectory':'world-law-i18n-us-title1-input','xmlFile':'title01-source.xml','inventory':'sources/incremental-source-inventory-us-title1-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title1-17usc105.json'},3:{'pin':PIN3,'xmlSha256':XML3,'privateDirectory':'world-law-i18n-us-title3-input','xmlFile':'title03-source.xml','inventory':'sources/incremental-source-inventory-us-title3-pl119-154.json','policyEvidence':'sources/reuse-policy-us-title3-17usc105.json'}}
def case(doc,pin):
 assert doc['codeTitle'] in CASES,'Unapproved source title'
 result=CASES[doc['codeTitle']];assert pin==result['pin'] and doc['sourceSha256']==result['xmlSha256'];return result
def verify(raw,doc,pin,fragment):
 case(doc,pin)
 return {1:verify_title1,3:verify_title3}[doc['codeTitle']](raw,doc,pin,fragment)
