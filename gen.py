"""Builds the marketing pages (Home, Pricing, Download) in English and Arabic from one template.
Run: python3 gen.py   (build.py still builds privacy, terms and support from the app repo's docs.)
Set APP_STORE_URL once the iPhone app is public: every "Get early access" button becomes "Download on the App Store"."""
import os, html

APP_STORE_URL = ''  # e.g. 'https://apps.apple.com/app/id0000000000'
WEB_APP_URL = 'https://abdulrahmanmousa.github.io/save-that-thought-site/app/'
# The notarized Mac DMG, attached to this repo's latest GitHub release.
MAC_DMG_URL = 'https://github.com/abdulrahmanmousa/save-that-thought-site/releases/latest/download/SaveThatThought.dmg'
SUPPORT_EMAIL = 'abdomousa20102011@gmail.com'

def ic(path, extra=''):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{path}</svg>'
I = {
 'mic': ic('<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>'),
 'folder': ic('<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'),
 'bell': ic('<path d="M6 16V11a6 6 0 1 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>'),
 'cal': ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
 'check': ic('<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 12.5l3 3 5-6"/>'),
 'search': ic('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>'),
 'widget': ic('<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>'),
 'cmd': ic('<path d="M9 6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3z"/>'),
 'share': ic('<path d="M12 3v12M7 8l5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>'),
 'import': ic('<path d="M12 3v12M7 10l5 5 5-5"/><path d="M5 21h14"/>'),
 'lock': ic('<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'),
 'moon': ic('<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'),
 'flag': ic('<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>'),
 'spark': ic('<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 17l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>'),
 'globe': ic('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'),
 'habit': ic('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>'),
 'eye': ic('<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
 'trash': ic('<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14"/>'),
 'nosell': ic('<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>'),
 'quote': ic('<path d="M7 7h4v4c0 3-2 5-4 6M15 7h4v4c0 3-2 5-4 6"/>'),
 'menu': ic('<path d="M4 7h16M4 12h16M4 17h16"/>'),
 'apple': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8s2 .8 3.4.8c1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1zM13.9 4.9c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5z"/></svg>',
 'laptop': ic('<rect x="4" y="4" width="16" height="11" rx="2"/><path d="M2 19h20"/>'),
 'phone': ic('<rect x="7" y="2" width="10" height="20" rx="3"/><path d="M11 18h2"/>'),
 'android': ic('<rect x="5" y="9" width="14" height="10" rx="2"/><path d="M8 9a4 4 0 0 1 8 0M8 5l1.5 2M16 5l-1.5 2M3 11v5M21 11v5"/>'),
}

T = {
'en': dict(
  dir='ltr', other='ar', other_label='العربية', prefix='', home='./', img='img/v2/', root='',
  title='Save That Thought: say it messy, find it sorted',
  desc='Voice notes that file themselves. Say what is on your mind and Save That Thought writes it up, puts it in the right folder and sets the reminder. iPhone and Mac.',
  nav=['Features','Pricing','Download','Web app','Support'], web_btn='Open the web app', mac_btn='Download for Mac', cta='Get early access', cta_store='Download on the App Store',
  pill_tag='New', pill='iPhone app now in App Review',
  h1='Say it messy.<br>Find it sorted.',
  lede="Tap once and say what's on your mind. Save That Thought writes it up cleanly, files it in the right folder and sets the reminder you mentioned. No typing, no organizing.",
  see='See how it works', note='Free to start · Mac and web available now · No ads, ever',
  chips=[('mic','Voice or typing'),('folder','Your own folders'),('bell','Reminders'),('widget','Widgets'),('cmd','Siri shortcut'),('globe','English & Arabic')],
  how_eyebrow='How it works', how_h='Three seconds from thought to sorted.', how_sub='Capture is the easy part. Sorting is where ideas usually die, so the app does it for you.',
  steps=[('Tap, or use your shortcut','Open it from the app, a widget, Control Center, the share sheet or a Siri shortcut you set up. On Mac, press your keyboard shortcut from any app.'),
         ('Say it the way you think','Ramble, restart, say “um”. It writes a clean version with the to-dos as a checklist and catches “tomorrow at 9”.'),
         ('Find it where it belongs','It lands in the right folder with a reminder set. Not right? Move it once and it learns how you file.')],
  f=[dict(e='Talk', h='Talk like you think. Read it like you wrote it.', p='Speak naturally, for as long as you need. The app turns a messy ramble into a short, clean note and keeps the meaning.', t=['Works with on-device dictation on iPhone','Lists become checklists automatically','Edit the text any time, nothing is locked'], m='talk'),
     dict(e='Filed', h='It lands in the right folder. On its own.', p='Work › Product launch, Personal › Groceries, wherever it belongs. Filing uses the folders you already made, and learns from every correction.', t=['Uses your own folders and categories','Learns from the notes you move','Everything unsure waits in your Inbox'], m='filed'),
     dict(e='Today & Calendar', h='Say “tomorrow at 9”. Get a reminder at 9.', p='Dates and times you mention become reminders. Today shows what is due and what slipped, and the calendar shows the rest of the month.', t=['Reminders from what you said','Today view with overdue items','Priorities: low, medium, high'], m='today'),
     dict(e='Never lose a word', h='Your original words are always kept.', p='The clean note is what you read. Your exact words stay right underneath it, and you can restore them in one tap.', t=['Original transcript saved with every note','One tap to restore it','Markdown editing on Mac'], m='original'),
     dict(e='Habits', h='Small habits, next to your to-dos.', p='Drink water, read 20 minutes, meditate. Check them off on Today, from a widget or on your Mac, and see your streaks.', t=['Daily and weekly habits','Counts like “5 of 8 glasses”','Streaks and a monthly view'], m='habits'),
     dict(e='Arabic & English', h='Made for Arabic too. Not translated later.', p='The whole app works in Arabic, right to left: the interface, dictation and filing. Or in English. You choose.', t=['Full right-to-left interface','Arabic dictation and filing','Arabic widgets and Mac app'], m='arabic')],
  grid_eyebrow='And the details', grid_h='Everything a thought needs.',
  grid=[('widget','Widgets','Talk or type from your Home Screen and see Today at a glance.'),
        ('cmd','Shortcuts & Control Center','Start a capture from Control Center or a Siri shortcut you set up.'),
        ('share','Share sheet','Send text or a link from any app straight to your Inbox.'),
        ('search','Search','Find any thought by a word you remember.'),
        ('check','Checklists','Lists you say become tick-able checklists.'),
        ('flag','Priorities','Mark what matters. It shows on Today and in folders.'),
        ('import','Import from TickTick','Paste a TickTick CSV, a Markdown checklist or any list.'),
        ('lock','Backup & restore','Save a full copy of everything and bring it back any time.'),
        ('laptop','Mac keyboard shortcut','Capture from any app on your Mac without switching windows.'),
        ('moon','Dark & light','Looks right at midnight and at noon.'),
        ('spark','Learns how you file','Move a note once and it files the next one better.'),
        ('globe','Sync when you sign in','Your notes follow you between iPhone and Mac.')],
  plat_eyebrow='Everywhere you think', plat_h='iPhone first. Then everywhere.', plat_sub='Join the list for the platforms you use and we will tell you the day each one is ready.',
  plats=[('phone','iPhone','In App Review','Voice capture, widgets, Control Center and Siri shortcuts.','soon'),
         ('laptop','Mac','Download now','A native Mac app with a keyboard shortcut, Markdown editor and calendar. macOS 14 or later.','soon'),
         ('globe','Web','Open now','Your notes in any browser. Talk or type, and sign in to sync with your iPhone.','soon'),
         ('android','Android','Tell us','Not started yet. Join the list so we know you want it.','')],
  plat_btn='Join the list',
  priv_eyebrow='Privacy', priv_h='Your thoughts are yours.', priv_sub='A notes app only works if you trust it with everything. So the rules are simple.',
  priv=[('nosell','No ads, no data selling','We do not sell your data, show ads or track you across apps.'),
        ('lock','Notes stay on your phone','They sync to our cloud only when you sign in, and only you can read them.'),
        ('eye','AI only with your permission','Filing runs only after you allow it, through model hosts that do not keep your text to train models.'),
        ('trash','Delete everything, any time','Delete your account in Settings and your cloud data is gone.')],
  price_eyebrow='Pricing', price_h='Free to start. Pro when it becomes a habit.', price_sub='Pro launches soon. Join the list to get the founding price.',
  free_name='Free', free_price='$0', free_per='', free_desc='Everything you need to capture and stay organized.',
  free_ticks=['Unlimited voice and typed notes','On-device dictation','50 auto-filed notes a month','Folders, reminders, habits, widgets'],
  pro_name='Pro', pro_badge='Founding price: $29.99 first year', pro_price='$39.99', pro_per='/ year', pro_desc='or $5.99 a month. For people who capture every day.',
  pro_ticks=['Up to 3,000 auto-filed notes a month','Everything in Free','Support an independent app, no ads, ever','Founding members keep their price for year one'],
  free_btn='Get early access', pro_btn='Reserve the founding price', price_more='Compare plans',
  faq_eyebrow='Questions', faq_h='Good questions.',
  faq=[('Is it free?','Yes. The free plan includes unlimited notes, on-device dictation, folders, reminders and habits, plus 50 notes a month filed automatically. Pro raises that to 3,000 a month.'),
       ('When can I download it?','The Mac app is ready to download now, and the web app is open. The iPhone app is in App Review: join the list and we will email you the day it is live.'),
       ('Which languages does it support?','English and Arabic, including a full right-to-left interface and Arabic dictation.'),
       ('Is there a web version or Android app?','A web version is planned so you can reach your notes from any browser. Android is not started yet. Choose it on the list so we can count you.'),
       ('Can I bring my notes from another app?','Yes. Paste a TickTick CSV export, a Markdown checklist or any plain list, and each item lands in your Inbox.'),
       ('What happens to my voice?','On iPhone, dictation runs through Apple’s speech recognition. The app keeps the text, not a recording.'),
       ('Can I use it without the AI?','Yes. Without AI permission your thoughts simply stay in your Inbox and you file them yourself. Nothing is sent for filing.')],
  final_h='Stop losing the good ones.', final_sub="Join the early-access list. We'll email you when your platform is ready and hold the founding price for you. Nothing else.",
  f_email='Email', f_email_ph='you@example.com', f_on='I want it on', f_who='Which sounds most like you?',
  f_interest=[('iphone','iPhone'),('beta','iPhone beta (TestFlight)'),('mac','Mac'),('web','Web'),('android','Android')],
  f_seg=[('','Choose (optional)'),('adhd','My brain is busy / ADHD'),('founder','Founder or freelancer'),('work','I manage work or a team'),('student','Student'),('creator','Writer or creator'),('arabic','I speak Arabic and English'),('other','Something else')],
  f_note='Anything you want it to do? (optional)', f_btn='Join the list', f_ok="You're on the list. Check your inbox at launch.", f_fine='One email at launch, one when your platform is ready. Unsubscribe any time.',
  foot_blurb='Voice notes that file themselves. Made by an independent developer.',
  foot_cols=[('Product',[('Features','./#features'),('Pricing','pricing.html'),('Download','download.html')]),
             ('Support',[('Help & contact','support.html'),('Privacy','privacy.html'),('Terms','terms.html')]),
             ('Language',[('English','./'),('العربية','ar/')])],
  rights='© 2026 Save That Thought',
  pr_title='Pricing · Save That Thought', pr_h='Simple pricing.', pr_sub='Free for everyday capture. Pro for people who capture all day. Pro launches soon.',
  cmp_h='Compare plans', cmp=[('Voice and typed notes','Unlimited','Unlimited'),('On-device dictation','yes','yes'),('Auto-filed notes per month','50','3,000'),('Folders, reminders, priorities','yes','yes'),('Habits and widgets','yes','yes'),('Original words kept','yes','yes'),('Backup and restore','yes','yes'),('Support an independent app','','yes')],
  pr_faq=[('Is the price final?','These are the planned launch prices. Anyone on the list before launch gets the founding price of $29.99 for the first year.'),
          ('How do I cancel?','Subscriptions are handled by Apple. Cancel any time in Settings → your name → Subscriptions.'),
          ('What counts as an auto-filed note?','Each thought the app writes up and files for you. Notes you file yourself do not count.'),
          ('Is there a student or regional price?','Prices are set per App Store country, and local prices may be lower. Tell us on the list if price is what holds you back.')],
  dl_title='Download · Save That Thought', dl_h='Get Save That Thought.', dl_sub='The Mac and web apps are ready now. The iPhone app is in App Review: join the list and you will hear from us the day it is ready.',
),
'ar': dict(
  dir='rtl', other='en', other_label='English', prefix='ar/', home='./', img='../img/v2/', root='../',
  title='احفظ الفكرة: قلها كما تأتي، وتجدها مرتّبة',
  desc='ملاحظات صوتية ترتّب نفسها. قل ما في بالك، فيكتبه التطبيق بوضوح ويضعه في المجلد الصحيح ويضبط التذكير. للآيفون والماك.',
  nav=['المزايا','الأسعار','التحميل','تطبيق الويب','الدعم'], web_btn='افتح تطبيق الويب', mac_btn='حمّله للماك', cta='احصل على وصول مبكر', cta_store='حمّله من App Store',
  pill_tag='جديد', pill='تطبيق الآيفون قيد مراجعة Apple الآن',
  h1='قلها كما تأتي.<br>تجدها مرتّبة.',
  lede='اضغط مرة وقل ما في بالك. يكتبها التطبيق بشكل نظيف، ويضعها في المجلد الصحيح، ويضبط التذكير الذي ذكرته. بلا كتابة ولا ترتيب.',
  see='شاهد كيف يعمل', note='ابدأ مجانًا · الماك والويب متاحان الآن · بلا إعلانات أبدًا',
  chips=[('mic','بالصوت أو الكتابة'),('folder','مجلداتك أنت'),('bell','تذكيرات'),('widget','ودجت'),('cmd','اختصار Siri'),('globe','عربي وإنجليزي')],
  how_eyebrow='كيف يعمل', how_h='ثلاث ثوانٍ من الفكرة إلى الترتيب.', how_sub='التسجيل هو الجزء السهل. الترتيب هو ما تضيع عنده الأفكار عادةً، لذلك يتولاه التطبيق عنك.',
  steps=[('اضغط، أو استخدم اختصارك','افتحه من التطبيق أو الودجت أو مركز التحكم أو قائمة المشاركة أو اختصار Siri تضبطه. وعلى الماك اضغط اختصار لوحة المفاتيح من أي تطبيق.'),
         ('قلها كما تفكر','تكلم براحتك، وأعد الجملة، وتردد. يكتب نسخة نظيفة ويحوّل المهام إلى قائمة ويلتقط «بكرة الساعة ٩».'),
         ('تجدها في مكانها','تصل إلى المجلد الصحيح مع التذكير. لم تعجبك؟ انقلها مرة ويتعلم طريقتك.')],
  f=[dict(e='تحدّث', h='تكلم كما تفكر. واقرأها كأنك كتبتها.', p='تحدث بطبيعتك ولأي مدة تحتاجها. يحوّل التطبيق الكلام المبعثر إلى ملاحظة قصيرة واضحة ويحافظ على المعنى.', t=['يعمل مع الإملاء على الجهاز في الآيفون','القوائم تصبح قوائم مهام تلقائيًا','عدّل النص في أي وقت'], m='talk'),
     dict(e='مُرتّبة', h='تصل إلى المجلد الصحيح. وحدها.', p='الشغل › إطلاق المنتج، شخصي › البقالة، أينما كان مكانها. يرتّب في المجلدات التي أنشأتها أنت، ويتعلم من كل تصحيح.', t=['يستخدم مجلداتك وتصنيفاتك','يتعلم من الملاحظات التي تنقلها','ما لم يتأكد منه ينتظرك في الوارد'], m='filed'),
     dict(e='اليوم والتقويم', h='قل «بكرة الساعة ٩». يذكّرك الساعة ٩.', p='المواعيد التي تذكرها تصبح تذكيرات. صفحة اليوم تعرض المستحق والمتأخر، والتقويم يعرض بقية الشهر.', t=['تذكيرات مما قلته','صفحة اليوم مع المتأخر','أولويات: منخفضة، متوسطة، عالية'], m='today'),
     dict(e='لا تضيع كلمة', h='كلماتك الأصلية محفوظة دائمًا.', p='تقرأ النسخة النظيفة، وكلماتك كما قلتها محفوظة تحتها، ويمكنك استعادتها بضغطة.', t=['النص الأصلي محفوظ مع كل ملاحظة','استعادة بضغطة واحدة','تحرير Markdown على الماك'], m='original'),
     dict(e='العادات', h='عادات صغيرة بجانب مهامك.', p='اشرب الماء، اقرأ ٢٠ دقيقة، تأمّل. سجّلها من صفحة اليوم أو الودجت أو الماك، وتابع استمرارك.', t=['عادات يومية وأسبوعية','عدّادات مثل «٥ من ٨ أكواب»','سلاسل استمرار وعرض شهري'], m='habits'),
     dict(e='عربي وإنجليزي', h='مصنوع للعربية من البداية. لا ترجمة لاحقة.', p='التطبيق كله يعمل بالعربية من اليمين لليسار: الواجهة والإملاء والترتيب. أو بالإنجليزية. أنت تختار.', t=['واجهة كاملة من اليمين لليسار','إملاء وترتيب بالعربية','ودجت وتطبيق ماك بالعربية'], m='arabic')],
  grid_eyebrow='والتفاصيل', grid_h='كل ما تحتاجه الفكرة.',
  grid=[('widget','الودجت','تحدّث أو اكتب من الشاشة الرئيسية وشاهد مهام اليوم بنظرة.'),
        ('cmd','الاختصارات ومركز التحكم','ابدأ التسجيل من مركز التحكم أو اختصار Siri تضبطه.'),
        ('share','قائمة المشاركة','أرسل نصًا أو رابطًا من أي تطبيق إلى الوارد مباشرة.'),
        ('search','البحث','اعثر على أي فكرة بكلمة تتذكرها.'),
        ('check','قوائم المهام','القوائم التي تقولها تصبح قوائم قابلة للتأشير.'),
        ('flag','الأولويات','علّم المهم ليظهر في اليوم والمجلدات.'),
        ('import','الاستيراد من TickTick','الصق ملف CSV من TickTick أو قائمة Markdown أو أي قائمة.'),
        ('lock','نسخ احتياطي واستعادة','احفظ نسخة كاملة من كل شيء واستعدها متى شئت.'),
        ('laptop','اختصار لوحة المفاتيح على الماك','سجّل من أي تطبيق على الماك دون تبديل النوافذ.'),
        ('moon','داكن وفاتح','مريح للعين ليلًا ونهارًا.'),
        ('spark','يتعلم طريقتك','انقل ملاحظة مرة، ويرتّب التالية أفضل.'),
        ('globe','مزامنة عند تسجيل الدخول','ملاحظاتك معك بين الآيفون والماك.')],
  plat_eyebrow='أينما تفكر', plat_h='الآيفون أولًا. ثم كل مكان.', plat_sub='انضم للقائمة واختر أجهزتك، وسنخبرك يوم يجهز كل منها.',
  plats=[('phone','آيفون','قيد المراجعة','تسجيل بالصوت، ودجت، مركز التحكم واختصارات Siri.','soon'),
         ('laptop','ماك','متاح الآن','تطبيق ماك أصلي باختصار لوحة مفاتيح ومحرر Markdown وتقويم. macOS 14 أو أحدث.','soon'),
         ('globe','الويب','متاح الآن','ملاحظاتك في أي متصفح. تحدّث أو اكتب، وسجّل الدخول لتتزامن مع الآيفون.','soon'),
         ('android','أندرويد','أخبرنا','لم نبدأ بعد. انضم للقائمة لنعرف أنك تريده.','')],
  plat_btn='انضم للقائمة',
  priv_eyebrow='الخصوصية', priv_h='أفكارك ملكك.', priv_sub='تطبيق الملاحظات لا ينجح إلا إذا وثقت به في كل شيء. لذلك القواعد بسيطة.',
  priv=[('nosell','بلا إعلانات ولا بيع بيانات','لا نبيع بياناتك ولا نعرض إعلانات ولا نتتبعك عبر التطبيقات.'),
        ('lock','ملاحظاتك على هاتفك','تُزامن مع سحابتنا فقط عند تسجيل الدخول، ولا يقرأها غيرك.'),
        ('eye','الذكاء الاصطناعي بإذنك فقط','الترتيب يعمل فقط بعد موافقتك، عبر مزودين لا يحتفظون بنصك لتدريب النماذج.'),
        ('trash','احذف كل شيء متى شئت','احذف حسابك من الإعدادات فتُحذف بياناتك السحابية.')],
  price_eyebrow='الأسعار', price_h='ابدأ مجانًا. وPro عندما تصبح عادة.', price_sub='Pro قريبًا. انضم للقائمة لتحصل على سعر المؤسسين.',
  free_name='مجاني', free_price='$0', free_per='', free_desc='كل ما تحتاجه لتسجّل وتبقى مرتّبًا.',
  free_ticks=['ملاحظات صوتية ومكتوبة بلا حد','إملاء على الجهاز','٥٠ ملاحظة مرتّبة تلقائيًا في الشهر','مجلدات، تذكيرات، عادات، ودجت'],
  pro_name='Pro', pro_badge='سعر المؤسسين: $29.99 للسنة الأولى', pro_price='$39.99', pro_per='/ سنة', pro_desc='أو $5.99 شهريًا. لمن يسجّل كل يوم.',
  pro_ticks=['حتى ٣٬٠٠٠ ملاحظة مرتّبة تلقائيًا في الشهر','كل ما في المجاني','ادعم تطبيقًا مستقلًا بلا إعلانات','المؤسسون يحتفظون بسعرهم للسنة الأولى'],
  free_btn='احصل على وصول مبكر', pro_btn='احجز سعر المؤسسين', price_more='قارن الباقات',
  faq_eyebrow='أسئلة', faq_h='أسئلة مهمة.',
  faq=[('هل هو مجاني؟','نعم. الباقة المجانية فيها ملاحظات بلا حد وإملاء على الجهاز ومجلدات وتذكيرات وعادات، و٥٠ ملاحظة شهريًا تُرتّب تلقائيًا. Pro يرفعها إلى ٣٬٠٠٠ شهريًا.'),
       ('متى أستطيع تحميله؟','تطبيق الماك جاهز للتحميل الآن، وتطبيق الويب متاح. تطبيق الآيفون قيد مراجعة Apple: انضم للقائمة وسنراسلك يوم إطلاقه.'),
       ('ما اللغات المدعومة؟','العربية والإنجليزية، مع واجهة كاملة من اليمين لليسار وإملاء بالعربية.'),
       ('هل توجد نسخة ويب أو أندرويد؟','نخطط لنسخة ويب لتصل لملاحظاتك من أي متصفح. أندرويد لم يبدأ بعد، اختره في القائمة لنحسبك.'),
       ('هل أستطيع نقل ملاحظاتي من تطبيق آخر؟','نعم. الصق ملف CSV من TickTick أو قائمة Markdown أو أي قائمة عادية، وكل عنصر يصل إلى الوارد.'),
       ('ماذا يحدث لصوتي؟','على الآيفون يعمل الإملاء عبر التعرّف على الكلام من Apple. يحتفظ التطبيق بالنص وليس بتسجيل صوتي.'),
       ('هل أستطيع استخدامه بدون الذكاء الاصطناعي؟','نعم. بدون إذن الذكاء الاصطناعي تبقى أفكارك في الوارد وترتّبها بنفسك، ولا يُرسل شيء للترتيب.')],
  final_h='توقّف عن خسارة أفضل أفكارك.', final_sub='انضم لقائمة الوصول المبكر. سنراسلك عندما يجهز جهازك ونحجز لك سعر المؤسسين. لا شيء غير ذلك.',
  f_email='البريد الإلكتروني', f_email_ph='you@example.com', f_on='أريده على', f_who='أيّها يشبهك أكثر؟',
  f_interest=[('iphone','آيفون'),('beta','نسخة تجريبية للآيفون (TestFlight)'),('mac','ماك'),('web','الويب'),('android','أندرويد')],
  f_seg=[('','اختر (اختياري)'),('adhd','دماغي مزدحم / تشتت انتباه'),('founder','رائد أعمال أو مستقل'),('work','أدير عملًا أو فريقًا'),('student','طالب'),('creator','كاتب أو صانع محتوى'),('arabic','أتحدث العربية والإنجليزية'),('other','شيء آخر')],
  f_note='ماذا تريده أن يفعل؟ (اختياري)', f_btn='انضم للقائمة', f_ok='أنت في القائمة. انتظر رسالتنا يوم الإطلاق.', f_fine='رسالة عند الإطلاق، وأخرى عندما يجهز جهازك. يمكنك إلغاء الاشتراك في أي وقت.',
  foot_blurb='ملاحظات صوتية ترتّب نفسها. من مطوّر مستقل.',
  foot_cols=[('المنتج',[('المزايا','./#features'),('الأسعار','pricing.html'),('التحميل','download.html')]),
             ('الدعم',[('المساعدة والتواصل','../support.html'),('الخصوصية','../privacy.html'),('الشروط','../terms.html')]),
             ('اللغة',[('English','../'),('العربية','./')])],
  rights='© 2026 احفظ الفكرة',
  pr_title='الأسعار · احفظ الفكرة', pr_h='أسعار بسيطة.', pr_sub='مجاني للتسجيل اليومي. وPro لمن يسجّل طوال اليوم. Pro قريبًا.',
  cmp_h='قارن الباقات', cmp=[('ملاحظات صوتية ومكتوبة','بلا حد','بلا حد'),('إملاء على الجهاز','yes','yes'),('ملاحظات مرتّبة تلقائيًا شهريًا','٥٠','٣٬٠٠٠'),('مجلدات وتذكيرات وأولويات','yes','yes'),('عادات وودجت','yes','yes'),('الكلمات الأصلية محفوظة','yes','yes'),('نسخ احتياطي واستعادة','yes','yes'),('دعم تطبيق مستقل','','yes')],
  pr_faq=[('هل السعر نهائي؟','هذه أسعار الإطلاق المخطط لها. كل من ينضم للقائمة قبل الإطلاق يحصل على سعر المؤسسين $29.99 للسنة الأولى.'),
          ('كيف ألغي الاشتراك؟','الاشتراكات تديرها Apple. ألغِ في أي وقت من الإعدادات ← اسمك ← الاشتراكات.'),
          ('ما المقصود بالملاحظة المرتّبة تلقائيًا؟','كل فكرة يكتبها التطبيق ويرتّبها لك. الملاحظات التي ترتّبها بنفسك لا تُحسب.'),
          ('هل يوجد سعر محلي؟','الأسعار تُحدد لكل دولة في App Store وقد تكون أقل محليًا. أخبرنا في القائمة إن كان السعر ما يمنعك.')],
  dl_title='التحميل · احفظ الفكرة', dl_h='احصل على احفظ الفكرة.', dl_sub='تطبيقا الماك والويب جاهزان الآن. تطبيق الآيفون قيد مراجعة Apple: انضم للقائمة وسنراسلك يوم يجهز.',
)}

# Which screenshot goes in each feature panel, per language.
def media(m, L):
    i = L['img']; ar = L['dir'] == 'rtl'
    ph = lambda f, alt: f'<div class="phone"><img src="{i}{f}.webp" alt="{html.escape(alt)}" loading="lazy" width="600" height="1304"></div>'
    mac = lambda f, alt, cls='': f'<div class="mac {cls}"><img src="{i}{f}.webp" alt="{html.escape(alt)}" loading="lazy"></div>'
    if m == 'talk': return '<div class="media g1">' + ph('ar_talk_listen' if ar else 'talk_listen', 'Listening screen with a live transcript') + '</div>'
    if m == 'filed': return '<div class="media g3">' + (ph('ar_talk_filed', 'Filed note') if ar else mac('mac_filed', 'Mac capture overlay showing a note filed to Work, Product launch', 'solo')) + '</div>'
    if m == 'today': return '<div class="media g2"><div class="two">' + ph('ar_thought' if ar else 'today', 'Today list with overdue reminders') + ph('ar_calendar' if ar else 'calendar', 'Month calendar with due items') + '</div></div>'
    if m == 'original': return ('<div class="media g4">' + ph('ar_thought', 'A note with its original words') + '</div>') if ar else ('<div class="media g4">' + mac('crop_original', 'A note on Mac with its original words kept underneath', 'solo') + '</div>')
    if m == 'habits': return '<div class="media g2">' + mac('crop_habits_ar' if ar else 'crop_habits', 'Habits on Mac with streaks and a monthly view', 'solo') + '</div>'
    if m == 'arabic': return '<div class="media g1"><div class="two">' + ph('ar_home', 'The app in Arabic') + ph('ar_folder', 'An Arabic folder') + '</div></div>'

def plat_btn(L, k, join='download.html#join'):
    if k == 'globe':
        return f'<a class="btn btn-primary btn-sm" href="{WEB_APP_URL}" data-cta="cta_webapp">{L["web_btn"]}</a>'
    if MAC_DMG_URL and k == 'laptop':
        return f'<a class="btn btn-primary btn-sm" href="{MAC_DMG_URL}" data-cta="cta_mac_dmg">{L["mac_btn"]}</a>'
    if APP_STORE_URL and k == 'phone':
        return f'<a class="btn btn-primary btn-sm" href="{APP_STORE_URL}" data-cta="cta_store">{L["cta_store"]}</a>'
    return f'<a class="btn btn-ghost btn-sm" href="{join}" data-cta="cta_waitlist">{L["plat_btn"]}</a>'

def nav(L, page):
    pre = L['root']; links = ['./#features', 'pricing.html', 'download.html', WEB_APP_URL, pre + 'support.html']
    cur = {'pricing': 1, 'download': 2}.get(page, -1)
    other_href = ('ar/' if L['dir'] == 'ltr' else '../') + ({'pricing': 'pricing.html', 'download': 'download.html'}.get(page, ''))
    a = ''.join(f'<a href="{h}"{" aria-current=page" if k == cur else ""}>{t}</a>' for k, (t, h) in enumerate(zip(L['nav'], links)))
    btn = f'<a class="btn btn-primary btn-sm" href="{APP_STORE_URL}" data-cta="cta_store">{L["cta_store"]}</a>' if APP_STORE_URL else f'<a class="btn btn-primary btn-sm" href="download.html#join" data-cta="cta_waitlist">{L["cta"]}</a>'
    return f'''<header class="nav" id="nav"><div class="wrap">
<a class="logo" href="./"><img src="{L['img']}icon.png" alt="" width="32" height="32"><span>{'Save That Thought' if L['dir']=='ltr' else 'احفظ الفكرة'}</span></a>
<nav class="nav-links" id="links" aria-label="Main">{a}</nav>
<div class="nav-end"><a class="lang" href="{other_href}" hreflang="{L['other']}" lang="{L['other']}">{L['other_label']}</a>{btn}
<button class="menu-btn" id="menu" aria-label="Menu" aria-expanded="false" aria-controls="links">{I['menu']}</button></div></div></header>'''

def footer(L):
    cols = ''.join(f'<div><h4>{h}</h4>' + ''.join(f'<a href="{u}">{t}</a>' for t, u in items) + '</div>' for h, items in L['foot_cols'])
    return f'''<footer class="site"><div class="wrap"><div class="foot">
<div><a class="logo" href="./"><img src="{L['img']}icon.png" alt="" width="32" height="32"><span>{'Save That Thought' if L['dir']=='ltr' else 'احفظ الفكرة'}</span></a><p class="blurb">{L['foot_blurb']}</p></div>{cols}</div>
<div class="legal"><span>{L['rights']}</span><a href="{L['root']}support.html">{L['foot_cols'][1][1][0][0]}</a></div></div></footer>'''

def form(L, light=False):
    opts = ''.join(f'<option value="{v}">{t}</option>' for v, t in L['f_interest'])
    segs = ''.join(f'<option value="{v}">{t}</option>' for v, t in L['f_seg'])
    return f'''<form class="wl" id="form" novalidate>
<label>{L['f_email']}<input type="email" name="email" autocomplete="email" required placeholder="{L['f_email_ph']}" dir="ltr"></label>
<div class="row"><label>{L['f_on']}<select name="interest">{opts}</select></label><label>{L['f_who']}<select name="segment">{segs}</select></label></div>
<label>{L['f_note']}<textarea name="note" rows="2" maxlength="500"></textarea></label>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn btn-brand" type="submit">{L['f_btn']}</button>
<p class="msg ok" id="ok" role="status">{L['f_ok']}</p><p class="msg err" id="err" role="alert"></p>
<p class="formnote">{L['f_fine']}</p></form>'''

def plans(L, more=True):
    t = lambda xs: '<ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    return f'''<div class="plans">
<div class="plan"><h3>{L['free_name']}</h3><div class="price">{L['free_price']}</div><p class="muted">{L['free_desc']}</p>{t(L['free_ticks'])}<a class="btn btn-ghost" href="download.html#join" data-cta="cta_waitlist">{L['free_btn']}</a></div>
<div class="plan pro"><span class="badge">{L['pro_badge']}</span><h3>{L['pro_name']}</h3><div class="price">{L['pro_price']} <small>{L['pro_per']}</small></div><p class="muted">{L['pro_desc']}</p>{t(L['pro_ticks'])}<a class="btn btn-brand" href="download.html#join" data-cta="cta_waitlist">{L['pro_btn']}</a></div></div>
''' + (f'<p class="fine"><a href="pricing.html">{L["price_more"]} →</a></p>' if more else '')

def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def head(L, title, desc, path):
    base = 'https://abdulrahmanmousa.github.io/save-that-thought-site/'
    en_path = path.replace('ar/', '', 1); ar_path = 'ar/' + en_path if not path.startswith('ar/') else path
    return f'''<!doctype html><html lang="{'en' if L['dir']=='ltr' else 'ar'}" dir="{L['dir']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title}</title>
<meta name="description" content="{html.escape(desc)}"><meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{base}{path}"><link rel="alternate" hreflang="en" href="{base}{en_path}"><link rel="alternate" hreflang="ar" href="{base}{ar_path}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{base}img/og.jpg"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{L['root']}favicon.png"><link rel="apple-touch-icon" href="{L['img']}icon.png"><link rel="stylesheet" href="{L['root']}style.css"></head><body>'''

def tail(L):
    return f'<script src="{L["root"]}site.js"></script></body></html>'

def home(L):
    hero_cta = f'<a class="btn btn-primary" href="{APP_STORE_URL}" data-cta="cta_store">{I["apple"]}{L["cta_store"]}</a>' if APP_STORE_URL else f'<a class="btn btn-primary" href="download.html#join" data-cta="cta_waitlist">{L["cta"]}</a>'
    ar = L['dir'] == 'rtl'; i = L['img']
    chips = ''.join(f'<span class="chip">{I[k]}{t}</span>' for k, t in L['chips'])
    steps = ''.join(f'<div class="step reveal"><div class="n">{n+1}</div><h3>{h}</h3><p>{p}</p></div>' for n, (h, p) in enumerate(L['steps']))
    feats = ''
    for n, f in enumerate(L['f']):
        feats += f'''<div class="feature{' flip' if n % 2 else ''} reveal"><div><span class="eyebrow">{f['e']}</span><h2>{f['h']}</h2><p class="sub">{f['p']}</p><ul class="ticks">{''.join(f'<li>{x}</li>' for x in f['t'])}</ul></div>{media(f['m'], L)}</div>'''
    grid = ''.join(f'<div class="card reveal"><div class="ic">{I[k]}</div><h3>{h}</h3><p>{p}</p></div>' for k, h, p in L['grid'])
    plats = ''.join(f'<div class="plat reveal">{I[k]}<h3>{h}</h3><span class="status {c}">{s}</span><p>{p}</p>' + plat_btn(L, k) + '</div>' for k, h, s, p, c in L['plats'])
    priv = ''.join(f'<div class="card reveal"><div class="ic">{I[k]}</div><h3>{h}</h3><p>{p}</p></div>' for k, h, p in L['priv'])
    return head(L, L['title'], L['desc'], L['prefix']) + nav(L, 'home') + f'''
<main>
<div class="hero"><div class="wrap">
<span class="pill"><b>{L['pill_tag']}</b>{L['pill']}</span>
<h1 id="headline">{L['h1']}</h1>
<p class="sub" id="lede">{L['lede']}</p>
<div class="hero-ctas">{hero_cta}<a class="btn btn-ghost" href="#how">{L['see']}</a></div>
<p class="hero-note">{L['note']}</p></div>
<div class="stage"><div class="mac"><img src="{i}{'mac_arabic' if ar else 'mac_editor'}.webp" alt="Save That Thought on Mac" fetchpriority="high"></div>
<div class="phone"><img src="{i}{'ar_talk_filed' if ar else 'talk_filed'}.webp" alt="A spoken thought filed on iPhone" width="600" height="1304" fetchpriority="high"></div></div>
<div class="stage-floor"></div>
<div class="wrap"><div class="chips">{chips}</div></div>
</div>

<section id="how"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['how_eyebrow']}</span><h2>{L['how_h']}</h2><p class="sub">{L['how_sub']}</p></div><div class="steps">{steps}</div></div></section>

