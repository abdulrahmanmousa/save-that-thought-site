import re,html,sys
def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'(?<![\w*])_(.+?)_(?![\w*])',r'<em>\1</em>',s)
    s=re.sub(r'([\w.+-]+@[\w-]+\.[\w.]+)',r'<a href="mailto:\1">\1</a>',s)
    return s
def md(text):
    out=[];lines=text.split('\n');i=0;mode=None;lst=None
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst=None
    for ln in lines:
        if ln.strip()=='---' : continue
        if ln.startswith('## العربية'):
            close(); out.append('</section><section dir="rtl" lang="ar"><h2>العربية</h2>'); continue
        if ln.startswith('## English'):
            close(); out.append('<section lang="en"><h2>English</h2>'); continue
        m=re.match(r'^(#{1,3}) (.*)',ln)
        if m: close(); n=len(m.group(1)); out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        m=re.match(r'^- (.*)',ln)
        if m:
            if lst!='ul': close(); out.append('<ul>'); lst='ul'
            out.append(f'<li>{inline(m.group(1))}</li>'); continue
        m=re.match(r'^\d+\. (.*)',ln)
        if m:
            if lst!='ol': close(); out.append('<ol>'); lst='ol'
            out.append(f'<li>{inline(m.group(1))}</li>'); continue
        if not ln.strip(): close(); continue
        close(); out.append(f'<p>{inline(ln)}</p>')
    close(); return '\n'.join(out)+'</section>'
CSS='''body{font:17px/1.65 -apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;max-width:760px;margin:0 auto;padding:32px 20px 80px;color:#14201d;background:#fbfdfc}
h1{font-size:34px;letter-spacing:-.02em;margin:.2em 0}h2{margin-top:2em;border-top:1px solid #dfe8e5;padding-top:1em}a{color:#0f8a72}
nav{display:flex;gap:18px;flex-wrap:wrap;margin-bottom:28px;font-weight:600}nav a{text-decoration:none}
section[dir=rtl]{text-align:right}li{margin:.35em 0}em{color:#5b6b67}footer{margin-top:60px;color:#5b6b67;font-size:14px}
.card{background:#fff;border:1px solid #dfe8e5;border-radius:16px;padding:18px 22px;margin:14px 0}@media(prefers-color-scheme:dark){body{background:#0c1412;color:#e6efec}.card{background:#121c19;border-color:#223630}h2{border-color:#223630}em{color:#9fb3ae}a{color:#5fe0c0}}'''
def page(title,body,fn):
    nav='<nav><a href="./">Save That Thought</a><a href="support.html">Support</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>'
    open(fn,'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body>{nav}{body}<footer>© 2026 Abdulrahman Mousa</footer></body></html>')
priv=open(sys.argv[1]).read(); terms=open(sys.argv[2]).read()
def strip_fm(t): return re.sub(r'^---\ntitle:.*?\n---\n','',t,flags=re.S)
b=md(strip_fm(priv)); b=b.replace('</section>','',1) if b.startswith('</section>') else b
page('Save That Thought Privacy Policy',b.replace('<h1>','<h1>',1),'privacy.html')
page('Save That Thought Terms of Use',md(strip_fm(terms)),'terms.html')
page('Save That Thought Support','''<h1>Support / الدعم</h1>
<p>Save That Thought is a voice-first note inbox: say or type a thought and it is cleaned up and filed into the right folder.</p>
<p><strong>Contact:</strong> <a href="mailto:abdomousa20102011@gmail.com">abdomousa20102011@gmail.com</a> — we reply within a few days.</p>
<section lang="en"><h2>Common questions</h2>
<div class="card"><strong>How do I delete my account and data?</strong><br>Settings → Account → Delete account. This permanently deletes your cloud data. Notes on your phone stay until you delete them.</div>
<div class="card"><strong>How do I turn off AI filing?</strong><br>Settings → Account and withdraw AI permission. New thoughts then stay in Inbox and nothing is sent to the AI.</div>
<div class="card"><strong>How do I back up my notes?</strong><br>Settings → Back up everything. You can restore from the same place.</div>
<div class="card"><strong>How do I cancel Pro?</strong><br>Subscriptions are managed by Apple: Settings → Apple ID → Subscriptions.</div>
<div class="card"><strong>Voice did not catch my words.</strong><br>Allow the microphone and speech recognition in iOS Settings, then tap Talk again. You can always type instead.</div></section>
<section dir="rtl" lang="ar"><h2>أسئلة شائعة</h2>
<div class="card"><strong>كيف أحذف حسابي وبياناتي؟</strong><br>الإعدادات ← الحساب ← حذف الحساب. تُحذف بياناتك السحابية نهائيًا، وتبقى الملاحظات على هاتفك حتى تحذفها.</div>
<div class="card"><strong>كيف أوقف التصنيف بالذكاء الاصطناعي؟</strong><br>من الإعدادات ← الحساب اسحب إذن الذكاء الاصطناعي. ستبقى الأفكار الجديدة في الوارد ولن يُرسل شيء.</div>
<div class="card"><strong>كيف أنسخ ملاحظاتي احتياطيًا؟</strong><br>الإعدادات ← نسخ احتياطي لكل شيء، ومن المكان نفسه يمكنك الاستعادة.</div>
<div class="card"><strong>كيف ألغي اشتراك Pro؟</strong><br>تُدار الاشتراكات من Apple: الإعدادات ← Apple ID ← الاشتراكات.</div>
<div class="card"><strong>لم يلتقط الصوت كلامي.</strong><br>اسمح بالميكروفون والتعرّف على الكلام من إعدادات iOS ثم اضغط «تحدّث» مجددًا. يمكنك الكتابة دائمًا.</div></section>''','support.html')
page('Save That Thought','''<h1>Save That Thought</h1><p>Say it or type it. It is cleaned up and filed into the right folder, with your dates and reminders understood.</p>
<p><a href="support.html">Support</a> · <a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a></p>''','index.html')
