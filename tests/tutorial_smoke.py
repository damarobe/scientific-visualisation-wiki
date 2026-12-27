"""Start a project-path server and exercise one control in every embedded tutorial."""
import os
import functools
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from tempfile import TemporaryDirectory
from pathlib import Path
from playwright.sync_api import sync_playwright
with TemporaryDirectory() as tmp,sync_playwright() as pw:
    project='scientific-visualisation-wiki'
    Path(tmp,project).symlink_to(Path('site').resolve(),target_is_directory=True)
    server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=tmp))
    Thread(target=server.serve_forever,daemon=True).start()
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
    for source in sorted(Path('docs/assets/teaching').glob('*.html')):
        key=source.stem.split('-')[0]
        page=browser.new_page();errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{server.server_port}/{project}/tutorials/workshops/{key}.html')
        frame=page.frame_locator('iframe')
        field=frame.locator('input:visible,select:visible').first
        if not field.count():field=frame.locator('button:visible').first
        field.scroll_into_view_if_needed()
        tag,kind=field.evaluate('e=>[e.tagName,e.type]')
        if kind=='range':field.focus();field.press('Home');field.press('ArrowRight')
        elif tag=='SELECT':field.select_option(index=1)
        else:field.click()
        page.wait_for_timeout(200)
        print(key,tag,kind,errors,flush=True)
        assert not errors, (key,errors)
        assert source.read_bytes()==Path('site/assets/teaching',source.name).read_bytes()
        page.close()
    browser.close();server.shutdown()