<section id="features" style="padding-top:40px"><div class="wrap">{feats}</div></section>

<section class="tint"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['grid_eyebrow']}</span><h2>{L['grid_h']}</h2></div><div class="grid">{grid}</div></div></section>

<section id="platforms"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['plat_eyebrow']}</span><h2>{L['plat_h']}</h2><p class="sub">{L['plat_sub']}</p></div><div class="platforms">{plats}</div></div></section>

<section class="band"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['priv_eyebrow']}</span><h2>{L['priv_h']}</h2><p class="sub">{L['priv_sub']}</p></div><div class="privacy-grid">{priv}</div></div></section>

<section id="pricing"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['price_eyebrow']}</span><h2>{L['price_h']}</h2><p class="sub">{L['price_sub']}</p></div>{plans(L)}</div></section>

<section class="tint"><div class="wrap"><div class="sec-head"><span class="eyebrow">{L['faq_eyebrow']}</span><h2>{L['faq_h']}</h2></div>{faq(L['faq'])}</div></section>

<section id="join"><div class="wrap"><div class="cta reveal"><div><h2>{L['final_h']}</h2><p class="sub">{L['final_sub']}</p></div>{form(L)}</div></div></section>
</main>''' + footer(L) + tail(L)

def pricing(L):
    cell = lambda v: f'<span class="yes">✓</span>' if v == 'yes' else (f'<span class="no">—</span>' if v == '' else v)
    rows = ''.join(f'<tr><td>{a}</td><td>{cell(b)}</td><td>{cell(c)}</td></tr>' for a, b, c in L['cmp'])
    return head(L, L['pr_title'], L['desc'], L['prefix'] + 'pricing.html') + nav(L, 'pricing') + f'''
