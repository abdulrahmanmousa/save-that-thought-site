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
import gen
L = gen.T['en']
def page(title,body,fn):
    # Same header, footer and stylesheet as the marketing pages (gen.py).
    out = gen.head(L, title, gen.T['en']['desc'], fn) + gen.nav(L, 'doc') + f'<main class="doc">{body}</main>' + gen.footer(L) + gen.tail(L)
    open(fn,'w').write(out)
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
# index.html and ar.html are the hand-written landing pages; this script only builds the legal and support pages.
