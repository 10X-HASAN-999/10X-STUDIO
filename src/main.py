import threading, time
import flet as ft
from langs_data import LANGS, EU, START
from logic import errors, fix, run_py, gtr

PINK, CY, RED, BG, PANEL = "#ff2d95", "#00e5ff", "#ff4d5e", "#070a14", "#0d1224"
UI = {
    "live": ("লাইভ প্রিভিউ", "Live Preview"), "fix": ("অটো-ফিক্স", "Auto-Fix"),
    "guide": ("গাইড", "Guide"), "light": ("লাইট", "Light"), "on": ("চালু", "On"),
    "blink": ("ব্লিং", "Blink"), "off": ("বন্ধ", "Off"), "code": ("কোড লেখো", "Write code"),
    "preview": ("প্রিভিউ", "Preview"), "errs": ("জায়গায় ভুল", "error(s)"), "ok": ("✅ কোনো ভুল নেই", "✅ No errors"),
    "close": ("বন্ধ", "Close"), "line": ("লাইন", "line"), "fixed": ("ঠিক করা হয়েছে", "Fixed"),
    "typos": ("বানান", "spelling"), "colon": ("কোলন", "colon"), "brackets": ("বন্ধনী", "brackets"),
    "norun": ("এই ভাষা এখানে চালানো যায় না — শুধু লেখা, ভুল ধরা আর গাইড কাজ করবে।",
              "This language can't run here: you get writing, error check and the guide."),
}
st = {"bn": True, "lang": "py", "prev": False, "fix": False, "light": 0}
codes = {k: (v["s"] or START.get(k, "")) for k, v in LANGS.items()}
T = lambda k: UI[k][0 if st["bn"] else 1]


