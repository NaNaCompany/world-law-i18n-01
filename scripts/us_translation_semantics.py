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
