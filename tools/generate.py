#!/usr/bin/env python3
"""Membuat semua aset ikon, appfilter.xml, dan daftar aplikasi. Jalankan dari akar repo:
    python3 tools/generate.py <path appfilter.xml Lawnicons>
Butuh rsvg-convert. Hasilnya di-commit, jadi build APK tidak membutuhkan script ini."""
import os, re, sys, json, shutil, subprocess

S = '<path d="%s"/>'
def stroke(d, w=2): return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def dot(x, y, r, c="#fff"): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def rect(x, y, w, h, r=1.5): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff"/>'
def ring(x, y, r, w=2): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="{w}"/>'
BUBBLE = "M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"

# key: (label, warna atas, warna bawah, simbol orisinal pada grid 24x24, [paket])
ICONS = {
 "phone": ("Telepon","#4ade80","#15803d", S%"M7 2.5l3 5-2.2 2.2c1.4 2.9 3.6 5.1 6.5 6.5l2.2-2.2 5 3-1.2 3.6c-.3 1-1.3 1.6-2.3 1.4C9.8 20.500 3.5 14.2 2 5.8 1.800 4.800 2.4 3.8 3.4 3.5z", ["com.android.contacts/dial","com.android.dialer","com.google.android.dialer"]),
 "contacts": ("Kontak","#60a5fa","#1d4ed8", dot(12,8,4.5)+S%"M3.5 21c.5-5 4-7.5 8.500-7.500s8 2.500 8.500 7.500z", ["com.android.contacts"]),
 "messages": ("Pesan","#38bdf8","#0369a1", S%BUBBLE, ["com.android.mms","com.google.android.apps.messaging"]),
 "settings": ("Pengaturan","#94a3b8","#334155", stroke("M3 6h18M3 12h18M3 18h18")+dot(8,6,2.8)+dot(16,12,2.8)+dot(10,18,2.8), ["com.android.settings"]),
 "camera": ("Kamera","#52525b","#18181b", rect(2,6,20,14,3)+rect(8,3,8,5)+dot(12,13,4.5,"#27272a")+dot(12,13,2), ["com.oplus.camera","com.oppo.camera"]),
 "gallery": ("Galeri","#f472b6","#be185d", ring(12,12,9.5)+dot(8.500,9,2)+S%"M4 18l6-7 4 4.500 2.500-2.500L20 17c-4 5-12 5-16 1z", ["com.coloros.gallery3d"]),
 "clock": ("Jam","#3f3f46","#09090b", ring(12,12,9.500)+stroke("M12 6.500V12l4 2.500"), ["com.coloros.alarmclock","com.android.deskclock","com.google.android.deskclock"]),
 "calendar": ("Kalender","#fb7185","#be123c", stroke("M4 5h16v16H4zM4 10h16M8 2.500v5M16 2.500v5")+rect(7,13,4,4,1), ["com.coloros.calendar","com.android.calendar"]),
 "calculator": ("Kalkulator","#fbbf24","#c2410c", stroke("M4 7.500h7M7.500 4v7M14 7.500h6M4.500 14.500l6 6M10.500 14.500l-6 6M14 15h6M14 20h6"), ["com.coloros.calculator","com.google.android.calculator"]),
 "files": ("File","#facc15","#ca8a04", S%"M2 6a2 2 0 0 1 2-2h5l3 3h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2z", ["com.coloros.filemanager","com.google.android.apps.nbu.files"]),
 "recorder": ("Perekam","#f87171","#991b1b", rect(8.500,2,7,13,3.500)+stroke("M5 11a7 7 0 0 0 14 0M12 18v4"), ["com.coloros.soundrecorder","com.oplus.soundrecorder"]),
 "compass": ("Kompas","#475569","#0f172a", ring(12,12,9.500)+S%"M16.500 7.500l-2.800 6.200-6.200 2.800 2.800-6.200z", ["com.coloros.compass2"]),
 "weather": ("Cuaca","#7dd3fc","#2563eb", dot(9,8,4.500,"#fde047")+S%"M8 20a4.500 4.500 0 0 1 0-9 6 6 0 0 1 11.500 1.500A3.800 3.800 0 0 1 18 20z", ["com.coloros.weather2","com.coloros.weather","com.oplus.weather"]),
 "browser": ("Browser","#2dd4bf","#0f766e", ring(12,12,9.500)+stroke("M2.500 12h19M12 2.500c-6 5-6 14 0 19M12 2.500c6 5 6 14 0 19",1.600), ["com.heytap.browser","com.android.browser"]),
 "downloads": ("Unduhan","#34d399","#047857", stroke("M12 3v12M6.500 10L12 15.500 17.500 10M4 20.500h16",2.600), ["com.android.providers.downloads.ui","com.android.documentsui","com.google.android.documentsui"]),
 "search": ("Google","#818cf8","#3730a3", ring(10,10,6.500,3)+stroke("M15 15l6 6",3), ["com.google.android.googlequicksearchbox"]),
 "mail": ("Gmail","#fb923c","#dc2626", rect(2,5,20,14,2.500)+'<path d="M3.500 7l8.500 7 8.500-7" fill="none" stroke="#c2410c" stroke-width="1.800"/>', ["com.google.android.gm"]),
 "web": ("Chrome","#a78bfa","#6d28d9", stroke("M3 4.500h18v15H3zM3 9.500h18")+dot(6,7,1)+dot(9,7,1), ["com.android.chrome"]),
 "maps": ("Maps","#4ade80","#0e7490", S%"M12 2a7.500 7.500 0 0 1 7.500 7.500C19.500 15 12 22 12 22S4.500 15 4.500 9.500A7.500 7.500 0 0 1 12 2z"+dot(12,9.500,3,"#15803d"), ["com.google.android.apps.maps"]),
 "drive": ("Drive","#22d3ee","#0e7490", S%"M2 6a2 2 0 0 1 2-2h5l3 3h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2z"+'<path d="M8 17a2.500 2.500 0 0 1 .5-5 3.500 3.500 0 0 1 6.800.5 2.300 2.300 0 0 1-.3 4.500z" fill="#0e7490"/>', ["com.google.android.apps.docs"]),
 "photos": ("Foto","#c084fc","#7e22ce", stroke("M7 3h14v14")+rect(3,7,14,14,2)+'<path d="M5 19l4-6 3 3.500 1.500-1.500 2 4z" fill="#7e22ce"/>', ["com.google.android.apps.photos"]),
 "store": ("Play Store","#2dd4bf","#1d4ed8", S%"M4 8h16l-1.200 13H5.200z"+stroke("M8.500 10V7a3.500 3.500 0 0 1 7 0v3"), ["com.android.vending"]),
 "video": ("YouTube","#57534e","#1c1917", rect(2,5,20,14,2)+''.join(f'<rect x="{x}" y="{y}" width="2" height="2" fill="#292524"/>' for x in (4,9,13,18) for y in (7,15))+'<rect x="4" y="10.500" width="16" height="3" fill="#ef4444"/>', ["com.google.android.youtube"]),
 "music": ("YT Music","#f43f5e","#701a75", dot(7,18,3.500)+dot(18,16,3.500)+stroke("M9.500 18V6l11-2.500V16",2.200), ["com.google.android.apps.youtube.music"]),
 "meet": ("Meet","#34d399","#0f766e", dot(8,8,3.500)+dot(17,9,2.800)+S%"M1.500 20c.3-4.500 3-6.500 6.500-6.500s6.200 2 6.500 6.500zM15 14c4-1 7.200 1 7.500 5H16z", ["com.google.android.apps.tachyon","com.google.android.apps.meetings"]),
 "gcal": ("Google Kalender","#60a5fa","#4338ca", stroke("M4 5h16v16H4zM4 10h16M8 2.500v5M16 2.500v5")+dot(9,15.500,2)+dot(15,15.500,2), ["com.google.android.calendar"]),
 "keep": ("Keep","#fde047","#d97706", S%"M5 3h14v12l-6 6H5z"+'<path d="M8 8h8M8 12h6" stroke="#d97706" stroke-width="1.800"/>', ["com.google.android.keep"]),
 "translate": ("Terjemahan","#93c5fd","#4f46e5", stroke("M2.500 5.500h11M8 3v2.500M11.500 5.500C10.500 10 7 13 3 14.500M5.500 8.500c1.500 3 3.500 4.500 6.500 6M12 21l4.500-10L21 21M13.800 17.500h5.400",1.800), ["com.google.android.apps.translate"]),
 "chat": ("WhatsApp","#86efac","#059669", S%BUBBLE+dot(7.500,11,1.500,"#059669")+dot(12,11,1.500,"#059669")+dot(16.500,11,1.500,"#059669"), ["com.whatsapp"]),
 "portrait": ("Instagram","#e879f9","#9d174d", stroke("M4 3h16v18H4z")+dot(12,9.500,3)+S%"M7 18c.5-3 2.500-4.500 5-4.500s4.500 1.500 5 4.500z", ["com.instagram.android"]),
 "people": ("Facebook","#38bdf8","#1e3a8a", dot(12,7,3.500)+dot(4.500,10,2.500)+dot(19.500,10,2.500)+S%"M6.500 20c.3-5 2.500-7.500 5.500-7.500s5.200 2.500 5.500 7.500zM.8 19c.2-3.500 1.700-5 4.200-5l1 .3L5 19zM23.200 19c-.2-3.500-1.700-5-4.200-5l-1 .3 1 4.700z", ["com.facebook.katana"]),
 "clips": ("TikTok","#44403c","#0c0a09", stroke("M6 2.500h12v19H6z")+S%"M9.500 8l6 4-6 4z", ["com.zhiliaoapp.musically","com.ss.android.ugc.trill"]),
 "flash": ("Snapchat","#fde047","#ea580c", S%"M14 1.500L4 13.500h6.500L9 22.500 20 9.500h-7z", ["com.snapchat.android"]),
 "board": ("Pinterest","#fda4af","#9f1239", rect(3,3,8,11)+rect(13,3,8,7)+rect(3,16,8,5)+rect(13,12,8,9), ["com.pinterest"]),
 "chats": ("Telegram","#67e8f9","#0284c7", S%"M3 3h12a1.500 1.500 0 0 1 1.500 1.500V11A1.500 1.500 0 0 1 15 12.500H8L4 16v-3.500H3A1.500 1.500 0 0 1 1.500 11V4.500A1.500 1.500 0 0 1 3 3z"+S%"M18.500 8.500H21A1.500 1.500 0 0 1 22.500 10v7a1.500 1.500 0 0 1-1.500 1.500h-1V22l-4-3.500h-6A1.500 1.500 0 0 1 8.500 17v-2.500h8.500a1.500 1.500 0 0 0 1.500-1.500z", ["org.telegram.messenger"]),
 "headset": ("Discord","#a5b4fc","#4f46e5", stroke("M4 15v-3a8 8 0 0 1 16 0v3",2.500)+rect(2.500,13,5,8,2)+rect(16.500,13,5,8,2), ["com.discord"]),
 "posts": ("X","#3f3f46","#000000", stroke("M4 5h16M4 10h11M4 15h16M4 20h9",2.400), ["com.twitter.android"]),
 "document": ("Word","#60a5fa","#1e40af", S%"M5 2h10l5 5v15H5z"+'<path d="M8 10h9M8 14h9M8 18h6" stroke="#1e40af" stroke-width="1.800"/>', ["com.microsoft.office.word"]),
 "sheet": ("Excel","#4ade80","#166534", rect(3,3,18,18,2)+'<path d="M3 9h18M3 15h18M9 3v18M15 3v18" stroke="#166534" stroke-width="1.500"/>', ["com.microsoft.office.excel"]),
 "slides": ("PowerPoint","#fdba74","#c2410c", rect(2,3,20,14,2)+stroke("M12 17v3M8 21.500h8")+'<path d="M7 14v-3M12 14V7M17 14V9" stroke="#c2410c" stroke-width="2.500"/>', ["com.microsoft.office.powerpoint"]),
 "cloud": ("OneDrive","#7dd3fc","#075985", S%"M6.500 19a5 5 0 0 1-.5-10 7 7 0 0 1 13.500 1.500A4.300 4.300 0 0 1 18 19z", ["com.microsoft.skydrive"]),
 "blocks": ("Notion","#e7e5e4","#78716c", rect(3,3,8,8)+rect(13,3,8,8)+rect(3,13,8,8)+ring(17,17,3.500), ["notion.id"]),
 "brush": ("Canva","#5eead4","#7c3aed", S%"M20 2l2 2-9 11-4-4zM8 13c3 0 4 2 3.500 4.500C10.500 21 6 22 2 21c3-1.500 1.500-3 2.500-5.500.7-1.700 2-2.500 3.500-2.500z", ["com.canva.editor"]),
 "idea": ("ChatGPT","#6ee7b7","#134e4a", S%"M12 2a7 7 0 0 1 4 12.700V17H8v-2.300A7 7 0 0 1 12 2z"+rect(8.500,18.500,7,2,1)+rect(9.500,21,5,1.800,.9), ["com.openai.chatgpt"]),
}

