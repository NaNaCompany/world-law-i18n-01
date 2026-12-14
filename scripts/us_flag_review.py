"""Written quantities and relative commencement in two fixed Title 4 sections."""
PIN='2f9fccd9e2b68aaad429fbd8396cbe88a48da130'
XML='fb8bb2cac04aefd358c6026c3a0f369cba732a4154fae3c7e3a74491e518aec9'
TREES={'1':'7a838aa4cdd295e2a3de97445d5995fee7acb61dc1d2974593ef64eac77cc90a','2':'6b76994c6df5d6fdc54488a97271a349b5ec8730227345ef2b71aa09168c763e'}
BODIES={'1':'3f353f7817507c40189a0250ad0d3f510019d4334cebe75714ec40e96da3d11b','2':'2aeff308c74d79211e064eea88e484e5270ce82c2cc6f44e4842f0c6fa943941'}
PHRASES={
'1':{'ko':['열세 개의 가로 줄무늬','빨간색과 흰색이 번갈아','파란색 바탕에 흰색 별 마흔여덟 개','하여야 한다'],'ja':['赤と白が交互','十三本の横縞','青地に白い四十八個の星','しなければならない'],'zh':['红白相间的十三道横条纹','蓝底上的四十八颗白星','须'],'es':['trece franjas horizontales','alternadamente rojas y blancas','cuarenta y ocho estrellas blancas sobre un campo azul','deberá'],'de':['dreizehn waagerechten Streifen','abwechselnd rot und weiß','achtundvierzig weiße Sterne auf blauem Grund','muss'],'fr':['treize bandes horizontales','alternativement rouges et blanches','quarante-huit étoiles blanches sur fond bleu','doit'],'ru':['тринадцати горизонтальных полос','попеременно красных и белых','сорок восемь белых звёзд на синем поле','должен'],'pt':['treze faixas horizontais','alternadamente vermelhas e brancas','quarenta e oito estrelas brancas sobre um campo azul','deve']},
'2':{'ko':['새로운 주가 연방에 가입하면','별 하나를 추가하여야','해당 가입 후 바로 다음에 오는 칠월의 넷째 날부터 효력이 발생'],'ja':['新たな州が連邦に加入したとき','星一個を追加しなければ','当該加入の直後に来る七月の第四日から効力を生ずる'],'zh':['新州加入联邦时','须在国旗的星区增加一颗星','紧随该加入之后的七月第四日起生效'],'es':['admitirse un nuevo Estado en la Unión','deberá añadirse una estrella','cuarto día de julio inmediatamente siguiente a dicha admisión'],'de':['Aufnahme eines neuen Bundesstaates in die Union','ein Stern hinzuzufügen','vierten Tag des auf diese Aufnahme unmittelbar folgenden Juli wirksam'],'fr':['admission d’un nouvel État dans l’Union','une étoile doit être ajoutée','quatrième jour du mois de juillet qui suit immédiatement cette admission'],'ru':['принятии нового штата в Союз','должна быть добавлена одна звезда','четвёртый день июля, непосредственно следующего за таким принятием'],'pt':['admissão de um novo Estado na União','deve ser acrescentada uma estrela','quarto dia de julho imediatamente seguinte a essa admissão']}}
def check(source,lang,values):
 d=source['document'];ident=d['sourceIdentifier']
 if ident not in {'/us/usc/t4/s1','/us/usc/t4/s2'}:return {}
 n=ident.rsplit('s',1)[1]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceSectionXMLSha256']==TREES[n] and d['retainedStatutoryBodySha256']==BODIES[n]
 assert d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml'
 pos=next(i for i,x in enumerate(source['leaves']) if x['id']==3);original=source['leaves'][pos]['text'];target=values[pos]
 anchors={'1':['thirteen horizontal stripes','alternate red and white','forty-eight stars, white in a blue field'],'2':['admission of a new State into the Union one star','fourth day of July then next succeeding such admission']}
 assert all(p in original for p in anchors[n])
 for phrase in PHRASES[n][lang]:assert phrase in target,(n,lang,phrase)
 return {n:len(PHRASES[n][lang])}
