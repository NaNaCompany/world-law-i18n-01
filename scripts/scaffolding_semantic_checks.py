"""Independent bounded checks of the published2025 scaffolding agreement's units and events."""
import re,unicodedata
IDENTIFIER='de-gii-tvmindestlohn-ger-stb-9-20260506175455-e7d1ba26ad89'
PIN='bc3f064ad3476eba29597fd7449e49112af6f532'
LANGS=['ko','en','ja','zh','es','fr','ru','pt']
NOTICE=dict(zip(LANGS,['2개월','two (2) months','2か月','2个月','dos (2) meses','deux (2) mois','два (2) месяца','dois (2) meses']))
FORFEIT=dict(zip(LANGS,['12개월','twelve (12) months','12か月','12个月','doce (12) meses','douze (12) mois','двенадцати (12) месяцев','doze (12) meses']))
CREDIT=dict(zip(LANGS,['150시간','150 hours','150時間','150小时','150 horas','150 heures','150 часов','150 horas']))
DEBIT=dict(zip(LANGS,['30시간','30 hours','30時間','30小时','30 horas','30 heures','30 часов','30 horas']))
MINIMUM=dict(zip(LANGS,['최소 시급 169시간분','at least 169 hourly wages','少なくとも時給169時間分','至少相当于169小时工资','al menos 169 salarios por hora','au moins 169 salaires horaires','не менее 169 часовых ставок','pelo menos 169 salários horários']))
PERIODS=dict(zip(LANGS,[['오월부터 십일월까지','십이월부터 사월까지'],['May to November','December to April'],['五月から十一月まで','十二月から四月まで'],['五月至十一月','十二月至四月'],['mayo a noviembre','diciembre a abril'],['mai à novembre','décembre à avril'],['с мая по ноябрь','с декабря по апрель'],['maio a novembro','dezembro a abril']]))
COURT=dict(zip(LANGS,[['지급기일이 도래한 뒤','법원에 청구'],['after they become due','in court'],['支払期の到来後','裁判上'],['到期后','向法院'],['siguientes a su vencimiento','judicialmente'],['suivant leur exigibilité','en justice'],['после наступления срока исполнения','в судебном порядке'],['após o vencimento','judicialmente']]))
END=dict(zip(LANGS,['정산기간 말일','end of the balancing period','調整期間の末','调节期间届满','final del período de compensación','fin de la période de compensation','концу периода выравнивания','fim do período de compensação']))

def roman_tokens(text):
 # Keep I/VI adjacent to CJK labels, but never extract C from accented Código.
 def latin_letter(char):return char.isalpha() and 'LATIN' in unicodedata.name(char,'')
 return [match.group() for match in re.finditer(r'[IVXLCDM]+',text) if not (match.start() and latin_letter(text[match.start()-1]) or match.end()<len(text) and latin_letter(text[match.end()]))]

def verify(source,language,value,basis):
 assert source['sourcePublishedCommit']==PIN and source['document']['id']==IDENTIFIER and source['document']['documentLanguage']=='de'
 assert language in LANGS and basis['expectedOccurrences']==1
 leaf=next(x for x in source['leaves'] if x['id']==basis['sourceLeafId']);text=leaf['text'];kind=basis['sourceUnit']
 if kind=='scaffolding-notice-months':
  assert leaf['id']==66 and basis['sourceToken']=='zwei Monaten' and basis['expectedBaseUnits']==2
  assert 'In Betrieben ohne Betriebsrat' in text and 'einzelvertragliche Vereinbarung' in text and 'zum Ende des Ausgleichszeitraumes' in text
  assert basis['targetTokens']==NOTICE and value.count(END[language])==1
 elif kind=='scaffolding-court-months':
  assert leaf['id']==68 and basis['sourceToken']=='zwölf Monaten' and basis['expectedBaseUnits']==12
  assert 'Ansprüche auf den Mindestlohn verfallen' in text and 'nach ihrer Fälligkeit' in text and 'gerichtlich geltend gemacht' in text
  assert basis['targetTokens']==FORFEIT and all(value.count(t)==1 for t in COURT[language])
 elif kind=='scaffolding-account-hours':
  assert leaf['id']==59 and basis['sourceToken']=='150 Stunden' and basis['expectedBaseUnits']==150 and basis['expectedDebitHours']==30 and basis['maximumInclusive'] is True
  assert 'Arbeitszeitguthaben' in text and 'Arbeitszeitschuld' in text and text.count('zu keinem Zeitpunkt')==2
  assert [int(n) for n in re.findall(r'\d+',text)]==[150,30]==[int(n) for n in re.findall(r'\d+',value)]
  assert basis['targetTokens']==CREDIT and value.count(DEBIT[language])==1
 elif kind=='scaffolding-monthly-wage-multipliers':
  assert leaf['id']==60 and basis['sourceToken']=='169 Stundenlöhnen' and basis['expectedBaseUnits']==169 and basis['minimumInclusive'] is True
  for token in ['Vollzeitbeschäftigten','Mai bis November','174 Stundenlöhnen','Dezember bis April','162 Stundenlöhnen','oder monatlich durchgängig mindestens','169 Stundenlöhnen','Satz 1']:assert token in text
  assert [int(n) for n in re.findall(r'\d+',text)]==[174,162,169,1]==[int(n) for n in re.findall(r'\d+',value)]
  first,second=PERIODS[language];assert value.count(first)==value.count(second)==1 and value.index(first)<value.index(second)
  assert basis['targetTokens']==MINIMUM
 else:raise AssertionError('Unregistered scaffolding quantity/event')
 assert text.count(basis['sourceToken'])==1 and value.count(basis['targetTokens'][language])==1
