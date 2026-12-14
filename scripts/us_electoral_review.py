"""Exact approved Title 3 temporal and written-quantity source checks."""
from us_title3_projection import PIN,XML_SHA

PHRASES={
'4':{'ko':['선거일 전에 제정된 법률로'],'ja':['選挙日の前に制定された法律により'],'zh':['选举日前制定的法律'],'es':['una ley promulgada antes del día de las elecciones'],'de':['ein vor dem Wahltag erlassenes Gesetz'],'fr':['une loi adoptée avant le jour de l’élection'],'ru':['законом, принятым до дня выборов'],'pt':['lei promulgada antes do dia da eleição']},
'6':{'ko':['일 년간 보존'],'ja':['一年間保存'],'zh':['保存一年'],'es':['conservarse durante un año'],'de':['ein Jahr lang aufbewahrt'],'fr':['être conservés pendant un an'],'ru':['храниться в течение одного года'],'pt':['ser conservados por um ano']},
'7':{'ko':['선임 후 처음 오는 십이월의 둘째 수요일 뒤 첫 화요일'],'ja':['任命後最初に来る十二月の第二水曜日の後の最初の火曜日'],'zh':['任命后紧接而来的十二月第二个星期三之后的第一个星期二'],'es':['primer martes posterior al segundo miércoles de diciembre siguiente a su nombramiento'],'de':['ersten Dienstag nach dem zweiten Mittwoch des auf ihre Ernennung nächstfolgenden Dezembers'],'fr':['premier mardi suivant le deuxième mercredi du mois de décembre suivant immédiatement leur nomination'],'ru':['первый вторник после второй среды декабря, ближайшего после их назначения'],'pt':['primeira terça-feira após a segunda quarta-feira de dezembro imediatamente posterior à sua nomeação']},
'9':{'ko':['증명서 여섯 통','서로 구별되는 두 목록','중 한 통'],'ja':['証明書六通','二つの別個の一覧','うち一通'],'zh':['六份证明书','两个独立名单','附加一份'],'es':['seis certificados','dos listas distintas','uno de los certificados'],'de':['sechs Bescheinigungen','zwei getrennte Listen','eine der Bescheinigungen'],'fr':['six certificats','deux listes distinctes','l’un des certificats'],'ru':['шесть удостоверений','два отдельных списка','одно из удостоверений'],'pt':['seis certificados','duas listas distintas','um dos certificados']}}

def check(source,language,values):
 cases={f'/us/usc/t3/s{n}':n for n in PHRASES};identifier=source['document']['sourceIdentifier']
 if identifier not in cases:return {}
 assert source['sourcePublishedCommit']==PIN and source['document']['sourceSha256']==XML_SHA
 number=cases[identifier];index=5 if number=='6' else 3;position=next(i for i,x in enumerate(source['leaves']) if x['id']==index);original=source['leaves'][position]['text'];target=values[position]
 anchors={'4':['law enacted prior to election day'],'6':['preserved for one year'],'7':['first Tuesday after the second Wednesday in December next following their appointment','laws of the State enacted prior to election day'],'9':['sign six certificates','two distinct lists','one of the certificates of ascertainment']}
 assert all(t in original for t in anchors[number])
 for phrase in PHRASES[number][language]:assert target.count(phrase)==1,(number,language,phrase)
 return {number:1}
