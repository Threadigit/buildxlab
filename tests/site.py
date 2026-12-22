"""Responsive and functional smoke checks for the static BuildX Lab site."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
base=os.environ.get('BUILDXLAB_TEST_URL','http://127.0.0.1:8080').rstrip('/')
pages=['/','/technology','/training','/organisations']
chromium=next((p for p in ['/opt/pw-browsers/chromium','/usr/bin/chromium'] if Path(p).exists()),None)
secure=bool(os.environ.get('CODEX_PROXY_CERT'))
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=chromium,headless=True,args=['--no-sandbox'])
 for width,height in [(320,740),(390,844),(768,1024),(1024,768),(1440,900),(1920,1080)]:
  page=browser.new_page(ignore_https_errors=secure,viewport={'width':width,'height':height},reduced_motion='reduce')
  errors=[];failed=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('response',lambda r:failed.append((r.status,r.url)) if r.status>=400 else None)
  for path in pages:
   page.goto(base+path,wait_until='networkidle')
   page.evaluate('document.fonts.ready')
   assert page.locator('h1').count()==1 and page.locator('h1').is_visible(),path
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'overflow {path} {width}'
   for link in page.locator('a[href^="#"]').all():
    target=link.get_attribute('href')
    if len(target)>1:assert page.locator(target).count()==1,(path,target)
   assert page.get_by_role('link',name='Talk to us',exact=True).bounding_box()['height']>=44
   assert page.locator('.header-link').bounding_box()['height']>=44
   assert page.evaluate("performance.getEntriesByType('resource').every(r=>new URL(r.name).origin===location.origin)"),'third-party startup request'
   if path=='/':
    assert page.locator('.company-team').count()==2
    assert page.get_by_role('heading',name='Companies currently in incubation.').count()==1
    assert page.locator('.also li').count()==3 and page.locator('.terms dt').count()==4 and 'Answer needed' not in page.content()
    assert [a.get_attribute('href') for a in page.locator('.also a').all()]==['/training','/technology','/organisations']
    assert page.locator('.track').count()==0 and page.locator('.steps').count()==0
    assert all(page.locator(i).count()==1 for i in ['#companies','#technology','#builders','#organisations'])
  assert not errors,errors
  assert not failed,failed
  print(f'PASS {width}x{height}: four pages, content, links and first-party loading')
  page.close()
 page=browser.new_page(java_script_enabled=False,ignore_https_errors=secure)
 page.goto(base+'/training',wait_until='networkidle')
 assert page.locator('h1').is_visible() and page.locator('.track>a').count()==2
 print('PASS no-JavaScript rendering')
 browser.close()
