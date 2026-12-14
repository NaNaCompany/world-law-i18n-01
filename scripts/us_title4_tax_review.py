"""Only two fixed Title 4 tax dates and their exact closing punctuation."""
from us_flag_review import PIN,XML
DATES={'ko': '1940년 십이월 31일', 'ja': '1940年十二月31日', 'zh': '1940年十二月31日', 'es': '31 de diciembre de 1940', 'de': '31. Dezember 1940', 'fr': '31 décembre 1940', 'ru': '31 декабря 1940 года', 'pt': '31 de dezembro de 1940'}
AFTER={'ko': '다음 날짜가 지난 후', 'ja': '次の日付より後', 'zh': '下列日期之后', 'es': 'después del', 'fr': 'après le', 'ru': 'после', 'pt': 'após', 'de': 'nach dem'}
NEGATIVE={'ko': '면제되지 아니한다', 'ja': '責任を免れない', 'zh': '任何人均不得', 'es': 'Ninguna persona quedará exenta', 'de': 'Niemand ist von', 'fr': 'Nul ne peut être exonéré', 'ru': 'Никто не освобождается', 'pt': 'Ninguém fica dispensado'}
EXTENT={'ko': '같은 범위와 같은 효력', 'ja': '同じ範囲かつ同じ効力', 'zh': '相同的范围和效力', 'es': 'la misma medida y con el mismo efecto', 'de': 'demselben Umfang und mit derselben Wirkung', 'fr': 'la même mesure et avec le même effet', 'ru': 'том же объёме и с тем же действием', 'pt': 'na mesma medida e com o mesmo efeito'}
BINDINGS={'105': {'sourceSectionXMLSha256': '71fbc1252d1ba8f4375375562945095a4fea5b603c5138ab21017db809f5763e', 'retainedStatutoryBodySha256': '5a6583c65805e1150a017c3b0858ef0398e45a95ff1a0937243749969275dcdf'}, '106': {'sourceSectionXMLSha256': '9dd8730b62facac17cc63851a1bb529a02df4752c526dce065fc416b1d3c6438', 'retainedStatutoryBodySha256': '480c4cd152366b7289ac655a7f972d3f25f4d265272c026bee66f9b56713ddbe'}}
def bind(source):
 d=source['document'];assert d['sourceIdentifier'] in {'/us/usc/t4/s105','/us/usc/t4/s106'};n=d['sourceIdentifier'].rsplit('s',1)[1]
 assert source['sourcePublishedCommit']==PIN and d['sourceSha256']==XML and d['sourceAdapter']=='uslm-section-text-v2-omitted-xhtml'
 assert all(d[k]==v for k,v in BINDINGS[n].items())
 from us_reference_review import source_nodes
 nodes=source_nodes(source);positions={x['id']:i for i,x in enumerate(source['leaves'])}
 assert nodes['date:9']==('content:8','{http://xml.house.gov/schemas/uslm/1.0}date',{'date':'1940-12-31'})
 assert nodes['content:8']==('subsection:6','{http://xml.house.gov/schemas/uslm/1.0}content',{})
 date=source['leaves'][positions[8]];period=source['leaves'][positions[9]]
 assert date['text']=='December 31, 1940' and date['sourceParentTag']=='date' and date['sourceParentNode']=='date:9'
 assert period['text']=='.' and period['sourceParentTag']=='content' and period['sourceParentNode']=='content:8' and positions[9]==positions[8]+1
 return n,positions
def preserved(source,mapping):
 n,positions=bind(source);requested=mapping.get('preservedSourceReferenceLeaves',{});assert requested=={'9':'.'}
 return requested,{'sourcePublishedCommit':PIN,'sourceSectionXMLSha256':BINDINGS[n]['sourceSectionXMLSha256'],'sourceBodySha256':BINDINGS[n]['retainedStatutoryBodySha256'],'preservedLeaves':[{'sourceLeafId':9,'kind':'exact-date-closing-punctuation','sourceTextSha256':'cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8','sourceParentNode':'content:8','immediatelyPrecedingDateLeaf':8,'sourceDateAttribute':'1940-12-31','sourceParentAttributes':{}}],'scope':'Only exact leaf9 period immediately after source-bound December31,1940 date8 in each of two fixed Title4sections105/106. No words/citations/general punctuation/foreign namespace waived.'}
def check(source,mapping,lang,values):
 if source['document']['sourceIdentifier'] not in {'/us/usc/t4/s105','/us/usc/t4/s106'}:return 0
 n,p=bind(source);preserved(source,mapping)
 assert values[p[9]]=='.' and values[p[8]]==DATES[lang]
 assert source['leaves'][p[7]]['text'].endswith('after ') and AFTER[lang] in values[p[7]]
 assert NEGATIVE[lang] in values[p[3]] and EXTENT[lang] in values[p[3]]
 assert values[p[7]].count('(a)')==source['leaves'][p[7]]['text'].count('(a)')==1
 return 6
