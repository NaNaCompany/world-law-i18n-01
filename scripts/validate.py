"""Independent generated-output validation; no build and no external LLM service."""
import collections,datetime,hashlib,html,json,pathlib,re,sys,urllib.parse,xml.etree.ElementTree as ET
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent.parent
assert ROOT==pathlib.Path(r'C:\Users\needl\Desktop\게임공장\world-law-i18n-01')
BASE='https://nanalab.kr/world-law-i18n-01/'
hashof=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads((ROOT/p).read_text(encoding='utf-8'))
def japanese_integer(value):
 digits={c:i for i,c in enumerate('〇一二三四五六七八九')};digits['零']=0
 small_units={'十':10,'百':100,'千':1000};large_units={'万':10_000,'億':100_000_000,'兆':1_000_000_000_000}
 total=0;small=0;pending=None
 for c in value:
  if c in digits:pending=(pending or 0)*10+digits[c]
  elif c in small_units:small+=(1 if pending is None else pending)*small_units[c];pending=None
  elif c in large_units:
   block=small+(pending if pending is not None else 0)
   if small==0 and pending is None:block=1
   total+=block*large_units[c];small=0;pending=None
  else:raise AssertionError(('Unsupported Japanese numeric source character',c))
 return total+small+(pending if pending is not None else 0)
