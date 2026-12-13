"""Restore only the publisher's known Cloudflare edge beacon/email substitutions; never normalize content or EOLs."""
import hashlib,html,json,re

PUBLISHER_TOKEN='9f3423bb0d034d91bbe1a12afeff2429'
BEACON=re.compile(rb'<script type="module" src="https://static\.cloudflareinsights\.com/beacon\.min\.js/[^"<>]+"[^<>]*></script>\n?(?=</body>)')
EMAIL=re.compile(rb'<a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail="([a-fA-F0-9]+)">\[email&#160;protected\]</a>')
DECODER=re.compile(rb'<script data-cfasync="false" src="/cdn-cgi/scripts/[a-fA-F0-9]+/cloudflare-static/email-decode\.min\.js"></script>')

def origin_equivalent_html(entity):
 assert isinstance(entity,bytes)
 counts={'publisherBeaconsRemoved':0,'emailProtectionsRestored':0,'emailDecodersRemoved':0,'restoredEmailIdentitySha256':[]}
 def beacon(match):
  attribute=re.search(rb'data-cf-beacon=([\'\"])(.*?)\1',match[0])
  if not attribute:return match[0]
  try:token=json.loads(html.unescape(attribute[2].decode('utf-8'))).get('token')
  except (ValueError,UnicodeDecodeError):return match[0]
  if token!=PUBLISHER_TOKEN:return match[0]
  counts['publisherBeaconsRemoved']+=1;return b''
 result=BEACON.sub(beacon,entity)
 def email(match):
  payload=bytes.fromhex(match[1].decode('ascii'))
  assert len(payload)>2
  plain=bytes(value^payload[0] for value in payload[1:]).decode('utf-8',errors='strict')
  assert re.fullmatch(r'[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+',plain),'Unexpected Cloudflare email payload'
  counts['emailProtectionsRestored']+=1
  counts['restoredEmailIdentitySha256'].append(hashlib.sha256(plain.encode('utf-8')).hexdigest())
  return html.escape(plain,quote=True).encode('utf-8')
 result=EMAIL.sub(email,result)
 if counts['emailProtectionsRestored']:
  result,count=DECODER.subn(b'',result);counts['emailDecodersRemoved']=count
 return result,counts
