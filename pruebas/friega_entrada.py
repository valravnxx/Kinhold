import sys,io,math
from playwright.sync_api import sync_playwright
cal=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_context(locale=sys.argv[2],viewport={'width':1100,'height':680}).new_page();er=[]
    g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda x:er.append(str(x)))
    g.goto('file:///home/claude/bw/Fregar el cuter.html?calidad='+cal);g.wait_for_function('window.LISTO',timeout=300000);g.wait_for_timeout(3000);g.screenshot(path=f'/home/claude/bw/capt/fr_f_{cal}0.png',timeout=120000)
    print(g.evaluate("[...document.querySelectorAll('#portada button')].map(b=>b.textContent)"));g.evaluate("[...document.querySelectorAll('#portada button')].find(b=>/^(Entrar|Enter)$/.test(b.textContent)).click()")
    g.wait_for_timeout(20000);g.keyboard.press('KeyE');g.keyboard.press('KeyG');g.wait_for_timeout(4000);g.screenshot(path=f'/home/claude/bw/capt/fr_f_{cal}1.png',timeout=120000)
    g.mouse.move(550,340);g.mouse.down()
    for i in range(25): g.mouse.move(550+220*math.sin(i*.6),330+60*math.sin(i*.2));g.wait_for_timeout(700)
    g.mouse.up();g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/bw/capt/fr_f_{cal}2.png',timeout=120000);print(cal,er[:4]);b.close()
