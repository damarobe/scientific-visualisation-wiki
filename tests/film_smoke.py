"""Start a project-path server and verify advancing canvas frames in every embedded film."""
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
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for source in sorted(Path('docs/assets/films').glob('*.html')):
        key=source.stem
        page=browser.new_page(viewport={"width":1000,"height":700});errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{server.server_port}/{project}/animations/films/{key}.html')
        frame=page.frame_locator('iframe')
        frame.locator('button:visible').first.click(timeout=12000)
        canvas=frame.locator('canvas').first
        first=canvas.screenshot(timeout=12000)
        page.wait_for_timeout(450)
        second=canvas.screenshot(timeout=12000)
        assert first!=second, f'{key}: no frame change observed'
        assert not errors,(key,errors)
        print(key,'playback advanced',flush=True)
        assert source.read_bytes()==Path('site/assets/films',source.name).read_bytes()
        page.close()
    browser.close();server.shutdown()
