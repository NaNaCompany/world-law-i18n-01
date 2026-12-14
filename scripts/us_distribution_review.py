"""Source-bound checks for written quantities and the six encountered rules.

These checks supplement generating-LLM semantic review; they do not certify
human legal acceptance, present force, or the actual administration of quotas.
"""
import re
from us_section_projection import PIN,XML_SHA

PHRASES={
'207':{
'ko':['스무 부씩','joint resolution'],'ja':['二十部ずつ','joint resolution'],'zh':['二十份单行本','joint resolution'],'es':['veinte ejemplares','joint resolution'],'de':['zwanzig Einzelblattexemplare','joint resolution'],'fr':['vingt exemplaires','joint resolution'],'ru':['двадцать экземпляров','joint resolution'],'pt':['vinte exemplares','joint resolution']},
'208':{lang:['204–207','concurrent resolution'] for lang in ['ko','ja','zh','es','de','fr','ru','pt']},
'209':{
'ko':['그 발행 표시','원본에 대한 확정적 증거'],'ja':['同局の発行表示','原本の確定的証拠'],'zh':['带有其出版标记','原本的终局性证据'],'es':['su pie de imprenta','prueba concluyente del original'],'de':['dessen Druckvermerk','unwiderlegbarer Beweis für das Original'],'fr':['sa mention d’édition','preuve irréfragable de l’original'],'ru':['его выходные данные','неопровержимым доказательством оригинала'],'pt':['sua indicação editorial','prova conclusiva do original']},
'210':{
'ko':['인쇄하거나 배포할 필요가 없다'],'ja':['印刷又は頒布する必要はない'],'zh':['无须印刷或分发'],'es':['no será necesario imprimir ni distribuir'],'de':['keine Einzelblatt- oder Broschürenexemplare','gedruckt oder verteilt werden müssen'],'fr':['il n’est pas nécessaire d’imprimer ni de distribuer'],'ru':['нет необходимости печатать или распространять'],'pt':['não será necessário imprimir nem distribuir']},
'211':{
'ko':['각 간행물 열 부씩','위원 수의 열 배','제본 부본 한 부씩'],'ja':['それぞれ十部ずつ','委員数の十倍','製本部本一部ずつ'],'zh':['各印刷、出版和分发十份','成员人数的十倍','装订副本一份'],'es':['diez ejemplares de cada','diez veces','un ejemplar encuadernado'],'de':['jeweils zehn Exemplare','Zehnfachen der Mitgliederzahl','ein gebundenes Exemplar'],'fr':['dix exemplaires','dix fois','un exemplaire relié'],'ru':['по десять экземпляров','десятикратному числу','по одному переплетённому экземпляру'],'pt':['dez exemplares','dez vezes','um exemplar encadernado']},
'212':{
'ko':['상원의원 또는 하원의원은 자신의 재임 기간 중 본 조에 따라 여기에 열거된 각 권을 한 부 넘게 받을 수 없다'],'ja':['上院議員又は下院議員は、その在職期間中、本条に基づき、ここに列挙する各巻について一部を超えて受領してはならない'],'zh':['任何参议员或众议员在其任职期间，依据本条领取这里所列每种卷册的数量不得超过一份'],'es':['ningún senador o representante recibirá, durante su período de servicio y en virtud de esta sección, más de un ejemplar'],'de':['kein Senator oder Abgeordneter während seiner Amtszeit aufgrund dieses Abschnitts mehr als ein Exemplar'],'fr':['aucun sénateur ou représentant ne reçoive, au cours de son mandat et au titre du présent article, plus d’un exemplaire'],'ru':['ни один сенатор или представитель в течение срока своей службы не должен получать по настоящему разделу более одного экземпляра'],'pt':['nenhum senador ou representante receberá, durante seu período de serviço e nos termos desta seção, mais de um exemplar']}}

def check(source,language,values):
 identifier=source['document']['sourceIdentifier'];numbers={f'/us/usc/t1/s{n}':n for n in PHRASES}
 if identifier not in numbers:return {}
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 number=numbers[identifier];index={'207':3,'208':3,'209':3,'210':5,'211':5,'212':7}[number]
 position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);original=source['leaves'][position]['text'];target=values[position]
 anchors={'207':['twenty copies','each public Act and joint resolution'],'208':['201, 202, 204–207','concurrent resolution'],'209':['bearing its imprint','conclusive evidence of the original'],'210':['no slip or pamphlet copies','need be printed or distributed'],'211':['ten copies of each','ten times the number','one bound copy of each'],'212':['no Senator or Representative during his term of service','more than one copy each']}
 assert all(term in original for term in anchors[number])
 for phrase in PHRASES[number][language]:
  if re.match('[A-Za-zÀ-ÿ]',phrase):assert len(re.findall(r'(?<![A-Za-zÀ-ÿ])'+re.escape(phrase)+r'(?![A-Za-zÀ-ÿ])',target))==1,(number,language,phrase)
  else:assert target.count(phrase)==1,(number,language,phrase)
 return {number:1}
