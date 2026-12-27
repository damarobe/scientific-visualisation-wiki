"""Verify every assessment and force the WebGL fallback in Chromium."""
import os
from playwright.sync_api import sync_playwright
base=os.environ['BASE_URL']
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-webgl'])
    p=browser.new_page()
    p.goto(base+'quizzes/index.html')
    forms=p.locator('form.check')
    assert forms.count()==24
    for form in forms.all():
        field=form.locator('select,input')
        answer=form.get_attribute('data-quiz')
        if field.evaluate('e=>e.tagName')=='SELECT':
            choices=field.locator('option').all_text_contents()[1:]
            field.select_option(label=next(v for v in choices if v.lower()!=answer))
        else:field.fill('999')
        form.locator('button').click();assert 'Try again' in form.locator('output').inner_text()
        if field.evaluate('e=>e.tagName')=='SELECT':field.select_option(label=next(v for v in choices if v.lower()==answer))
        else:field.fill(answer)
        form.locator('button').click();assert 'Correct.' in form.locator('output').inner_text()
    p.goto(base);assert '24 of 24' in p.locator('#progress').inner_text()
    p.goto(base+'tutorials/projection.html');p.locator('#loadProjection').click()
    p.locator('#plane .main-svg').first.wait_for()
    assert 'WebGL unavailable' in p.locator('#projectionStatus').inner_text()
    print('All 24 assessments accepted retries and saved completion. WebGL-disabled fallback rendered the planar chart.')
