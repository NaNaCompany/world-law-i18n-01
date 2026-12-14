"""Narrow immutable-source bindings for the two actually encountered date leaves
and the Statutes at Large reference. No generic prose-copy or numeric override.
"""
import datetime,re
from us_section_projection import PIN,XML_SHA,Projection,sha

def source_nodes(source):
 p=Projection();p.feed(source['originalSourceProjectionHtml']);p.close();assert not p.stack
 return {node:(parent,namespace,attrs) for node,parent,namespace,attrs in p.nodes}

def preserved_citations(source,mapping):
 requested=mapping.get('preservedSourceReferenceLeaves',{})
 if not requested:return {},None
 if source['document']['sourceIdentifier'] in {'/us/usc/t13/s305','/us/usc/t13/s301'}:
  from us_title13_export_penalty_trade_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t13/s91','/us/usc/t13/s24'}:
  from us_title13_financial_employment_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t13/s23','/us/usc/t13/s401','/us/usc/t13/s21'}:
  from us_title13_workforce_exchange_confidentiality_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t13/s26':
  from us_title13_transport26_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t13/s15':
  from us_title13_lease1980_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t13/s402':
  from us_title13_402_closing_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t4/s105','/us/usc/t4/s106'}:
  from us_title4_tax_review import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s421','/us/usc/t3/s425','/us/usc/t3/s431'}:
  from us_access_safety_labor_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s412':
  from us_family_leave412_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s411':
  from us_civil_rights411_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s415','/us/usc/t3/s416'}:
  from us_warn_veterans_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s106','/us/usc/t3/s107'}:
  from us_vp_domestic_admin_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s435','/us/usc/t3/s454'}:
  from us_remedies_agencies_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s413','/us/usc/t3/s414'}:
  from us_labor_polygraph_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s401','/us/usc/t3/s417'}:
  from us_employment_scope_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s451','/us/usc/t3/s452','/us/usc/t3/s453','/us/usc/t3/s456','/us/usc/t3/s471'}:
  from us_procedure_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s108','/us/usc/t3/s114'}:
  from us_eight_short_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s105':
  from us_presidential_staff_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s124':
  from us_mobile_definitions_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s116':
  from us_mobile_scope_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s120':
  from us_mobile_zip_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t4/s119','/us/usc/t4/s126'}:
  from us_mobile_database_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t4/s122','/us/usc/t4/s123'}:
  from us_mobile_contract_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t4/s117','/us/usc/t4/s121'}:
  from us_mobile_sourcing_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier'] in {'/us/usc/t4/s110','/us/usc/t4/s111'}:
  from us_definitions_employee_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s143':
  from us_archival_cost_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s7':
  from us_flag_position_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s15':
  from us_electoral_count_reference import preserved
  return preserved(source,mapping)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s5':
  from us_title3_projection import PIN as PIN3,XML_SHA as XML3
  assert source['sourcePublishedCommit']==PIN3 and source['document']['sourceSha256']==XML3
  assert source['document']['sourceSectionXMLSha256']=='1137b226e54a63e1eca2ba91197a532ec4bf656bcf3c4db04920b3263b917646' and source['document']['retainedStatutoryBodySha256']=='cd8f4099eb499dbecc4b0ac81bbba8153362b297c0157a0d4498b4e556dde856'
  bindings=[(8,'heading:9','paragraph:7'),(15,'heading:14','paragraph:12'),(34,'heading:28','subsection:26'),(48,'heading:39','subsection:37'),(56,'heading:48','subparagraph:46'),(63,'heading:53','subparagraph:51'),(71,'heading:58','paragraph:56'),(82,'heading:67','paragraph:65'),(87,'heading:72','subparagraph:70'),(94,'heading:77','subparagraph:75'),(110,'heading:89','subparagraph:87'),(117,'heading:94','subparagraph:92'),(127,'heading:100','paragraph:98')]
  assert requested=={str(index):'.—' for index,_,_ in bindings}
  nodes=source_nodes(source);leaves={x['id']:x for x in source['leaves']};rows=[]
  for index,node,parent in bindings:
   leaf=leaves[index];assert leaf['text']=='.—' and leaf['sourceParentTag']=='heading' and leaf['sourceParentNode']==node
   assert nodes[node]==(parent,'{http://xml.house.gov/schemas/uslm/1.0}heading',{})
   rows.append({'sourceLeafId':index,'kind':'source-heading-separator-punctuation','sourceTextSha256':sha('.—'),'sourceParentNode':node,'sourceGrandparentNode':parent,'sourceParentAttributes':{}})
  return requested,{'sourcePublishedCommit':PIN3,'sourceSectionXMLSha256':source['document']['sourceSectionXMLSha256'],'sourceBodySha256':source['document']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only thirteen exact period/em-dash heading-tail leaves in this fixed Title3section5 tree. No statutory words, standalone citation prose, general punctuation or foreign-namespace exemption.'}
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 if source['document']['sourceIdentifier']=='/us/usc/t1/s112b':
  assert source['document']['sourceSectionXMLSha256']=='38219aab73b8367a1d79b2803585b61889c523ab7160d6d256bddc980bfde799'
  assert source['document']['retainedStatutoryBodySha256']=='a21ace5c4fdc612386f76e9815df489c8678c1ef8aca71bc48907bfd3950d4f7'
  expected={'52':'50 U.S.C. 3161','62':'22 U.S.C. 2151','64':'7 U.S.C. 1691','186':'50 U.S.C. 3003(4)','187':').'};assert requested==expected
  nodes=source_nodes(source);leaves={str(x['id']):x for x in source['leaves']};rows=[]
  for key,node,href in [('52','ref:47','/us/usc/t50/s3161'),('62','ref:54','/us/usc/t22/s2151'),('64','ref:55','/us/usc/t7/s1691'),('186','ref:150','/us/usc/t50/s3003/4')]:
   leaf=leaves[key];assert leaf['text']==expected[key] and leaf['sourceParentTag']=='ref' and leaf['sourceParentNode']==node and nodes[node][2]=={'href':href}
   rows.append({'sourceLeafId':int(key),'kind':'factual-Code-citation','sourceTextSha256':sha(leaf['text']),'sourceParentNode':node,'sourceParentAttributes':nodes[node][2]})
  closing=leaves['187'];assert closing['text']==').' and closing['sourceParentNode']=='content:149' and nodes['ref:150'][0]=='content:149' and nodes['content:149'][2]=={}
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==187);assert source['leaves'][position-1]['id']==186
  rows.append({'sourceLeafId':187,'kind':'closing-citation-punctuation','sourceTextSha256':sha(').'),'sourceParentNode':'content:149','immediatelyPrecedingReferenceLeaf':186})
  return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':source['document']['sourceSectionXMLSha256'],'sourceBodySha256':source['document']['retainedStatutoryBodySha256'],'preservedLeaves':rows,'scope':'Only four exact Code citation identifiers and their one immediately following closing-punctuation leaf in this fixed section. No statutory prose or general punctuation/foreign-namespace exemption.'}
 assert source['document']['sourceIdentifier']=='/us/usc/t1/s111'
 assert requested=={'6':'47 Stat. 1431'}
 leaf=next(x for x in source['leaves'] if x['id']==6);assert leaf['text']==requested['6'] and leaf['sourceParentTag']=='ref' and leaf['sourceParentNode']=='ref:6'
 attrs=source_nodes(source)['ref:6'][2];assert attrs=={'href':'/us/stat/47/1431'}
 proof={'sourcePublishedCommit':PIN,'sourceLeafId':6,'sourceTextSha256':sha(leaf['text']),'sourceParentNode':'ref:6','sourceParentAttributes':attrs,'scope':'Only the exact factual publication identifier47 Stat.1431 bound to its official source reference is preserved. No statutory prose or unrelated source leaf is exempted from translation.'}
 return requested,proof