SIZE, R = 288, 84  # kanvas penuh, radius 29%
# Ikon berlatar terang: warna simbol
LIGHT = {"clock": "#334155", "camera": "#3f3f46", "calculator": "#ea580c", "gcal": "#4338ca",
         "blocks": "#44403c", "mail": "#dc2626", "photos": "#9333ea"}
def grad(a, b): return f'<linearGradient id="g" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def defs(a, b):
    return ('<defs>' + grad(a, b) +
      '<radialGradient id="hi" cx="0.3" cy="0" r="0.9"><stop offset="0" stop-color="#fff" stop-opacity="0.45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      '<linearGradient id="lo" x1="0" y1="0" x2="0" y2="1"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.16"/></linearGradient>'
      '<linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.7"/><stop offset="0.45" stop-color="#fff" stop-opacity="0.05"/><stop offset="1" stop-color="#fff" stop-opacity="0.25"/></linearGradient>'
      '</defs>')
def plate(a, b, x, w, r):
    """Latar mengilap pada persegi (x, x, w, w) dengan radius r."""
    box = f'x="{x}" y="{x}" width="{w}" height="{w}" rx="{r}"'
    return defs(a, b) + "".join(f'<rect {box} fill="url(#{i})"/>' for i in ("g", "hi", "lo"))
