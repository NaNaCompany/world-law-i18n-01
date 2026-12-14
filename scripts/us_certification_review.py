"""Five exact Title3section5 duties/limits; supplements generating-LLM review."""
from us_title3_projection import PIN,XML_SHA

RULES={
'deadline6':(9,{
'ko':['정해진 시각보다 6일 전인 날까지'],'ja':['定められた時刻の6日前に当たる日まで'],'zh':['会议规定时间前6天的日期'],'es':['6 días anterior al momento fijado'],'de':['6 Tage vor dem für das Zusammentreten der Wahlleute festgelegten Zeitpunkt'],'fr':['6 jours avant le moment fixé'],'ru':['за 6 дней до установленного времени'],'pt':['6 dias antes do momento fixado']}),
'sixOriginals':(41,{
'ko':['중복작성 원본 여섯 통'],'ja':['重複原本六通'],'zh':['六份同等原本'],'es':['seis ejemplares originales idénticos'],'de':['sechs gleichlautende Originalausfertigungen'],'fr':['six exemplaires originaux identiques'],'ru':['шесть равнозначных экземпляров-оригиналов'],'pt':['seis exemplares originais idênticos']}),
'twoCircuitOneDistrict':(99,{
'ko':['판사 두 명','판사 한 명'],'ja':['裁判官二名','裁判官一名'],'zh':['两名法官','一名法官'],'es':['dos jueces','un juez'],'de':['zwei Richtern','einem Richter'],'fr':['deux juges','un juge'],'ru':['двух судей','одного судьи'],'pt':['dois juízes','um juiz']}),
'nonapplication2284b2':(103,{
'ko':['적용하지 않는다'],'ja':['適用しない'],'zh':['不适用'],'es':['no se aplicará'],'de':['findet keine Anwendung'],'fr':['ne s’applique pas'],'ru':['не применяется'],'pt':['não se aplicará']}),
'SupremeCourtReviewMay':(120,{
'ko':['심사할 수 있다'],'ja':['審査することができる'],'zh':['可由最高法院'],'es':['podrá revisar directamente'],'de':['kann das Endurteil','überprüft werden'],'fr':['peut être réexaminé directement'],'ru':['может быть непосредственно пересмотрено'],'pt':['poderá ser revista diretamente']})}

def check(source,language,values):
 if source['document']['sourceIdentifier']!='/us/usc/t3/s5':return {}
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 assert source['document']['retainedStatutoryBodySha256']=='cd8f4099eb499dbecc4b0ac81bbba8153362b297c0157a0d4498b4e556dde856'
 anchors={'deadline6':['6 days before'],'sixOriginals':['six duplicate-originals'],'twoCircuitOneDistrict':['two judges','one judge'],'nonapplication2284b2':['2284(b)(2)','shall not apply'],'SupremeCourtReviewMay':['may be reviewed directly by the Supreme Court','granted upon petition of any party']};result={}
 for name,(index,languages) in RULES.items():
  position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);original=source['leaves'][position]['text'];assert all(t in original for t in anchors[name])
  for phrase in languages[language]:assert values[position].count(phrase)==1,(name,language,phrase)
  result[name]=1
 return result
