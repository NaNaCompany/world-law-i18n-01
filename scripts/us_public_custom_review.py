"""Source-bound flag custom, presidential discretion and State-officer oath."""
from us_flag_review import PIN,XML
TREES={'9':'d08762f7d14b50aea67ab3e75a8bef471dfc72c6e21b61a2c663d5f46fb83448','10':'72e23b8cfe13380116715b4a1698a65b82503a3285d958186462bdd2c43f4a2e','101':'37a49a3513947e6b315faa98e549539c4b4733989966fc06ddf9cbd18a48f47e'}
BODIES={'9':'0a1c046012fd760bd866895660b24cf210c6bfe9a2e644ef1f798e54a9e63f31','10':'f916687bd6177e5789b499ba5e4552ee7e1270b84d5294b56cdf5f3acc358016','101':'d196a8648b78ba01ad4d989974c084c5739b1164bb9a2c70ab53418de3f7ace7'}
PHRASES={
'9':{'ko':['제복을 입지 않은 군인과 제대군인은 거수경례를 할 수 있다','해당하는 경우','국기가 지나가는 순간'],'ja':['制服を着用していない軍人及び退役軍人は、軍隊式の敬礼を行うことができる','該当する場合','国旗が通過する瞬間'],'zh':['未穿制服的军人和退伍军人可以行军礼','如适用','国旗经过的瞬间'],'es':['veteranos presentes que no lleven uniforme podrán','cuando proceda','momento en que pase la bandera'],'de':['Veteranen ohne Uniform dürfen','gegebenenfalls','Augenblick erfolgen, in dem die Flagge vorbeigetragen wird'],'fr':['ne sont pas en uniforme, peuvent','s’il y a lieu','moment où le drapeau passe'],'ru':['не находящиеся в форме, могут','когда это применимо','тот момент, когда флаг проходит мимо'],'pt':['não estejam uniformizados podem','quando aplicável','momento em que a bandeira passa']},
'10':{'ko':['적절하거나 바람직하다고 판단할 때마다','추가 규칙을 정할 수도 있다','포고문에 명시하여야 한다'],'ja':['適切又は望ましいと認めるときはいつでも','追加の規則を定めることができる','布告に明示しなければならない'],'zh':['认为适当或可取时','制定补充规则','均须载于公告'],'es':['siempre que lo considere adecuado o conveniente','dictar reglas adicionales','deberá recogerse en una proclamación'],'de':['wann immer er dies für angemessen oder wünschenswert hält','zusätzliche diesbezügliche Regeln erlassen','in einer Proklamation niederzulegen'],'fr':['chaque fois qu’il le juge approprié ou souhaitable','règles supplémentaires','doit être énoncée dans une proclamation'],'ru':['когда он сочтёт это уместным или желательным','установлены дополнительные правила','должно быть изложено в прокламации'],'pt':['sempre que o considere adequado ou desejável','prescritas regras adicionais','deve constar de uma proclamação']},
'101':{'ko':['직무를 수행하기 전에','선서하여야 한다','나 A B는 미국 헌법을 지지할 것을 엄숙히 선서'],'ja':['職務の遂行に着手する前','宣誓しなければならない','私、A Bは、合衆国憲法を支持することを厳粛に誓'],'zh':['开始履行其职务之前','均须按以下形式宣誓','我，A B，庄严宣誓支持美国宪法'],'es':['antes de proceder al ejercicio','deberá','Yo, A B, juro solemnemente que apoyaré la Constitución de los Estados Unidos'],'de':['vor Aufnahme der Ausübung seiner Amtspflichten','muss','Ich, A B, schwöre feierlich, dass ich die Verfassung der Vereinigten Staaten unterstützen werde'],'fr':['avant de commencer à exercer','doit','Moi, A B, je jure solennellement de soutenir la Constitution des États-Unis'],'ru':['до начала исполнения','должны','Я, A B, торжественно клянусь, что буду поддерживать Конституцию Соединённых Штатов'],'pt':['antes de iniciar o exercício','deve','Eu, A B, juro solenemente que apoiarei a Constituição dos Estados Unidos']}}
def check(source,lang,values):
 d=source['document'];ident=d['sourceIdentifier'];cases={f'/us/usc/t4/s{n}':n for n in PHRASES}
 if ident not in cases:return {}
 n=cases[ident]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceSectionXMLSha256']==TREES[n] and d['retainedStatutoryBodySha256']==BODIES[n]
 assert d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml'
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==3);original=source['leaves'][pos]['text'];target=values[pos]
 anchors={'9':['not in uniform may render','if applicable','at the moment the flag passes'],'10':['whenever he deems it to be appropriate or desirable','shall be set forth in a proclamation'],'101':['before he proceeds to execute','take an oath','I, A B, do solemnly swear']}
 assert all(p in original for p in anchors[n])
 for phrase in PHRASES[n][lang]:assert phrase in target,(n,lang,phrase)
 if n=='101':assert target.count('A B')==original.count('A B')==1
 return {n:len(PHRASES[n][lang])}
