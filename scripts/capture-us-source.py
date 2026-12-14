"""Capture a reviewed own Title 1 section from the registered immutable release."""
import json,pathlib,re,subprocess,sys
W=pathlib.Path(r'C:\Users\needl\Desktop\게임공장');R=pathlib.Path(__file__).resolve().parent.parent;P=W/'.tools/world-law-i18n-us-title1-input'
assert R==W/'world-law-i18n-01' and P.resolve().parent==W/'.tools' and P.name.startswith('world-law-i18n-')
from us_section_projection import sha,VERSION,POLICY
from us_registered_sections import verify,case,CASES
ID=sys.argv[1];match=re.fullmatch(r'us-usc-t(13|[134])-s\d+[a-z]?-pl119-154-([0-9a-f]{12})',ID);assert len(sys.argv)==2 and match
configuration=CASES[int(match[1])];PIN=configuration['pin'];SOURCE_REPOSITORY=configuration.get('sourceRepository','world-law-us');P=W/'.tools'/configuration['privateDirectory'];assert P.parent==W/'.tools' and P.name.startswith('world-law-i18n-')
out=R/'sources'/f'{ID}.json';assert out.resolve().is_relative_to(R/'sources') and not out.exists(),'Existing captured source is immutable; do not overwrite'
inventory=json.loads((R/configuration['inventory']).read_bytes());assert inventory['sourcePublishedCommit']==PIN and inventory['exactPagesBuild']['status']=='built'
entry=next(d for d in inventory['documents'] if d['sourceId']==ID);assert entry['sourceLanguage']=='en' and entry['retainedStatutoryBodyNonWhitespaceCharacters']>0
T=r'C:\Users\needl\Documents\Codex\tools\rtk\v1.0.1\rtk.exe'
def show(p):return subprocess.check_output([T,'bypass','git','show',PIN+':'+p],cwd=W/SOURCE_REPOSITORY)
doc=next(d for d in json.loads(show('content/documents.json'))['documents'] if d['id']==ID)
c=json.loads((P/'sections'/f'{ID}.json').read_bytes());assert doc==c['document'];fragment=json.loads(show('content/bodies/'+ID+'.json'))['html'];assert fragment==c['originalSourceProjectionHtml']
raw=show(doc['localPath']);assert sha(raw)==entry['sourceHtmlSha256']==c['sourceHtmlSha256']
leaves,proof=verify((P/configuration['xmlFile']).read_bytes(),doc,PIN,fragment);assert leaves==c['leaves']
if doc['codeTitle']==1:assert proof==c['proof']
public_proof=json.loads((R/f"sources/us-title{doc['codeTitle']}-independent-input-verification.json").read_bytes());live=public_proof['httpAndRightsReview'];assert live['passed'] and live['sourcePublishedCommit']==PIN
http=next(x for x in live['documents'] if x['sourceId']==ID);assert http['publishedOriginalGitSha256']==sha(raw) and http['publishedOriginalHTML']['status']==200 and http['officialOwnStatutoryContainerMatchesRawXML']
policy_path=configuration['policyEvidence'];policy=json.loads((R/policy_path).read_bytes());assert policy['policy']==POLICY and policy['retainedStatutoryBodyOnlyApproved'] is True
doc.update(html=doc['localPath'],sourceAdapter=configuration['adapter'],lawIdentifier=doc['sourceIdentifier'],titleLeafIndex=next(i for i,x in enumerate(leaves) if x['sourceParentTag']=='heading'),promulgationDate=None,amendmentPromulgationDate=None,effectiveDateMeaning='Individual commencement not resolved; release/XML-created/retrieval dates are not commencement.',reuseConditions=['Source: Office of the Law Revision Counsel, U.S. House of Representatives.','Only own Title1 statutory wording and factual identifiers; source notes/credits/media omitted at explicit positions.','LLM translation is processed unofficial material. No endorsement, current force or completeness certification.'])
if doc['codeTitle'] in {3,4,13}:doc['reuseConditions']=[s.replace('Title1','Title'+str(doc['codeTitle'])) for s in doc['reuseConditions']]
reuse=dict(doc['sourceReuseReview']);reuse.update(policyEvidence=policy_path,documentNature='own-positive-law-US-Code-section');proof.update(privateXmlEvidence=(P/configuration['xmlFile']).relative_to(W).as_posix(),policyEvidence=policy_path)
capture={'document':doc,'sourceRepository':SOURCE_REPOSITORY,'sourcePublishedCommit':PIN,'sourceHtmlSha256':c['sourceHtmlSha256'],'originalPublishedArticleHtml':c['originalPublishedArticleHtml'],'originalArticleHtml':'<article lang="en" class="law-document">'+fragment+'</article>','originalSourceProjectionHtml':fragment,'leaves':leaves,'translationSourceReuseReview':reuse,'adapterVerification':proof,'sourceLiveVerification':{'url':doc['canonicalUrl'],'httpStatus':200,'entitySha256':http['publishedOriginalHTML']['sha256'],'originEquivalentSha256':http['publishedOriginalGitSha256'],'verifiedAt':http['publishedOriginalHTML']['retrievedAt'],'edgeTransformCounts':http['portalEdgeTransformCounts'],'normalization':'Only existing strict Cloudflare publisher beacon/email protection equivalence; no source or EOL normalization.'}}
out.write_bytes((json.dumps(capture,ensure_ascii=False,indent=2)+'\n').encode());print(json.dumps({'sourceId':ID,'retainedLeaves':len(leaves),'translatableLeaves':sum(x['role']=='translatable-text' for x in leaves),'rawSourceAndProjectionReverified':True,'sourceHTTPReceiptTimeRetained':True,'newCompletedTranslations':0}))
