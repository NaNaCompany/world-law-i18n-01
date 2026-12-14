"""Narrow source-bound quantity checks supplement actual LLM semantic review."""
import re
from us_section_projection import PIN

def check(source,mapping,language,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s213':return 0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceAdapter']=='uslm-section-text-v1'
 positions=[i for i,x in enumerate(source['leaves']) if x['id']==3];assert len(positions)==1;i=positions[0]
 assert source['leaves'][i]['text']=='For preparation and editing an annual appropriation of $6,500 is authorized to carry out the purposes of sections 202 and 203 of this title.'
 expected={
 'ko':('$6,500','연간','수권'),
 'ja':('$6,500','年間','授権'),
 'zh':('$6,500','每年','授权'),
 'es':('$6.500','anual','autoriza'),
 'de':('6.500 US-Dollar','jährliche','zugelassen'),
 'fr':('6 500 dollars des États-Unis','annuelle','autorisée'),
 'ru':('6 500 долларов США','ежегодное','разрешается'),
 'pt':('6 500 dólares dos Estados Unidos','anual','autorizada')}
 amount,annual,authority=expected[language];text=values[i]
 assert text.count(amount)==1 and annual in text and authority in text
 assert sorted(int(x) for x in re.findall(r'\d+',text.replace(amount,'')))==[202,203]
 assert mapping['semanticReview']['sourceUSMonetaryAmountUSD']==6500
 return 1

def check_legislative_procedure(source,language,values):
 identifier=source['document']['sourceIdentifier'];result={'sixDayProcedure':0,'twoThirdsEachHouse':0,'twoDistinctSavingsExceptions':0}
 if identifier not in {'/us/usc/t1/s106','/us/usc/t1/s106a','/us/usc/t1/s109'}:return result
 assert source['sourcePublishedCommit']==PIN
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==3);original=source['leaves'][position]['text'];text=values[position]
 if identifier=='/us/usc/t1/s106':
  assert 'During the last six days of a session' in original and 'upon the order of Congress by concurrent resolution.' in original
  six={'ko':'마지막 엿새','ja':'最後の六日間','zh':'最后六天','es':'últimos seis días','de':'letzten sechs Tage','fr':'six derniers jours','ru':'последние шесть дней','pt':'últimos seis dias'}[language]
  concurrent='resolución concurrente' if language=='es' else 'concurrent resolution'
  assert six in text and concurrent in text and 'engrossed bill or resolution' in text and 'enrolled bill or joint resolution' in text
  result['sixDayProcedure']=1
 if identifier=='/us/usc/t1/s106a':
  assert 'approved by two-thirds of both Houses of Congress' in original and 'in whichsoever House it shall last have been so approved' in original
  fraction={'ko':'양원 각각에서 삼분의 이','ja':'両院それぞれの三分の二','zh':'两院各以三分之二','es':'dos tercios de cada Cámara','de':'zwei Dritteln jeder der beiden','fr':'deux tiers de chacune des deux','ru':'двумя третями каждой','pt':'dois terços de cada uma'}[language]
  assert fraction in text;result['twoThirdsEachHouse']=1
 if identifier=='/us/usc/t1/s109':
  assert original.count('unless')==2 and 'unless the repealing Act shall so expressly provide' in original and 'unless the temporary statute shall so expressly provide' in original
  exception,negative,repeal,temporary={
   'ko':('명시적으로 그렇게 규정한 경우를 제외하고','면제하거나 소멸시키는 효력을 갖지 않는다','폐지법이','그 한시법이'),
   'ja':('その旨の明文の定めがある場合を除き','効力を有しない','廃止する法律','その時限法'),
   'zh':('有明文规定','不具有免除或消灭','废止该法的法律','该临时法律'),
   'es':('salvo que','no tendrá el efecto','ley derogatoria','propia ley temporal'),
   'de':('sofern','bewirkt nicht','das aufhebende Gesetz','das befristete Gesetz'),
   'fr':('sauf disposition expresse','n’a pas pour effet','loi abrogative','cette loi temporaire'),
   'ru':('прямо не предусматривает иного','не освобождает','отменяющий закон','сам временный закон'),
   'pt':('salvo disposição expressa','não produz o efeito','lei revogatória','própria lei temporária')}[language]
  assert text.count(exception)==2 and text.count(negative)==2 and repeal in text and temporary in text
  result['twoDistinctSavingsExceptions']=1
 return result

def check_appropriation_title_month(source,language,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s105':return 0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceAdapter']=='uslm-section-text-v1'
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==3)
 assert source['leaves'][position]['text']=='The style and title of all Acts making appropriations for the support of Government shall be as follows: “An Act making appropriations (here insert the object) for the year ending September 30 (here insert the calendar year).”'
 month={'ko':'구월','ja':'九月','zh':'九月','es':'septiembre','de':'September','fr':'septembre','ru':'сентября','pt':'setembro'}[language]
 assert values[position].count(month)==1 and re.findall(r'\d+',values[position])==['30']
 return 1

def check_code_edition_interval(source,language,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s202':return 0
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceAdapter']=='uslm-section-text-v1'
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==16)
 assert 'In the case of each code new editions shall not be published oftener than once in each five years.' in source['leaves'][position]['text']
 bound={
 'ko':'오년에 한 번보다 더 자주 간행하여서는 안 된다',
 'ja':'五年に一度を超える頻度で刊行してはならない',
 'zh':'不得超过每五年一次',
 'es':'no se publicarán con una frecuencia superior a una vez cada cinco años',
 'de':'dürfen nicht häufiger als einmal in jeweils fünf Jahren veröffentlicht werden',
 'fr':'ne doivent pas être publiées plus d’une fois tous les cinq ans',
 'ru':'не должны публиковаться чаще одного раза в пять лет',
 'pt':'não deverão ser publicadas mais de uma vez a cada cinco anos'}[language]
 assert values[position].count(bound)==1
 return 1

def check_code_evidence_distinction(source,language,values):
 if source['document']['sourceIdentifier']!='/us/usc/t1/s204':return 0
 assert source['sourcePublishedCommit']==PIN
 positions={x['id']:i for i,x in enumerate(source['leaves'])}
 for index in [6,13]:assert 'establish prima facie' in source['leaves'][positions[index]]['text']
 assert 'whenever titles of such Code shall have been enacted into positive law' in source['leaves'][positions[8]]['text'] and 'legal evidence' in source['leaves'][positions[8]]['text']
 prima,positive,legal={
 'ko':('일응 입증','실정법으로 제정된 경우','법률상 증거'),
 'ja':('一応立証','実定法として制定されている場合','法律上の証拠'),
 'zh':('初步证明','已制定为实定法','法律证据'),
 'es':('prima facie','se hayan promulgado como derecho positivo','prueba legal'),
 'de':('prima facie','als positives Recht erlassen worden sind','gesetzliches Beweismittel'),
 'fr':('prima facie','ont été adoptés en droit positif','preuve légale'),
 'ru':('(prima facie)','приняты в качестве позитивного права','юридическим доказательством'),
 'pt':('prima facie','tenham sido promulgados como direito positivo','prova legal')}[language]
 for index in [6,13]:assert values[positions[index]].count(prima)==1
 assert positive in values[positions[8]] and legal in values[positions[8]]
 return 1
