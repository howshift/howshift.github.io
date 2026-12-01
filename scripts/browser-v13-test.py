from pathlib import Path
from playwright.sync_api import sync_playwright
import os, sys
root=Path(__file__).resolve().parents[1]/'dist'; shots=Path(os.environ.get('HS_SCREENSHOTS',str(root.parent.parent/'howshift-v13-screenshots')));shots.mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--allow-file-access-from-files']);ctx=b.new_context(viewport={'width':1440,'height':1000});page=ctx.new_page();page.set_default_timeout(3500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 base=os.environ.get('HS_TEST_URL',root.as_uri()+'/');
 def go(path):page.goto(base+path,wait_until='domcontentloaded',timeout=5000)
 def submit(value=None,chip=None,enter=False):
  go('index.html');
  if chip:page.get_by_role('button',name=chip,exact=True).click();assert page.locator('#discover-query').input_value()==chip
  elif value is not None:page.locator('#discover-query').fill(value)
  if enter:page.locator('#discover-query').press('Enter')
  else:page.locator('#discover-form button').click()
  page.wait_for_url('**/discover.html?*',timeout=5000);page.wait_for_function('document.querySelector("#discovery-summary").textContent!=="Explore the library below."');assert page.locator('[data-discovery-card]:visible').count()>0
 submit(chip='Plan my family meals');assert page.locator('a[href="tools.html#recipe"]:visible').count()>0;page.screenshot(path=str(shots/'discovery.png'))
 submit('plan a vacation',enter=True);assert page.locator('a[href="tools.html#travel"]:visible').count()>0
 submit();assert 'Not sure' in page.locator('#discovery-summary').inner_text()
 submit('zzzzzzzzz');assert 'No direct match' in page.locator('#discovery-summary').inner_text()
 go('learn.html');assert page.locator('.module-card').count()==18;page.screenshot(path=str(shots/'academy.png'));page.locator('.module-card').first.click();assert page.locator('.lessonlist a').count()==5;page.locator('.module-quiz details summary').first.click();assert page.locator('.module-quiz details').first.get_attribute('open') is not None;page.screenshot(path=str(shots/'module.png'));page.locator('.lessonlist a').first.click();assert page.locator('.classroom-lessons [aria-current=page]').count()==1;page.locator('[data-complete]').click();go('learn.html');print('Progress:',page.locator('#learning-progress .module-status').inner_text());
 go('glossary.html');assert page.locator('.glossary-entry').count()==105;page.locator('#glossary-query').fill('retrieval-augmented generation');assert page.locator('.glossary-entry:visible').count()>=1;page.screenshot(path=str(shots/'glossary.png'))
 go('architecture.html');assert page.locator('[data-demo] .demo').count()==5;page.locator('[data-demo=conversation] [data-next]').click();assert page.locator('[data-demo=conversation] .demo-output h3').inner_text()=='Context preparation';page.locator('[data-train]').click();assert page.locator('[data-weight]').inner_text()=='3.800';assert page.locator('[data-loss]').inner_text()=='0.360';page.locator('[data-pattern=clear]').click();assert page.locator('[data-pixel-count]').inner_text().startswith('0 dark');page.locator('[data-pixel]').first.click();assert page.locator('[data-pixel-count]').inner_text().startswith('1 dark');page.locator('[data-demo=retrieval] select').select_option('opening hours');assert 'No relevant passage' in page.locator('[data-grounded]').inner_text();page.locator('[data-demo=neuron]').scroll_into_view_if_needed();page.screenshot(path=str(shots/'neuron.png'));go('articles/retrieval-augmented-generation.html');page.screenshot(path=str(shots/'rag-lesson.png'))
 for w in [390,768]:
  page.set_viewport_size({'width':w,'height':844});go('learn.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(shots/f'academy-{w}.png'));go('architecture.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');go('articles/computer-vision.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');go('index.html');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors;print('PASS: actual browser form navigation, suggestions, Enter, empty and unknown queries; course and lesson navigation; module quiz; glossary filter; five demos; desktop/mobile/tablet width checks.');b.close()