def glyph(canvas, box, g):
    o = (canvas - box) / 2
    return ('<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="170%">'
            '<feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.22"/></filter></defs>'
            f'<g filter="url(#sh)"><g transform="translate({o},{o}) scale({box/24})" fill="#fff">{g}</g></g>')
# Mode gelap: latar hitam, simbol berwarna. Warna pengganti untuk ikon yang aslinya gelap/netral.
DARK_INK = {"clock": "#e2e8f0", "camera": "#d4d4d8", "compass": "#cbd5e1", "clips": "#e7e5e4", "video": "#e7e5e4",
            "posts": "#e4e4e7", "settings": "#cbd5e1", "blocks": "#d6d3d1", "gcal": "#818cf8", "mail": "#f87171", "photos": "#c084fc"}
DARK_BG = ("#24242b", "#08080b")
def dark_glyph(k, a, g):
    ink = DARK_INK.get(k, a)
    def sub(m):
        attr, c = m[1], m[2]
        if c == "fde047": return m[0]                          # matahari tetap kuning
        if c == "ef4444": return m[0]                          # aksen merah tetap
        return f'{attr}="{ink if c == "fff" else DARK_BG[1]}"'  # putih jadi tinta, detail jadi gelap
    return re.sub(r'(fill|stroke)="#([0-9a-f]{3,6})"', sub, g), ink
