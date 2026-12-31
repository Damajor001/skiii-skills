import asyncio, json
from playwright.async_api import async_playwright
import os, pathlib
URL = pathlib.Path(os.environ.get("DEMO", pathlib.Path(__file__).with_name("index.html"))).resolve().as_uri()
async def run(label, reduced=False, lite=False, cpu=1, w=360, h=740):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce" if reduced else "no-preference", device_scale_factor=2)
        if not lite:
            await ctx.add_init_script("Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8});Object.defineProperty(navigator,'deviceMemory',{get:()=>8});")
        if lite:
            await ctx.add_init_script("Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>4});Object.defineProperty(navigator,'deviceMemory',{get:()=>2});")
        page = await ctx.new_page()
        errs = []
        page.on("console", lambda m: errs.append(m.text) if m.type in ("error","warning") else None)
        page.on("pageerror", lambda e: errs.append(str(e)))
        cdp = await ctx.new_cdp_session(page)
        await cdp.send("Emulation.setCPUThrottlingRate", {"rate": cpu})
        await page.goto(URL); await page.wait_for_timeout(1500)
        tier = await page.evaluate("document.documentElement.dataset.motion")
        demo = await page.evaluate("window.__motionDemo || null")
        await page.screenshot(path=f"shot_{label}_top.png")
        # frame timing during interactions
        await page.evaluate("""window.__frames=[];(function f(t){window.__frames.push(t);if(window.__frames.length<400)requestAnimationFrame(f)})(performance.now())""")
        await page.click("#saveBtn"); await page.wait_for_timeout(300)
        toast_visible = await page.is_visible("#toast")
        await page.click("#sheetBtn"); await page.wait_for_timeout(600)
        await page.screenshot(path=f"shot_{label}_sheet.png")
        open_ = await page.evaluate("document.getElementById('sheetRoot').classList.contains('is-open')")
        focused = await page.evaluate("document.activeElement.id")
        await page.keyboard.press("Escape"); await page.wait_for_timeout(500)
        closed = await page.evaluate("!document.getElementById('sheetRoot').classList.contains('is-open') && document.activeElement.id")
        await page.click("#sw"); sw = await page.get_attribute("#sw", "aria-checked")
        for y in range(0, 2000, 200):
            await page.mouse.wheel(0, 200); await page.wait_for_timeout(60)
        await page.wait_for_timeout(900)
        await page.screenshot(path=f"shot_{label}_bottom.png")
        revealed = await page.evaluate("[...document.querySelectorAll('.reveal')].every(e=>getComputedStyle(e).opacity==='1')")
        bars = await page.evaluate("[...document.querySelectorAll('.bar')].map(b=>getComputedStyle(b).transform)")
        frames = await page.evaluate("window.__frames")
        d = [frames[i+1]-frames[i] for i in range(len(frames)-1)]
        long = sum(1 for x in d if x > 34)
        hscroll = await page.evaluate("document.documentElement.scrollWidth > innerWidth")
        print(json.dumps(dict(label=label, tier=tier, gsap=demo, errs=errs, toast=toast_visible, sheet_open=open_, focus=focused, after_esc_focus=closed,
              switch=sw, revealed=revealed, bars=bars[:2], frames=len(d), long_frames_over_34ms=long, avg_ms=round(sum(d)/max(len(d),1),1), hscroll=hscroll)))
        await b.close()
async def main():
    await run("full")
    await run("lite_cpu4", lite=True, cpu=4)
    await run("reduced", reduced=True)
    await run("desktop", w=1280, h=800)
if __name__ == "__main__":
    asyncio.run(main())
