"""Responsive and functional smoke checks for the static BuildX Lab site."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
base=os.environ.get('BUILDXLAB_TEST_URL','http://127.0.0.1:8080')
sections={'companies':'Founders','technology':'Technology','builders':'Training','organisations':'Organisations'}
chromium=next((p for p in ['/opt/pw-browsers/chromium','/usr/bin/chromium'] if Path(p).exists()),None)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=chromium,headless=True,args=['--no-sandbox'])
 for width,height in [(320,740),(390,844),(768,1024),(1024,768),(1440,900),(1920,1080)]:
  page=browser.new_page(ignore_https_errors=bool(os.environ.get('CODEX_PROXY_CERT')),viewport={'width':width,'height':height},reduced_motion='reduce')
  errors=[];failed=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('response',lambda r:failed.append((r.status,r.url)) if r.status>=400 else None)
  page.goto(base,wait_until='networkidle')
  page.evaluate('document.fonts.ready')
  assert page.locator('h1').count()==1 and page.locator('h1').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'overflow {width}'
  for link in page.locator('a[href^="#"]').all():
   target=link.get_attribute('href')
   if len(target)>1:assert page.locator(target).count()==1,target
  assert page.get_by_role('link',name='Talk to us',exact=True).bounding_box()['height']>=44
  # Each section name floats at the top while its section is being read.
  for sid,name in sections.items():
   page.evaluate("id=>{const s=document.getElementById(id);scrollTo(0,s.getBoundingClientRect().top+scrollY+160)}",sid)
   page.wait_for_timeout(100)
   tag=page.locator(f'#{sid} .section-tag')
   assert tag.inner_text().strip()==name
   box=tag.bounding_box()
   assert 0<=box['y']<=20,f'{name} label not floating at {width}: {box}'
  assert '80%' in page.locator('.ambition').inner_text()
  assert page.get_by_role('heading',name='Companies currently in incubation.').count()==1
  assert page.locator('.company-team').count()==2
  assert all(x in page.locator('.companies').inner_text() for x in ['60%','58%'])
  assert 'future of business' in page.locator('#technology').inner_text()
  assert all(a.get_attribute('href').startswith('mailto:x@buybuild.xyz') for a in page.locator('.track>a').all())
  assert not errors,errors
  assert not failed,failed
  assert page.evaluate("performance.getEntriesByType('resource').every(r=>new URL(r.name).origin===location.origin)"),'third-party startup request'
  print(f'PASS {width}x{height}: floating section names, content, links and first-party loading')
  page.close()
 page=browser.new_page(java_script_enabled=False,ignore_https_errors=bool(os.environ.get('CODEX_PROXY_CERT')))
 page.goto(base,wait_until='networkidle')
 assert page.locator('h1').is_visible() and page.locator('.track>a').count()==2
 print('PASS no-JavaScript rendering')
 browser.close()
