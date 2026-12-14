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
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA and source['document']['sourceIdentifier']=='/us/usc/t1/s111'
 assert requested=={'6':'47 Stat. 1431'}
 leaf=next(x for x in source['leaves'] if x['id']==6);assert leaf['text']==requested['6'] and leaf['sourceParentTag']=='ref' and leaf['sourceParentNode']=='ref:6'
 attrs=source_nodes(source)['ref:6'][2];assert attrs=={'href':'/us/stat/47/1431'}
 proof={'sourcePublishedCommit':PIN,'sourceLeafId':6,'sourceTextSha256':sha(leaf['text']),'sourceParentNode':'ref:6','sourceParentAttributes':attrs,'scope':'Only the exact factual publication identifier47 Stat.1431 bound to its official source reference is preserved. No statutory prose or unrelated source leaf is exempted from translation.'}
 return requested,proof

def date_checks(source,mapping,values):
 checks=mapping.get('sourceDateTranslationChecks',[])
 if not checks:return 0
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