<main><div class="phero"><div class="wrap"><span class="eyebrow">{L['price_eyebrow']}</span><h1>{L['pr_h']}</h1><p class="sub">{L['pr_sub']}</p></div></div>
<section id="pricing" style="padding-top:40px"><div class="wrap">{plans(L, more=False)}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head" style="margin-bottom:30px"><h2>{L['cmp_h']}</h2></div>
<table class="compare"><thead><tr><th></th><th>{L['free_name']}</th><th>{L['pro_name']}</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section class="tint"><div class="wrap"><div class="sec-head"><h2>{L['faq_h']}</h2></div>{faq(L['pr_faq'])}</div></section>
<section id="join"><div class="wrap"><div class="cta"><div><h2>{L['final_h']}</h2><p class="sub">{L['final_sub']}</p></div>{form(L)}</div></div></section>
</main>''' + footer(L) + tail(L)

def download(L):
    plats = ''.join(f'<div class="plat">{I[k]}<h3>{h}</h3><span class="status {c}">{s}</span><p>{p}</p>' + plat_btn(L, k, '#join') + '</div>' for k, h, s, p, c in L['plats'])
    return head(L, L['dl_title'], L['desc'], L['prefix'] + 'download.html') + nav(L, 'download') + f'''
<main><div class="phero"><div class="wrap"><h1>{L['dl_h']}</h1><p class="sub">{L['dl_sub']}</p></div></div>
<section style="padding-top:40px"><div class="wrap"><div class="platforms">{plats}</div></div></section>
<section id="join" style="padding-top:0"><div class="wrap"><div class="cta"><div><h2>{L['final_h']}</h2><p class="sub">{L['final_sub']}</p></div>{form(L)}</div></div></section>
</main>''' + footer(L) + tail(L)

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
    os.makedirs('ar', exist_ok=True)
    for code, L in T.items():
        d = 'ar/' if code == 'ar' else ''
        open(d + 'index.html', 'w').write(home(L))
        open(d + 'pricing.html', 'w').write(pricing(L))
        open(d + 'download.html', 'w').write(download(L))
    # Old Arabic URL keeps working.
    open('ar.html', 'w').write('<!doctype html><meta charset="utf-8"><title>احفظ الفكرة</title><meta http-equiv="refresh" content="0; url=ar/"><link rel="canonical" href="ar/"><a href="ar/">ar/</a>')
    print('built')
