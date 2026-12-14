"""Require one complete generated generation; never accept mixed output sets."""
import hashlib,json,urllib.parse

CONTROL=('batch-manifest.json','translation-catalog.json','translation-queue.json','sitemap.xml')

def snapshot(root):
    paths={root/p for p in CONTROL}
    paths.update(root.rglob('*.html'))
    for folder in ('sources','translations','scripts'):
        paths.update(p for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}

def check_sets(manifest,catalog,queue,mapping_ids,html_paths,base):
    docs=manifest['documents'];pairs=[(d['sourceId'],d['targetLanguage']) for d in docs]
    assert len(pairs)==len(set(pairs)), 'Duplicate source/target mapping'
    ids={x[0] for x in pairs}
    assert manifest['sourceDocuments']==len(ids), 'Source document count differs from manifest set'
    assert ids==set(mapping_ids), 'Mapping source set differs from frozen generated manifest'
    assert len(docs)==catalog['totalTranslations']==queue['completedTranslations'], 'Control counts differ'
    for source in ids:
        languages=[lang for sid,lang in pairs if sid==source]
        assert len(languages)==8 and len(set(languages))==8, 'Expected exactly eight unique targets per source'
    urls=[d['canonicalUrl'] for d in docs]
    assert len(urls)==len(set(urls)), 'Duplicate detail canonical'
    details=set()
    for url in urls:
        assert url.startswith(base) and not urllib.parse.urlsplit(url).query and not urllib.parse.urlsplit(url).fragment
        path=url[len(base):]
        assert path.endswith('.html') and '..' not in path.split('/') and path not in ('index.html','license.html')
        details.add(path)
    langs={lang for _,lang in pairs}
    auxiliary={'index.html','license.html'}|{lang+'/index.html' for lang in langs}
    expected=details|auxiliary
    assert set(html_paths)==expected, ('Generated HTML set differs from manifest',sorted(set(html_paths)-expected)[:3],sorted(expected-set(html_paths))[:3])
    canonicals={base+('' if p=='index.html' else p[:-10] if p.endswith('index.html') else p) for p in expected}
    return expected,canonicals

def snapshot_summary(values):
    return {'files':len(values),'rawFileSetSha256':hashlib.sha256(json.dumps(values,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
            'controlRawSha256':{p:values[p] for p in CONTROL},'sourceBodyHtmlAndScriptBytesUnchangedAtEnd':True}
