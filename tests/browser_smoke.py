"""Run against the built site served at BASE_URL, using a local Chromium."""
import os
from playwright.sync_api import sync_playwright
base=os.getenv('BASE_URL','http://127.0.0.1:8751/scientific-visualisation-wiki/')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':1360,'height':920})
    for i in range(1,9):
        p.goto(base+f'tutorials/l{i}.html')
        def btn(name):return p.get_by_role('button',name=name,exact=True)
        btn('Step forward').click();assert p.locator('viz-lab input').input_value()=='2'
        btn('Replay').click();p.wait_for_timeout(800);btn('Pause').click();assert int(p.locator('viz-lab input').input_value())>=2
        btn('Reset').click();assert p.locator('viz-lab input').input_value()=='1'
        sel=p.locator('form select')
        answer=p.locator('form.check').get_attribute('data-quiz')
        opt=next(v for v in sel.locator('option').all_text_contents() if v.lower()==answer)
        sel.select_option(label=opt);btn('Check').click();assert 'Correct.' in p.locator('form output').inner_text()
    p.goto(base);assert '8 of 24' in p.locator('#progress').inner_text()
    p.goto(base+'concepts/graph.html');p.select_option('#focus','l7');p.locator('#network svg a').nth(1).click();assert p.url.startswith(base)
    p.goto(base+'tutorials/projection.html');p.locator('#loadProjection').click();p.locator('#plane .main-svg').first.wait_for();p.locator('#rotation').fill('90')
    print('3D canvas:',p.locator('#volume canvas').count(),'fallback:',p.locator('#projectionStatus').inner_text())
    p.goto(base+'lectures/l3.html');p.locator('.course-flow svg').wait_for()
    p.goto(base+'lectures/l6.html');p.locator('mjx-container').first.wait_for()
    p.goto(base+'notebooks/index.html');p.locator('#run').click()
    p.wait_for_function("document.querySelector('#result').textContent.includes('12 10 20.0 50')",timeout=60000)
    p.set_viewport_size({'width':390,'height':844});p.goto(base+'lectures/l7.html')
    p.locator('label.md-header__button[for="__drawer"]').first.click();assert p.locator('#__drawer').is_checked()
    p.goto(base+'tutorials/l7.html');assert p.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    print('Desktop controls, quiz persistence, graph navigation, projection, Mermaid, MathJax and mobile navigation/layout passed.')