def date_checks(source,mapping,values):
 checks=mapping.get('sourceDateTranslationChecks',[])
 if not checks:return 0
 if source['document']['sourceIdentifier']=='/us/usc/t13/s301':
  from us_title13_export_penalty_trade_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t13/s91':
  from us_title13_financial_employment_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t13/s21':
  from us_title13_workforce_exchange_confidentiality_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s421','/us/usc/t3/s425','/us/usc/t3/s431'}:
  from us_access_safety_labor_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s412':
  from us_family_leave412_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s411':
  from us_civil_rights411_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s415','/us/usc/t3/s416'}:
  from us_warn_veterans_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier'] in {'/us/usc/t3/s413','/us/usc/t3/s414'}:
  from us_labor_polygraph_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t3/s471':
  from us_procedure_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s124':
  from us_mobile_definitions_reference import date_check
  return date_check(source,mapping,values)
 if source['document']['sourceIdentifier']=='/us/usc/t4/s116':
  from us_mobile_scope_reference import date_check
  return date_check(source,mapping,values)
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 allowed={'/us/usc/t1/s111':(4,'March 3, 1933','1933-03-03'),'/us/usc/t1/s112a':(4,'January 1, 1950','1950-01-01')}
 assert source['document']['sourceIdentifier'] in allowed and len(checks)==1
 index,text,date=allowed[source['document']['sourceIdentifier']];expected={'sourceLeafId':index,'sourceText':text,'sourceDateISO':date,'sourceAttribute':'date','rendering':'ISO-8601-calendar-date'};assert checks[0]==expected
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);leaf=source['leaves'][position]
 assert leaf['sourceParentTag']=='date' and leaf['text']==text and source_nodes(source)[leaf['sourceParentNode']][2]=={'date':date}
 parsed=datetime.date.fromisoformat(date);assert values[position]==date
 assert mapping['expectedNumericReferences'][position]==[parsed.year,parsed.month,parsed.day]
 return 1