def _main(page: ft.Page):
    page.title = "10X STUDIO"
    page.bgcolor, page.padding, page.theme_mode = BG, 0, ft.ThemeMode.DARK
    glow, timers = [], {}

    def box(content, color=PINK):
        c = ft.Container(content=content, bgcolor=PANEL, border_radius=14, padding=10,
                         border=ft.border.all(1.5, color), shadow=ft.BoxShadow(blur_radius=18, color=color))
        glow.append((c, color))
        return c

    def paint_glow(on):
        for c, col in glow:
            c.shadow = ft.BoxShadow(blur_radius=18 if on else 0, color=col)
        page.update()

    def later(k, d, fn):
        if timers.get(k):
            timers[k].cancel()
        timers[k] = threading.Timer(d, fn)
        timers[k].daemon = True
        timers[k].start()

    # ---------- widgets ----------
    lbl_code = ft.Text(color="#8b96b8", size=12)
    lbl_prev = ft.Text(color="#8b96b8", size=12)
    ed = ft.TextField(value=codes["py"], multiline=True, min_lines=18, border=ft.InputBorder.NONE,
                      text_style=ft.TextStyle(font_family="monospace", size=14), cursor_color=CY,
                      on_change=lambda e: edited())
    problems = ft.Column(spacing=3)
    out = ft.Text("", font_family="monospace", size=13, color="#9dffcf", selectable=True)
    note = ft.Text("", color="#ffd400", size=13)
    prev_box = box(ft.Column([lbl_prev, out]), CY)
    prev_box.visible = False

    def check():
        errs = errors(ed.value, st["lang"])
        if not errs:
            problems.controls = [ft.Text(T("ok"), color="#00e676")]
        else:
            problems.controls = [ft.Text(f"⚠ {len(errs)} {T('errs')}", color=RED, weight=ft.FontWeight.BOLD)] + [
                ft.Text(f"{T('line')} {n}:  {s}", color=RED, font_family="monospace", size=13) for n, s in errs]

    def preview():
        out.value = run_py(ed.value) if st["lang"] == "py" else T("norun")
        page.update()

    def autofix():
        new, notes = fix(ed.value, st["lang"])
        if new != ed.value:
            ed.value = codes[st["lang"]] = new
            note.value = f"✨ {T('fixed')}: " + ", ".join(T(n) for n in notes)
            check()
            page.update()
            later("n", 4, lambda: (setattr(note, "value", ""), page.update()))

    def edited():
        codes[st["lang"]] = ed.value
        check()
        page.update()
        if st["prev"]:
            later("p", 0.5, preview)
        if st["fix"]:
            later("f", 1.2, autofix)

    dd = ft.Dropdown(options=[ft.dropdown.Option(k, v["n"]) for k, v in LANGS.items()], value="py",
                     border_color=PINK, bgcolor=PANEL, expand=True)

    def on_lang(e):
        st["lang"] = dd.value
        ed.value = codes[dd.value]
        check()
        page.update()
        if st["prev"]:
            later("p", 0.1, preview)
    dd.on_change = on_lang

    sw_prev = ft.Switch(value=False, active_color=CY)
    sw_fix = ft.Switch(value=False, active_color=PINK)
    btn_light = ft.ElevatedButton("💡", color="#ffd400", bgcolor=PANEL)
    btn_guide = ft.ElevatedButton("☰", color="#ffffff", bgcolor="#3a2a8a")
    bn_sw = ft.Switch(label="বাংলা", value=True, active_color="#00e676")

    def on_prev(e):
        st["prev"] = sw_prev.value
        prev_box.visible = st["prev"]
        page.update()
        if st["prev"]:
            preview()

    def on_fix(e):
        st["fix"] = sw_fix.value
        if st["fix"]:
            autofix()
    sw_prev.on_change, sw_fix.on_change = on_prev, on_fix

    def on_light(e):
        st["light"] = (st["light"] + 1) % 3
        refresh()
        paint_glow(st["light"] != 2)
    btn_light.on_click = on_light

    def open_guide(e):
        L, bn = LANGS[st["lang"]], st["bn"]
        body = ft.Column([
            ft.Text(L["u"] if bn else EU[st["lang"]], color="#8b96b8"),
            ft.Container(ft.Text(gtr(L["g"], bn), font_family="monospace", size=13, color="#9dffcf", selectable=True),
                         bgcolor="#060912", padding=12, border_radius=10)], scroll=ft.ScrollMode.AUTO)
        dlg = ft.AlertDialog(title=ft.Text(f"{L['n']} — {T('guide')}"), content=ft.Container(body, width=420, height=380),
                             actions=[ft.TextButton(T("close"), on_click=lambda _: page.close(dlg))])
        page.open(dlg)
    btn_guide.on_click = open_guide

    def refresh():
        sw_prev.label, sw_fix.label = T("live"), T("fix")
        btn_guide.text = "☰ " + T("guide")
        btn_light.text = f"💡 {T('light')}: {T(['on', 'blink', 'off'][st['light']])}"
        lbl_code.value, lbl_prev.value = T("code"), T("preview")
        check()
        page.update()

    def on_bn(e):
        st["bn"] = bn_sw.value
        refresh()
        if st["prev"] and st["lang"] != "py":
            preview()
    bn_sw.on_change = on_bn

    # ---------- layout ----------
    header = ft.Row([ft.Text("10X STUDIO", size=22, weight=ft.FontWeight.W_800, color=PINK), bn_sw,
                     ft.Container(expand=True), btn_guide], vertical_alignment=ft.CrossAxisAlignment.CENTER)
    main_col = ft.Column([header, ft.Row([dd]), ft.Row([sw_prev, sw_fix], wrap=True), btn_light, prev_box,
                          box(ft.Column([lbl_code, ed])), note, box(problems, RED)],
                         scroll=ft.ScrollMode.AUTO, expand=True, spacing=12)
    app = ft.Container(content=ft.SafeArea(main_col, expand=True), padding=14, left=0, top=0, right=0, bottom=0)

    # ---------- splash ----------
    logo = ft.Container(width=200, height=200, border_radius=100, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=ft.Image(src="logo.jpg", fit=ft.ImageFit.COVER), border=ft.border.all(4, PINK),
                        shadow=ft.BoxShadow(blur_radius=40, color="#aaff1744"), scale=1,
                        animate_scale=ft.Animation(1500, ft.AnimationCurve.EASE_IN_OUT))
    bar = ft.ProgressBar(value=0, width=300, color=PINK, bgcolor="#1a1f38")
    pct = ft.Text("0%", color="#8b96b8", size=13)
    splash = ft.Container(left=0, top=0, right=0, bottom=0, bgcolor=BG, animate_opacity=400, content=ft.Column([
        ft.Container(expand=True, alignment=ft.alignment.center, content=ft.Column(
            [logo, ft.Text("10X STUDIO", size=30, weight=ft.FontWeight.W_800, color="#ffffff")],
            alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=28)),
        bar, pct, ft.Container(height=40)], horizontal_alignment=ft.CrossAxisAlignment.CENTER, expand=True))

    # ---------- tap ripple ----------
    layer = ft.Stack([], left=0, top=0, right=0, bottom=0)

    def tap(e):
        r = ft.Container(left=e.global_x - 10, top=e.global_y - 10, width=20, height=20, border_radius=10,
                         border=ft.border.all(2, PINK), scale=1, opacity=1,
                         animate_scale=ft.Animation(600, ft.AnimationCurve.EASE_OUT),
                         animate_opacity=ft.Animation(600, ft.AnimationCurve.EASE_OUT))
        layer.controls.append(r)
        page.update()
        r.scale, r.opacity = 5, 0
        page.update()
        time.sleep(0.7)
        layer.controls.remove(r)
        page.update()

    stack = ft.Stack([app, splash, layer], expand=True)
    page.add(ft.GestureDetector(content=stack, on_tap_down=tap, expand=True))
    refresh()

    # 6 second loading, logo zooms in/out 3 times
    for i in range(61):
        bar.value, pct.value = i / 60, f"{i * 100 // 60}%"
        if i % 10 == 0:
            logo.scale = 1.16 if (i // 10) % 2 == 0 else 1
        page.update()
        time.sleep(0.1)
    splash.opacity = 0
    page.update()
    time.sleep(0.5)
    stack.controls.remove(splash)
    page.update()

    def blinker():
        on = True
        while True:
            time.sleep(0.6)
            if st["light"] == 1:
                on = not on
                paint_glow(on)
    threading.Thread(target=blinker, daemon=True).start()


def main(page: ft.Page):
    try:
        _main(page)
    except Exception:
        import traceback
        page.controls.clear()
        page.add(ft.SafeArea(ft.Text(traceback.format_exc(), color="#ff4d5e", selectable=True, size=12)))
        page.update()


ft.app(target=main, assets_dir="assets")
