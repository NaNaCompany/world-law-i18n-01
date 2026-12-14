"""Exact Title 4 section 104 tax permission, exclusion and reporting boundary."""
from us_flag_review import PIN,XML
PHRASES={'ko': {7: ['미국의 전용 사용을 위한 것이 아닐 때', '같은 방식과 같은 범위로 부과할 수 있다'], 11: ['매월 열다섯째 날까지', '전월에 관하여'], 15: ['“준주”라는 용어에는 괌을 포함']}, 'ja': {7: ['合衆国による専用の使用のためのものでない場合', '同じ方法かつ同じ範囲で課すことができる'], 11: ['毎月十五日までに', '前月について'], 15: ['「準州」という語には、グアムを含む']}, 'zh': {7: ['燃料须非供美国专用', '可以按相同方式并在相同范围内'], 11: ['每月第十五日或之前', '前一个月'], 15: ['“领地”一词，包括关岛']}, 'es': {7: ['no estén destinados al uso exclusivo de los Estados Unidos', 'podrán exigirse de la misma manera y en la misma medida'], 11: ['a más tardar el día quince de cada mes', 'mes anterior'], 15: ['«Territorio» incluirá Guam']}, 'de': {7: ['nicht ausschließlich zur Verwendung durch die Vereinigten Staaten bestimmt', 'dürfen in gleicher Weise und in gleichem Umfang'], 11: ['spätestens am fünfzehnten Tag jedes Monats', 'vorangegangenen Monat'], 15: ['„Territorium“ umfasst Guam']}, 'fr': {7: ['ne sont pas destinés à l’usage exclusif des États-Unis', 'peuvent être imposées de la même manière et dans la même mesure'], 11: ['au plus tard le quinzième jour de chaque mois', 'mois précédent'], 15: ['« Territoire » comprend Guam']}, 'ru': {7: ['не предназначено для исключительного использования Соединёнными Штатами', 'могут взиматься тем же способом и в том же объёме'], 11: ['не позднее пятнадцатого дня каждого месяца', 'предшествующий месяц'], 15: ['«Территория» включает Гуам']}, 'pt': {7: ['não se destinem ao uso exclusivo dos Estados Unidos', 'podem ser cobrados da mesma maneira e na mesma medida'], 11: ['até ao décimo quinto dia de cada mês', 'mês anterior'], 15: ['«Território» inclui Guam']}}
BINDINGS={'sourceSectionXMLSha256': 'cd99b49664beff1fcf958440eb13d3879bc78bd3335b079ad658c1704c551219', 'retainedStatutoryBodySha256': '5dc025f97cdb17386f97127fb727b07cb345fd2515fdfbb1c707657b4ed2c5ad'}
def check(source,lang,values):
 d=source['document']
 if d['sourceIdentifier']!='/us/usc/t4/s104':return 0
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml'
 assert all(d[k]==v for k,v in BINDINGS.items())
 positions={x['id']:i for i,x in enumerate(source['leaves'])}
 assert 'not for the exclusive use of the United States' in source['leaves'][positions[7]]['text']
 assert 'on or before the fifteenth day of each month' in source['leaves'][positions[11]]['text'] and 'for the preceding month' in source['leaves'][positions[11]]['text']
 assert source['leaves'][positions[11]]['text'].count('(a)')==values[positions[11]].count('(a)')==1
 assert 'shall include Guam' in source['leaves'][positions[15]]['text']
 for index,phrases in PHRASES[lang].items():
  for phrase in phrases:assert phrase in values[positions[index]],(lang,index,phrase)
 return 1+sum(len(v) for v in PHRASES[lang].values())