class Projection(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.stack=[];self.nodes=[];self.leaves={};self.current=None;self.links=[];self.canonical=[];self.html_lang=None;self.article_lang=None;self.article_count=0;self.sourceOrder=[];self.omissions=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.html_lang=a.get('lang')
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
  if tag=='article':self.article_lang=a.get('lang');self.article_count+=1
  if 'data-jp' in a:self.nodes.append((tag,attrs))
  for marker in ['data-jp','data-jl','data-omitted-node']:
   if marker in a:self.sourceOrder.append((marker,a[marker]))
  if 'data-omitted-node' in a:self.omissions.append((tag,attrs))
  if 'data-jl' in a:
   assert self.current is None
   self.current=a['data-jl'];assert self.current not in self.leaves;self.leaves[self.current]=''
 def handle_data(self,data):
  if self.current is not None:self.leaves[self.current]+=data
 def handle_endtag(self,tag):
  if tag=='span' and self.current is not None:self.current=None
class ArticleShape(HTMLParser):
 def __init__(self):super().__init__();self.nodes=[]
 def handle_starttag(self,tag,attrs):
  if tag=='span' and 'data-jl' in dict(attrs):return
  self.nodes.append((tag,[(k,v) for k,v in attrs if not(tag=='article' and k=='lang')]))
manifest=load('batch-manifest.json');catalog=load('translation-catalog.json');queue=load('translation-queue.json')
assert len(manifest['documents'])==catalog['totalTranslations']==queue['completedTranslations']
htmlfiles=list(ROOT.rglob('*.html'));links=0;quantity_checks=0
for f in htmlfiles:
 assert f.resolve().is_relative_to(ROOT) and not f.is_symlink()
 s=f.read_text(encoding='utf-8');p=Projection();p.feed(s)
 path=f.relative_to(ROOT).as_posix();expected=BASE+('' if path=='index.html' else path[:-10] if path.endswith('index.html') else path)
 assert p.canonical==[expected],(path,p.canonical,expected)
 for needle in ['G-2ZYSF0173P','GTM-NV2WWQXB','ca-pub-9767176956440077','9f3423bb0d034d91bbe1a12afeff2429','https://nanalab.kr/src_cdn/banner/astra.js','data-nana-publisher="gtm-noscript"','<iframe src="https://www.googletagmanager.com/ns.html?id=GTM-NV2WWQXB"']:
  assert needle in s,(path,needle)
 assert s.index('data-nana-local-guard')<s.index('astra.js')<s.index('data-nana-publisher="adsense"')
 for needle in ["location.hostname==='localhost'","location.hostname==='::1'","location.hostname==='[::1]'","/^127\\./","location.protocol==='file:'","Content-Security-Policy","frame-src &apos;none&apos;"]:assert needle in s,(path,needle)
 assert 'class="translation-notice"' in s
 assert 'GTM-' not in re.search(r'<article\b.*?</article>',s,re.S).group() if '<article ' in s else True
 for u in p.links:
  if u.startswith(BASE):
   rel=urllib.parse.urlsplit(u).path[len('/world-law-i18n-01/'):]
   dest=ROOT/(rel+'index.html' if not rel or rel.endswith('/') else rel)
   assert dest.is_file(),(path,u,dest)
   links+=1
for d in manifest['documents']:
 source=load('sources/'+d['sourceId']+'.json');m=load('translations/'+d['sourceId']+'.json');values=m['translations'][d['targetLanguage']]
 original=Projection();original.feed(source['originalArticleHtml']);translated=Projection();translated.feed((ROOT/d['html']).read_text(encoding='utf-8'))
 assert translated.article_count==1 and translated.html_lang==translated.article_lang==d['targetLanguage']
 assert translated.nodes==original.nodes, (d['html'],'source structure altered')
 assert translated.sourceOrder==original.sourceOrder and translated.omissions==original.omissions
 assert len(translated.omissions)==len(source['document']['omissions'])==d.get('sourceOmissionCount',0)
 if translated.omissions:
  output=(ROOT/d['html']).read_text(encoding='utf-8')
  notice=m['omissionTranslations'][d['targetLanguage']]
  assert output.count(html.escape(notice['body'],quote=True))==len(translated.omissions)
  assert 'Portal omission' not in output and 'Table, formula or figure content omitted.' not in output
 assert list(translated.leaves)==[str(x['id']) for x in source['leaves']]
 assert list(translated.leaves.values())==values
 assert len(values)==len(source['leaves'])==d['sourceLeafCount']==d['translatedLeafCount']
 assert hashof('\n'.join(values).encode())==d['translatedBodySha256']
 assert hashof((ROOT/d['html']).read_bytes())==d['htmlSha256']
 assert source['sourcePublishedCommit']==d['sourcePublishedCommit'] and source['document']['canonicalUrl']==d['originalCanonicalUrl']
 for key in ['effectiveDate','revisionIdentifier','promulgationDate']:assert source['document'][key]==d[key]
 assert d['sourceLanguage'].split('-')[0]!=d['targetLanguage'] and d['reviewStatus']=='machine-unreviewed' and d['humanReviewed'] is False
 assert d['configuredModel']=='gpt-6.1-sol' and d['resolvedProviderModelId'] is None
 assert datetime.datetime.fromisoformat(d['generatedAt'])<=datetime.datetime.fromisoformat(d['verifiedAt'])
 markers=m.get('sourceStructuralMarkers',{})
 assert d['sourceStructuralMarkers']==markers
 if markers:
  assert source['document'].get('sourceAdapter')=='flat-source-page-v1'
  by_id={str(leaf['id']):leaf['text'] for leaf in source['leaves']}
  assert set(markers).issubset(by_id)
  for key,value in markers.items():
   assert re.fullmatch(r'(?:[a-z]|\([a-z]\)|\d+[A-Z])',value) and by_id[key]==value
   assert translated.leaves[key]==value
 assert all(v!=leaf['text'] or re.fullmatch(r'[\d\s０-９]+',v) or markers.get(str(leaf['id']))==v for v,leaf in zip(values,source['leaves']))
 if d['targetLanguage'] not in {'zh','ja'}:assert not re.search(r'[\u3040-\u30ff]',''.join(values)),d['html']
 if source['document'].get('sourceAdapter')=='flat-source-page-v1':
  assert hashof(('\n'.join(x['text'] for x in source['leaves'])+'\n').encode())==source['document']['textSha256']
  assert len(source['leaves'])==source['adapterVerification']['retainedLineCount']
  original_raw=source['originalPublishedArticleHtml']
  translated_article=re.search(r'<article\b.*?</article>',(ROOT/d['html']).read_text(encoding='utf-8'),re.S).group()
  assert original_raw.count('<br>')==translated_article.count('<br>')==len(values)
  shape_original=ArticleShape();shape_original.feed(original_raw)
  shape_translated=ArticleShape();shape_translated.feed(translated_article)
  assert shape_original.nodes==shape_translated.nodes,(d['html'],'flat source element structure changed')
  assert d['sourceReuseReview']['policy']=='OGL-3.0' and d['sourceLanguage']=='en' and d['targetLanguage']!='en'
  assert d['effectiveDate']==source['document']['effectiveDate'] and d['promulgationDate']==source['document']['promulgationDate']
 for i,expected in enumerate(m.get('expectedNumericReferences',[])):
  actual=[int(n) for n in re.findall(r'\d+',values[i])]
  assert collections.Counter(actual)==collections.Counter(expected),(d['html'],i,actual,expected)
 for quantity in m.get('sourceQuantityChecks',[]):
  quantity_checks+=1
  leaf=next(x for x in source['leaves'] if x['id']==quantity['sourceLeafId'])
  assert quantity['sourceToken'] in leaf['text'] and quantity['sourceToken'].endswith('円')
  assert japanese_integer(quantity['sourceToken'][:-1])==quantity['expectedBaseUnitAmount']
  assert int(re.sub(r'\s','',quantity['targetNumberToken']))==quantity['expectedBaseUnitAmount']
  translated_value=translated.leaves[str(quantity['sourceLeafId'])]
  unit=quantity['targetCurrencyTerms'][d['targetLanguage']]
  assert re.search(re.escape(quantity['targetNumberToken'])+r'\s*'+re.escape(unit),translated_value),(d['html'],'amount or currency unit changed')
 assert d['originalCanonicalUrl'] in translated.links
 assert len({u for u in translated.links if u.startswith(BASE) and d['sourceId']+'.html' in u})==8
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
sitemap=[n.text for n in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc',ns)]
assert len(sitemap)==len(set(sitemap))==len(htmlfiles)
assert len(sitemap)<=50_000,'Split sitemap leaves before publication'
for d in manifest['documents']:assert d['canonicalUrl'] in sitemap
assert len(queue['documents'])==queue['totalSourceDocuments']
assert len({x['sourceId'] for x in queue['documents']})==len(queue['documents'])
for item in queue['documents']:
 assert len(item['targetLanguages'])==len(set(item['targetLanguages']))==8
 assert item['sourceLanguage'].split('-')[0] not in item['targetLanguages']
 assert len(item['completedLanguages'])==(8 if item['status']=='complete-8-languages' else 0)
files=[p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts]
assert all(p.resolve().is_relative_to(ROOT) and not p.is_symlink() for p in files)
assert max(p.stat().st_size for p in files)<95_000_000
total=sum(p.stat().st_size for p in files);assert total<700_000_000
report={'verifiedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ok':True,
 'sourceDocuments':manifest['sourceDocuments'],'translations':len(manifest['documents']),
 'retainedTranslatedLeaves':sum(x['translatedLeafCount'] for x in manifest['documents']),
 'sourceMonetaryQuantityChecks':quantity_checks,
 'htmlPages':len(htmlfiles),'localLinksChecked':links,'sitemapUrls':len(sitemap),
 'queueDocuments':len(queue['documents']),'queueTranslations':queue['targetTranslations'],
 'queuedLegacyReview':sum(x['status']=='needs_legacy_source_review' for x in queue['documents']),
 'sourceBytes':total,'maximumFileBytes':max(p.stat().st_size for p in files),
 'writeRoot':str(ROOT),'ownedOutputPathsOnly':True,
 'checks':['source-leaf coverage','escaped translation text','exact source structure and attributes','numeric reference multiset','source metadata dates and revision','language normalization','no identical untranslated non-numeric leaves','self canonical','8 peer-language links and original','all local links','sitemap coverage','GA4/GTM/noscript/Cloudflare/AdSense','shared banner loader','local host CSP guard before external scripts','machine-unreviewed model provenance'],
 'notVerified':['independent human legal review','browser rendering','actual ad delivery','search indexing']}
(ROOT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
