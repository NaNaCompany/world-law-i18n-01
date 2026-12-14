"""Fixed-source VP salary adjustment: first month, nearest/tie-up rounding, fiscal date and pre-round calendar cap."""
import re
from us_title3_projection import PIN,XML_SHA
RULES={'ko': {3: ['제2편 제11장', '(b)항을 전제로', '첫 달의 시작부터'], 5: ['가장 가까운 $100의 배수', '더 높은 $100 배수', 'ECI의 가장 최근 백분율 변동', '회계연도의 첫날'], 9: ['어느 경우에도', '반올림 전에', '같은 역년']}, 'ja': {3: ['第2編第11章', '(b)項を条件として', '最初の月の初めから'], 5: ['最も近い $100 の倍数', '高い方の $100 の倍数', 'ECIの直近の百分率変動', '会計年度の初日'], 9: ['いかなる場合も', '丸め前において', '同じ暦年']}, 'zh': {3: ['第2编第11章', '在(b)款约束下', '首个月月初起'], 5: ['最接近的 $100 整数倍', '较高的 $100 整数倍', 'ECI最近一次百分比变动', '财政年度首日'], 9: ['在任何情况下', '在舍入前', '同一日历年']}, 'es': {3: ['capítulo 11 del título 2', 'Con sujeción al apartado (b)', 'comienzo del primer mes'], 5: ['múltiplo de $100 más próximo', 'múltiplo superior de $100', 'variación porcentual más reciente del ECI', 'primer día del ejercicio fiscal'], 9: ['En ningún caso', 'antes del redondeo', 'ese mismo año natural']}, 'de': {3: ['Kapitel 11 des Titels 2', 'Vorbehaltlich Absatz (b)', 'Beginn des ersten Monats'], 5: ['nächstgelegene Vielfache von $100', 'höhere Vielfache von $100', 'letzten prozentualen Veränderung des ECI', 'erste Tag des Haushaltsjahres'], 9: ['In keinem Fall', 'vor der Rundung', 'demselben Kalenderjahr']}, 'fr': {3: ['chapitre 11 du titre 2', 'Sous réserve du paragraphe (b)', 'début du premier mois'], 5: ['multiple de $100 le plus proche', 'multiple supérieur de $100', 'variation en pourcentage la plus récente de l’ECI', 'premier jour de l’exercice budgétaire'], 9: ['En aucun cas', 'avant arrondi', 'cette même année civile']}, 'ru': {3: ['главой 11 титула 2', 'С учётом подраздела (b)', 'начала первого месяца'], 5: ['ближайшей величины, кратной $100', 'ближайшей большей величины, кратной $100', 'последнему процентному изменению ECI', 'первый день финансового года'], 9: ['Ни при каких обстоятельствах', 'до округления', 'том же календарном году']}, 'pt': {3: ['capítulo 11 do título 2', 'Sob reserva do número (b)', 'início do primeiro mês'], 5: ['múltiplo de $100 mais próximo', 'múltiplo superior de $100', 'variação percentual mais recente do ECI', 'primeiro dia do exercício financeiro'], 9: ['Em caso algum', 'antes do arredondamento', 'nesse mesmo ano civil']}}
BINDING={'sourceSectionXMLSha256': '133d76f318b28ffd712393b9ee66af164f8175b669171648385bb6dbbea35e04', 'retainedStatutoryBodySha256': 'd527c9976f2d58449dc5d5b57f7adc9dab3d5716f1404d775d16c438a00c8c55'}
def check(source,lang,values):
 d=source['document']
 if d['sourceIdentifier']!='/us/usc/t3/s104':return {}
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML_SHA and d['sourceAdapter']=='uslm-section-text-v1' and all(d[k]==v for k,v in BINDING.items())
 p={x['id']:i for i,x in enumerate(source['leaves'])}
 for index,phrases in RULES[lang].items():
  for phrase in phrases:assert phrase in values[p[index]],(lang,index,phrase)
 assert source['leaves'][p[5]]['text'].count('$100')==values[p[5]].count('$100')==3
 assert source['leaves'][p[5]]['text'].count('ECI')==values[p[5]].count('ECI')==1
 assert source['leaves'][p[5]]['text'].count('704(a)(1)')==values[p[5]].count('704(a)(1)')==1
 refs=0;pattern=r'\([A-Za-z0-9]+\)(?:\([A-Za-z0-9]+\))*'
 for leaf,value in zip(source['leaves'],values):
  a=re.findall(pattern,leaf['text']);assert sorted(a)==sorted(re.findall(pattern,value)),('Changed source parenthetical reference',leaf['id']);refs+=len(a)
 return {'scopeConditions':sum(len(v) for v in RULES[lang].values()),'sourceDollarRoundingAmounts':3,'sourceECIAcronyms':1,'exact704CompoundReferences':1,'sourceParentheticalReferences':refs}