def dark_body(canvas, k, a, g):
    g, ink = dark_glyph(k, a, g)
    return glyph(canvas, 168, g).replace('fill="#fff">', f'fill="{ink}">')

def png(path, size, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">{body}</svg>'
    subprocess.run(["rsvg-convert", "-o", path], input=svg.encode(), check=True)
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(text)

M = "app/src/main"; BM = "app/src/bitmap/res/drawable-nodpi"; AD = "app/src/adaptive/res"
BMN, ADN = "app/src/bitmap/res/drawable-night-nodpi", AD + "/drawable-night-nodpi"
for d in (BM, BMN, ADN, AD + "/drawable-anydpi-v26", AD + "/drawable-nodpi"):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
rim = f'<rect x="2" y="2" width="{SIZE-4}" height="{SIZE-4}" rx="{R-2}" fill="none" stroke="url(#rim)" stroke-width="4"/>'
for k, (label, a, b, g, _) in ICONS.items():
    png(f"{BMN}/ic_{k}.png", SIZE, plate(*DARK_BG, 0, SIZE, R).replace('url(#hi)"', 'url(#hi)" opacity="0.3"') + rim.replace('stroke="url(#rim)"', 'stroke="url(#rim)" opacity="0.45"') + dark_body(SIZE, k, a, g))
    png(f"{ADN}/bg_{k}.png", 432, defs(*DARK_BG) + '<rect width="432" height="432" fill="url(#g)"/>' + plate(*DARK_BG, 72, 288, 0).replace('url(#hi)"', 'url(#hi)" opacity="0.3"'))
    png(f"{ADN}/fg_{k}.png", 432, dark_body(432, k, a, g))
    ink = LIGHT.get(k)
    if ink:
        # simbol gelap pada latar terang; detail di dalam simbol pejal menjadi putih
        a, b = "#ffffff", "#d5dbe6"
        g = re.sub(r'(fill|stroke)="#(?:fff|27272a|c2410c|7e22ce)"', lambda m: f'{m[1]}="{ink if m[0].endswith(chr(35)+"fff"+chr(34)) else "#fff"}"', g)
        g = f'<g fill="{ink}">{g}</g>'
    body = glyph(SIZE, 168, g)
    if ink: body = body.replace('fill="#fff">', f'fill="{ink}">')
    png(f"{BM}/ic_{k}.png", SIZE, plate(a, b, 0, SIZE, R) + rim + body)
    # Adaptive: lapisan 108dp = 432px, area terlihat 72dp = 288px, simbol sama besar dengan varian bitmap
    png(f"{AD}/drawable-nodpi/bg_{k}.png", 432, defs(a, b) + '<rect width="432" height="432" fill="url(#g)"/>' + plate(a, b, 72, 288, 0))
    fg = glyph(432, 168, g)
    if ink: fg = fg.replace('fill="#fff">', f'fill="{ink}">')
    png(f"{AD}/drawable-nodpi/fg_{k}.png", 432, fg)
    write(f"{AD}/drawable-anydpi-v26/ic_{k}.xml",
      '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
      f'    <background android:drawable="@drawable/bg_{k}"/>\n    <foreground android:drawable="@drawable/fg_{k}"/>\n</adaptive-icon>\n')

# Fallback untuk aplikasi tanpa ikon khusus
os.makedirs(M + "/res/drawable-nodpi", exist_ok=True)
png(M + "/res/drawable-nodpi/iconback.png", SIZE, plate("#f8fafc", "#cbd5e1", 0, SIZE, R) + rim)
png(M + "/res/drawable-nodpi/iconmask.png", SIZE, f'<path fill="#000" fill-rule="evenodd" d="M0 0H{SIZE}V{SIZE}H0z M{R} 0H{SIZE-R}A{R} {R} 0 0 1 {SIZE} {R}V{SIZE-R}A{R} {R} 0 0 1 {SIZE-R} {SIZE}H{R}A{R} {R} 0 0 1 0 {SIZE-R}V{R}A{R} {R} 0 0 1 {R} 0z"/>')
png(M + "/res/drawable-nodpi/iconupon.png", SIZE, "")

# Pemetaan: hanya komponen yang tercatat di appfilter Lawnicons
src = open(sys.argv[1], encoding="utf-8").read()
comps = sorted({(p, p + a if a.startswith(".") else a) for p, a in re.findall(r'ComponentInfo\{([^/}"]+)/([^}"]+)\}', src)})
# com.android.contacts memuat Telepon dan Kontak sekaligus: dibedakan dari nama activity
def pick(pkg, act):
    if pkg == "com.android.contacts":
        return "phone" if re.search("dial|call|twelvekey", act, re.I) else "contacts"
    for k, v in ICONS.items():
        if pkg in v[4]: return k
items, mapped = [], {}
for pkg, act in comps:
    if act.startswith("."): act = pkg + act
    k = pick(pkg, act)
    if k:
        items.append(f'    <item component="ComponentInfo{{{pkg}/{act}}}" drawable="ic_{k}"/>')
        mapped.setdefault(k, set()).add(pkg)
xml = ('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <iconback img1="iconback"/>\n    <iconmask img1="iconmask"/>\n'
       '    <iconupon img1="iconupon"/>\n    <scale factor="1.0"/>\n' + "\n".join(items) + "\n</resources>\n")
write(M + "/res/xml/appfilter.xml", xml); write(M + "/assets/appfilter.xml", xml)
dr = ('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <version>1</version>\n    <category title="Semua"/>\n'
      + "".join(f'    <item drawable="ic_{k}"/>\n' for k in ICONS) + "</resources>\n")
write(M + "/res/xml/drawable.xml", dr); write(M + "/assets/drawable.xml", dr)
write(M + "/res/values/icon_pack.xml", '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string-array name="icon_pack">\n'
      + "".join(f'        <item>ic_{k}</item>\n' for k in ICONS) + "    </string-array>\n</resources>\n")
write(M + "/assets/supported.json", json.dumps([{"icon": "ic_" + k, "label": v[0], "packages": sorted(mapped.get(k, []))} for k, v in ICONS.items()], indent=1))

# Ikon aplikasi pendamping
logo = rect(3,3,8,8,2.500)+rect(13,3,8,8,2.500)+rect(3,13,8,8,2.500)+rect(13,13,8,8,2.500)
png(M + "/res/drawable-nodpi/logo.png", SIZE, plate("#34d399", "#1d4ed8", 0, SIZE, R) + rim + glyph(SIZE, 168, logo))
png(M + "/res/drawable-nodpi/logo_fg.png", 432, glyph(432, 168, logo))
missing = [v[0] for k, v in ICONS.items() if k not in mapped]
print(f"{len(ICONS)} ikon, {len(items)} komponen, tanpa komponen: {missing}")
