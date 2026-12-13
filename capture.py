"""Optional local capture with Playwright Chromium. No network access needed."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    ctx=browser.new_context(viewport={'width':1280,'height':920},offline=True,record_video_dir='capture',record_video_size={'width':1280,'height':920})
    page=ctx.new_page()
    page.goto(Path('index.html').resolve().as_uri())
    page.locator('article').first.wait_for()
    page.screenshot(path='overview.png')
    page.wait_for_timeout(5000)
    page.click('#many')
    assert page.locator('article').count()==1
    page.screenshot(path='shared.png')
    page.wait_for_timeout(5000)
    page.click('#all')
    page.locator('summary').filter(has_text='PINE').click()
    page.locator('summary').filter(has_text='DUSK').click()
    assert page.locator('details[open] code').count()==1
    page.screenshot(path='one-mint.png')
    page.wait_for_timeout(5000)
    page.locator('#input').set_input_files('example.json')
    page.get_by_text('This is an invented example.',exact=True).wait_for()
    page.wait_for_timeout(4000)
    page.click('#reset')
    page.wait_for_timeout(2500)
    ctx.close()
    video=page.video.path()
    browser.close()
subprocess.run(['ffmpeg','-n','-loglevel','error','-i',str(video),'-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','mint-ledger.mp4'],check=True)