def compound_and_roman_checks(source,mapping,values):
 compound=mapping.get('sourceUSCompoundReferenceChecks',[]);roman=mapping.get('sourceUSRomanReferenceChecks',[])
 if not compound and not roman:return 0,0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 if compound:
  assert source['document']['sourceIdentifier']=='/us/usc/t1/s112a' and compound==[{'sourceLeafId':9,'sourceToken':'112b(b)(3)(A)','expectedOccurrences':1}]
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==9)
  assert source['leaves'][position]['text'].count('112b(b)(3)(A)')==1 and values[position].count('112b(b)(3)(A)')==1
 if roman:
  assert source['document']['sourceIdentifier']=='/us/usc/t1/s112' and roman==[{'sourceLeafId':3,'sourceToken':'V','expectedOccurrences':1}]
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==3);assert 'article V thereof' in source['leaves'][position]['text']
  pattern=r'(?<![A-Za-z])V(?![A-Za-z])';assert len(re.findall(pattern,source['leaves'][position]['text']))==len(re.findall(pattern,values[position]))==1
 return len(compound),len(roman)

def section112b_reference_checks(source,mapping,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s112b':return 0,0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSectionXMLSha256']=='38219aab73b8367a1d79b2803585b61889c523ab7160d6d256bddc980bfde799'
 pattern=r'\([A-Za-z0-9]+\)(?:\([A-Za-z0-9]+\))*';checked=0
 for leaf,value in zip(source['leaves'],values):
  expected=re.findall(pattern,leaf['text']);actual=re.findall(pattern,value)
  assert sorted(expected)==sorted(actual),('Parenthesized source reference changed',leaf['id'],expected,actual)
  checked+=len(expected)
 for index in [15,193]:
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);assert 'article II of the Constitution of the United States' in source['leaves'][position]['text']
  assert len(re.findall(r'(?<![A-Za-z])II(?![A-Za-z])',values[position]))==1
 return checked,2

def section204_citation_checks(source,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s204':return 0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 forms={18:['D.C. Code'],23:['U.S.C., Sup.\u2001\u2001','D.C. Code, Sup.\u2001\u2001'],28:['U.S.C.,\u2001\u2001ed.','D.C. Code, \u2000\u2000\u2000\u2000ed.']};checks=0
 for index,expected in forms.items():
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==index)
  assert re.findall('“([^”]+)”',source['leaves'][position]['text'])==expected
  for form in expected:assert values[position].count(form)==1;checks+=1
 return checks

def section3_5_reference_checks(source,values):
 if source['document']['sourceIdentifier']!='/us/usc/t3/s5':return 0
 from us_title3_projection import PIN as PIN3,XML_SHA as XML3
 assert source['sourcePublishedCommit']==PIN3 and source['document']['sourceSha256']==XML3
 assert source['document']['sourceSectionXMLSha256']=='1137b226e54a63e1eca2ba91197a532ec4bf656bcf3c4db04920b3263b917646'
 checked=0;pattern=r'\([A-Za-z0-9]+\)(?:\([A-Za-z0-9]+\))*'
 for leaf,value in zip(source['leaves'],values):
  expected=re.findall(pattern,leaf['text']);actual=re.findall(pattern,value);assert sorted(expected)==sorted(actual),('Title3section5 parenthesized reference changed',leaf['id']);checked+=len(expected)
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==103);assert '2284(b)(2)' in source['leaves'][position]['text'] and values[position].count('2284(b)(2)')==1
 assert checked==31
 return checked
