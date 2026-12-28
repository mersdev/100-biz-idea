"""Run: pip install playwright reportlab; playwright install chromium; python tests/day1-utility.py. Optional CHROMIUM_PATH. Synthetic fixtures only."""
from playwright.sync_api import sync_playwright, expect
from pathlib import Path
import http.server, threading, functools, re, os, tempfile
from reportlab.pdfgen import canvas
root=Path(__file__).resolve().parent.parent
fixtures=Path(tempfile.mkdtemp(prefix="biz-utility-"))
for name,qty in [("old",50),("new",55)]:
 c=canvas.Canvas(str(fixtures/("scope-"+name+".pdf")))
 c.drawString(40,800,"SYNTHETIC QUOTATION "+name)
 c.drawString(40,770,"TILE Floor tiles sqft "+str(qty)+" 85.00 "+str(qty*85)+".00")
 c.drawString(40,740,"CAB Kitchen cabinet ft 4 450.00 1800.00")
 c.drawString(40,710,"MISC Ambiguous extra charges")
 c.save()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox'])
 for w in (390,1280):
  ctx=b.new_context(viewport={'width':w,'height':844},permissions=['clipboard-read','clipboard-write'])
  pg=ctx.new_page()
  errors=[];external=[]
  pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.on('request',lambda req:external.append(req.url) if not req.url.startswith(base) else None)
  def visit(slug):pg.goto(base+'/ideas/'+slug+'/');assert pg.evaluate('document.documentElement.scrollWidth')==w
  def clip():return pg.evaluate('navigator.clipboard.readText()')
  visit('B002-ordercatch')
  assert pg.locator('#count').inner_text()=='5' and pg.locator('#review').inner_text()=='2'
  pg.get_by_label('Approve row 1').check();pg.get_by_label('Approve row 2').check();pg.get_by_label('Approve row 3').check()
  pg.locator('#copy-pack').click();text=clip();assert '2 × Brownies' in text and '1 × Matcha cake' in text and '3 × Butter cookies' in text and 'Saturday' not in text
  pg.locator('#copy-questions').click();assert 'Missing time' in clip() and 'cancellation' in clip()
  with pg.expect_download() as d:pg.locator('#download').click()
  assert 'ordercatch-approved' in d.value.suggested_filename
  pg.locator('#source').fill('2 brownies and 3 banana bread pickup Friday 3pm');pg.locator('#parse').click();assert 'Other numeric' in pg.locator('#rows').inner_text()
  pg.locator('#source').fill('2 brownies pickup Friday 3pm\n\n2 brownies pickup Friday 3pm');pg.locator('#parse').click();assert pg.locator('#review').inner_text()=='2'
  pg.locator('#sample').click();pg.screenshot(path=f'/tmp/qa-order-{w}.png')
  visit('B003-scopeguard')
  for id in ['old','new']:
   pg.locator('#'+id+'-file').set_input_files(str(fixtures/('scope-'+id+'.pdf')))
   expect(pg.locator('#'+id+'-status')).to_have_text(re.compile('2 candidate item rows'),timeout=30000)
   assert 'MISC Ambiguous' in pg.locator('#'+id+'-unmatched').text_content()
  pg.locator('#compare').click();assert 'Review old' in pg.locator('#error').inner_text()
  pg.locator('#old-review').check();pg.locator('#new-review').check();pg.locator('#compare').click();assert pg.locator('#delta').inner_text()=='+RM425.00'
  pg.locator('#copy-summary').click();assert '+RM425.00' in clip() and 'awaiting evidence' in clip()
  with pg.expect_download() as d:pg.locator('#download').click()
  assert 'scopeguard-change-register' in d.value.suggested_filename
  pg.screenshot(path=f'/tmp/qa-scope-{w}.png')
  visit('B004-wasteless')
  assert pg.locator('#risk').inner_text()=='RM28.00'
  pg.locator('#run-count').click();assert 'Confirm' in pg.locator('#error').inner_text()
  pg.locator('#label-check').check();pg.locator('#run-count').click();assert pg.locator('#risk').inner_text()=='RM28.00'
  pg.locator('#count-rows-0-cutoff').fill('2026-12-28');pg.locator('#label-check').check();pg.locator('#run-count').click();assert pg.locator('#risk').inner_text()=='RM70.00'
  pg.locator('#copy-actions').click();text=clip();assert 'EXCLUDE / VERIFY' in text and 'Milk M01: 10 carton' in text and 'ORDER REVIEW' in text
  assert 'Milk M01' not in text.split('EARLIEST-CUTOFF FIRST')[1]
  with pg.expect_download() as d:pg.locator('#export').click()
  assert 'wasteless-forecast' in d.value.suggested_filename
  pg.screenshot(path=f'/tmp/qa-waste-{w}.png')
  visit('B005-slotsaver')
  assert pg.locator('#matches').inner_text()=='3' and pg.locator('#recovered').inner_text()=='RM180.00'
  pg.locator('#clear').click();pg.locator('#slot-chat').fill('Sorry I need to cancel my 2pm Manicure today.');pg.locator('#draft-slot').click()
  assert pg.locator('#slot-forms-0-start').input_value()=='14:00'
  for k,v in [('staff','N1'),('duration_min','45'),('revenue','80'),('variable_cost','20')]:pg.locator('#slot-forms-0-'+k).fill(v)
  pg.locator('#queue-chat').fill('Please tell me if Manicure opens between 1pm and 4pm.');pg.locator('#draft-queue').click()
  assert not pg.locator('#queue-forms-0-contact_opt_in').is_checked()
  pg.locator('#queue-forms-0-duration_min').fill('45');pg.locator('#confirmed-open').check();pg.locator('#run-native').click();assert pg.locator('#matches').inner_text()=='0'
  pg.locator('#queue-forms-0-contact_opt_in').check();pg.locator('#run-native').click();assert pg.locator('#matches').inner_text()=='1'
  pg.get_by_role('button',name='Copy invitation').click();assert '14:00' in clip() and 'not booked until' in clip()
  with pg.expect_download() as d:pg.locator('#download').click()
  assert 'slotsaver-plan' in d.value.suggested_filename
  pg.screenshot(path=f'/tmp/qa-slot-{w}.png')
  assert pg.evaluate('document.documentElement.scrollWidth')==w
  assert not errors, errors
  assert not external, external
  print('PASS',w,'four apps, native workflow, outputs, download, no off-origin network',flush=True)
  ctx.close()
 b.close()
