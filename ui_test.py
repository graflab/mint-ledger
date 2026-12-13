"""Optional test dependencies: Playwright for Python and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from pools import sample,render
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True)
    for width in [1280,360]:
        page=b.new_page(viewport=dict(width=width,height=840),offline=True)
        errors=[]
        page.on('pageerror',lambda err:errors.append(err))
        page.goto(Path('example.html').resolve().as_uri())
        def snap(n):
            if width==1280: page.screenshot(path=f'screen-{n}.png')
        assert page.locator('article').count()==5
        assert '1 of 6' in page.inner_text('#story')
        assert page.locator('details[open] code').count()==2
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        snap(1)
        page.click('#many')
        assert page.locator('article').count()==1 and 'PINE' in page.inner_text('#rows')
        assert page.get_attribute('#many','aria-pressed')=='true'
        snap(2)
        page.click('#all')
        page.locator('summary').filter(has_text='PINE').click()
        page.locator('summary').filter(has_text='DUSK').click()
        assert page.locator('details[open] code').count()==1
        assert '2 pools' in page.inner_text('details[open]')
        snap(3)
        o=sample()
        o['data']=o['data'][:2]
        o['data'][0]['attributes']['reserve_in_usd']=None
        page.goto('about:blank')
        page.set_content(render(o,'Synthetic check'))
        assert '1 missing' in page.inner_text('details') or '1 missing' in page.text_content('details')
        page.click('#many')
        assert 'No shared' in page.inner_text('#rows')
        assert not errors
        print(width,'px • 11 checks passed offline')
        page.close()
    b.close()
