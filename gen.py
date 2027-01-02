"""Baut die vier Seiten der Website."""
import html, json, os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
NAME = os.environ.get("NAME", "Jan van Berlekom")
MAIL = os.environ.get("MAIL", "Winterherz@gmx.at")
STAND = {"de": "2. Januar 2027", "en": "2 January 2027"}

# updates.json kommt mit jedem Release von selbst, die Programme hängen dann an einem Release dieses Repositorys.
# Solange es sie noch nicht gibt, liegen sie wie früher in download/.
NEU = os.path.exists(os.path.join(HIER, "updates.json"))
VERSION = json.load(open(os.path.join(HIER, "updates.json" if NEU else "version.json"), encoding="utf-8"))["version"]
LADEN = f"https://github.com/janbvb-byte/shredit-website/releases/download/v{VERSION}/" if NEU else "download/"

NAMEN = {"de": ("index.html", "datenschutz.html"), "en": ("en.html", "privacy.html")}

CSS = """
@font-face{font-family:Geist;font-weight:400;font-display:swap;src:url(f/geist-regular.woff2) format("woff2")}
@font-face{font-family:Geist;font-weight:500;font-display:swap;src:url(f/geist-medium.woff2) format("woff2")}
@font-face{font-family:Geist;font-weight:600;font-display:swap;src:url(f/geist-semibold.woff2) format("woff2")}
:root{color-scheme:dark;--back:#0b0f12;--panel:#111418;--line:#242b32;--ink:#eef2f5;--soft:#a5b0ba;--cyan:#2cc3f5}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--back);color:var(--ink);font:400 17px/1.6 Geist,system-ui,sans-serif}
a{color:var(--cyan);text-underline-offset:3px}
a:focus-visible{outline:2px solid var(--cyan);outline-offset:4px;border-radius:6px}
img{display:block;max-width:100%;height:auto}
h1,h2,h3{font-weight:600;line-height:1.15;letter-spacing:-.02em;margin:0;text-wrap:balance}
p{margin:0}
.w{max-width:1120px;margin:0 auto;padding:0 24px}
header .w{display:flex;align-items:center;justify-content:space-between;gap:16px;height:76px}
.logo{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:600;font-size:22px;letter-spacing:-.02em}
.logo img{width:38px;height:38px}.logo b{font-weight:600;color:var(--cyan)}
nav{display:flex;align-items:center;gap:22px}
nav a{color:var(--soft);text-decoration:none;font-size:16px;padding:10px 0}nav a:hover{color:var(--ink)}
.hero{padding-top:64px;text-align:center}
.hero h1{font-size:clamp(40px,6.4vw,72px)}
.hero p{max-width:620px;margin:22px auto 0;color:var(--soft);font-size:clamp(18px,2vw,20px);text-wrap:pretty}
.go{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:32px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:12px;background:var(--cyan);color:#06202b;font-weight:600;text-decoration:none}
.btn:hover{background:#5bd2f8}.btn.q{background:none;color:var(--ink);box-shadow:inset 0 0 0 1px #3a444d}.btn.q:hover{background:var(--panel)}
.show{display:flex;gap:20px;margin-top:64px;align-items:flex-start}
.show img{min-width:0;border:1px solid var(--line);border-radius:14px}
.show .pc{flex:1.581 1 0}.show .ph{flex:.4618 1 0}
section{padding-top:112px}
section h2{font-size:clamp(28px,3.6vw,40px)}
.lead{color:var(--soft);max-width:640px;margin-top:14px;text-wrap:pretty}
.mods{display:grid;grid-template-columns:repeat(6,1fr);gap:0 40px;margin:36px 0 0;padding:0;list-style:none}
.mods li{grid-column:span 2;border-top:1px solid var(--line);padding:26px 0 30px}
.mods li:nth-child(n+4){grid-column:span 3}
.mods img{width:44px;height:44px;margin-bottom:16px}
.mods h3{font-size:20px;margin-bottom:8px}.mods p{color:var(--soft)}
.duo{display:grid;grid-template-columns:5fr 7fr;gap:56px;align-items:center}
.duo img{border:1px solid var(--line);border-radius:14px}
.duo p+p{margin-top:16px}.duo p{color:var(--soft)}.duo h2{margin-bottom:18px}
.get{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:36px}
.get>div{display:flex;flex-direction:column;border-top:1px solid var(--line);padding-top:26px}
.get h3{font-size:22px}.get ol{margin:16px 0 26px;padding-left:22px;color:var(--soft)}.get li{margin:6px 0;padding-left:4px}
.get .to{margin-top:auto;display:grid;gap:12px}.get .btn{padding:0 16px;text-align:center}
footer{margin-top:120px;border-top:1px solid var(--line)}
footer .w{align-items:center;display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 28px;padding-top:28px;padding-bottom:40px;color:var(--soft);font-size:16px}
footer nav{flex-wrap:wrap;gap:4px 22px}
.text{max-width:720px;padding-top:56px}
.text h1{font-size:clamp(34px,5vw,48px)}.text h2{font-size:24px;margin:52px 0 12px}
.text p,.text ul{color:#c9d1d8;margin:0 0 14px}.text ul{padding-left:22px}.text li{margin:6px 0}
.text .kurz{color:var(--ink);font-size:20px;margin-top:20px}
.text strong{color:var(--ink);font-weight:600}
@media(max-width:820px){
 .mods{grid-template-columns:1fr}.mods li,.mods li:nth-child(n+4){grid-column:auto;display:grid;grid-template-columns:44px 1fr;gap:0 18px}
 .mods img{grid-row:span 2;margin:0}.duo,.get{grid-template-columns:1fr;gap:36px}
 section{padding-top:84px}.hero{padding-top:36px}
 .show{margin-top:48px;flex-direction:column;align-items:center}.show .pc{flex:none;width:100%}.show .ph{flex:none;width:min(300px,78%)}
 nav{gap:18px}header .hide{display:none}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

T = {
"de": dict(
  titel="ShredIt: Aufgaben, Übungsplan und Songtexte für Musiker", besch="ShredIt ist ein Aufgabenplaner für Musiker und Bands, für Windows, Mac und Android. Der Abgleich läuft über dein eigenes Google Drive.",
  mod="Module", hol="Download", ds="Datenschutz", andere="English", dach="Was ShredIt kann",
  h1="Organisier deine Musik.", p="ShredIt hält Aufgaben, Übungsplan, Bandaufgaben und Songtexte zusammen. Auf Windows-PC, Mac und Android-Handy, auch ohne Internet.",
  b1="ShredIt herunterladen", b2="Module ansehen",
  mh="Fünf Module", ml="Jedes hat seine Aufgabe, und alle sehen sich ähnlich genug, dass du dich sofort zurechtfindest.",
  mods=[("riffs","Riffs to Rock","Deine Aufgaben mit Priorität, Fälligkeit, Erinnerung und Wiederholung. Aus einer E-Mail wird ein Task, indem du sie hineinziehst."),
        ("shreds","Shreds","Was du heute und diese Woche üben willst. Dazu Listen, etwa zum Packen vor dem Auftritt."),
        ("tabs","Tabs","Themen wie Studio oder Konzerte. Du siehst auf einen Blick, was zu jedem noch offen ist."),
        ("band","Band Rehearsal","Die gemeinsame Tabelle der Band: Wer kümmert sich worum, bis wann, und wie ist der Stand?"),
        ("lyrics","Lyrics Sheet","Songtexte und Ideen als Liste oder Kacheln, in Bereichen sortiert und mit Farben.")],
  bh="Für dich und die Band", bp=["Was in Band Rehearsal steht, sieht die ganze Band. Du lädst Mitglieder per E-Mail ein, und jeder arbeitet auf seinem eigenen Gerät mit.","Alle anderen Module bleiben privat."],
  dh="Deine Daten bleiben bei dir", dp=["Meldest du dich mit Google an, legt ShredIt einen eigenen Ordner in deinem Google Drive an und gleicht darüber PC und Handy ab.","ShredIt sieht nur die Dateien, die es selbst angelegt hat. Deine übrigen Dateien, E-Mails und Kontakte kann es nicht lesen. Werbung und Tracking gibt es nicht. Nur wer jemanden zum Merch-Stand einlädt, nutzt dafür einen Webspace, auf dem alles verschlüsselt liegt."],
  dl="Zur Datenschutzerklärung", gh="ShredIt herunterladen", gl=f"Version {VERSION}, kostenlos. Ohne Google-Anmeldung funktioniert alles bis auf den Abgleich.",
  win=["Datei laden und öffnen.","Warnt Windows vor einem unbekannten Herausgeber, wähle „Weitere Informationen“ und dann „Trotzdem ausführen“. ShredIt ist noch nicht signiert.","Ist Smart App Control eingeschaltet, blockiert Windows die Installation ganz."],
  mac=["Passende Datei laden. Welchen Chip dein Mac hat, steht im Apfel-Menü unter „Über diesen Mac“.","Datei öffnen und ShredIt in den Ordner „Programme“ ziehen.","Beim ersten Start blockiert macOS das Programm, weil es nicht von Apple beglaubigt ist. Öffne die Systemeinstellungen, dann „Datenschutz & Sicherheit“, und klick unten auf „Dennoch öffnen“."],
  andr=["Datei auf dem Handy laden und öffnen.","Beim ersten Mal erlaubst du deinem Browser, Apps zu installieren.","Lange auf den Startbildschirm drücken und die ShredIt-Widgets hinzufügen."],
  bw="Für Windows laden", bm=("Für Apple Chip laden","Für Intel laden"), ba="Für Android laden", fuss="ShredIt ist ein privates Projekt.", alt1="Riffs to Rock auf dem PC", alt2="Lyrics Sheet auf dem Handy", alt3="Band Rehearsal auf dem PC"),
"en": dict(
  titel="ShredIt: tasks, practice plan and lyrics for musicians", besch="ShredIt is a task planner for musicians and bands, for Windows, Mac and Android. It syncs through your own Google Drive.",
  mod="Modules", hol="Download", ds="Privacy", andere="Deutsch", dach="What ShredIt does",
  h1="Get your music organised.", p="ShredIt keeps tasks, practice plan, band work and lyrics together. On Windows PC, Mac and Android phone, even without internet.",
  b1="Download ShredIt", b2="See the modules",
  mh="Five modules", ml="Each one has its own job, and all of them look alike enough that you find your way around at once.",
  mods=[("riffs","Riffs to Rock","Your tasks with priority, due date, reminder and repetition. Drag in an e-mail and it becomes a task."),
        ("shreds","Shreds","What you want to practise today and this week. Plus lists, for example for packing before a gig."),
        ("tabs","Tabs","Topics such as studio or gigs. You see at a glance what is still open for each of them."),
        ("band","Band Rehearsal","The band's shared table: who takes care of what, by when, and how is it going?"),
        ("lyrics","Lyrics Sheet","Lyrics and ideas as a list or tiles, sorted into areas and with colours.")],
  bh="For you and the band", bp=["The whole band sees what is in Band Rehearsal. You invite members by e-mail, and everyone works on their own device.","All other modules stay private."],
  dh="Your data stays with you", dp=["When you sign in with Google, ShredIt creates its own folder in your Google Drive and uses it to sync your PC and phone.","ShredIt only sees the files it has created itself. It cannot read your other files, e-mails or contacts. There are no ads and no tracking. Only if you invite someone to the merch table does ShredIt use a web space, where everything is stored encrypted."],
  dl="Read the privacy policy", gh="Download ShredIt", gl=f"Version {VERSION}, free of charge. Without signing in to Google, everything works except syncing.",
  win=["Download the file and open it.","If Windows warns about an unknown publisher, choose “More info” and then “Run anyway”. ShredIt is not signed yet.","If Smart App Control is on, Windows blocks the installation completely."],
  mac=["Download the right file. The Apple menu shows which chip your Mac has, under “About This Mac”.","Open the file and drag ShredIt into the “Applications” folder.","The first time, macOS blocks the app because Apple has not notarised it. Open System Settings, then “Privacy & Security”, and click “Open Anyway” at the bottom."],
  andr=["Download the file on your phone and open it.","The first time, allow your browser to install apps.","Press and hold the home screen to add the ShredIt widgets."],
  bw="Download for Windows", bm=("Download for Apple chip","Download for Intel"), ba="Download for Android", fuss="ShredIt is a private project.", alt1="Riffs to Rock on the PC", alt2="Lyrics Sheet on the phone", alt3="Band Rehearsal on the PC"),
}

SCOPE = "https://www.googleapis.com/auth/drive.file"
def policy(l, ort):
    m = html.escape(MAIL); n = html.escape(NAME)
    link = f'<a href="mailto:{m}">{m}</a>' if "@" in m else m
    if l == "de": return f"""
<h1>Datenschutzerklärung</h1>
<p class="kurz">ShredIt speichert deine Daten auf deinen Geräten und, wenn du das willst, in deinem eigenen Google Drive. Lädst du jemanden zum Merch-Stand ein, liegt dieser Teil verschlüsselt auf einem Webspace. Der Entwickler kann nichts davon lesen. Verbindest du Claude mit ShredIt, gelten zusätzlich die Hinweise unter „Claude verbinden“.</p>
<p>Stand: {STAND[l]}. Diese Erklärung gilt für die ShredIt-Programme für Windows, Mac und Android und für diese Website.</p>
<h2>Verantwortlich</h2><p>{n}, {link}</p>
<h2>Was ShredIt auf deinem Gerät speichert</h2>
<p>Alles, was du eingibst: Aufgaben, Listen, Notizen, Bilder, Links, angehängte E-Mails, die Personen deiner Band mit Name und E-Mail-Adresse sowie deine Einstellungen. Erinnerungen erzeugt das Gerät selbst. ShredIt enthält keine Werbung, keine Analyse-Dienste und kein Tracking und schickt deine Eingaben nicht an den Entwickler.</p>
<h2>Zugriff auf dein Google-Konto</h2>
<p>Die Anmeldung mit Google ist freiwillig. Sie dient nur dazu, deine Geräte und deine Band abzugleichen. ShredIt fragt dafür genau eine Berechtigung an (<code>drive.file</code>) und nutzt damit Folgendes:</p>
<ul>
<li><strong>Eigene Dateien in Google Drive.</strong> ShredIt legt die Ordner „Shredit“ und, wenn du die Band nutzt, „Shredit Band“ an und liest, ändert und teilt nur Dateien, die ShredIt angelegt hat. Deine übrigen Dateien sind für ShredIt nicht sichtbar.</li>
<li><strong>Kontoangaben.</strong> ShredIt liest Name, E-Mail-Adresse und Kennung des Google-Kontos. E-Mail-Adresse und Kennung bleiben auf deinem Gerät gespeichert, damit du siehst, welches Konto verbunden ist, und damit nicht versehentlich ein anderes Konto abgeglichen wird. Bei einem geteilten Band-Ordner zeigt ShredIt außerdem Name und E-Mail-Adresse der Person, der er gehört.</li>
<li><strong>Anmeldung.</strong> Dein Google-Passwort sieht ShredIt nie. Unter Windows liegt der Anmeldeschlüssel verschlüsselt auf deinem PC. Auf dem Mac liegt er in einer Datei, die nur dein Benutzerkonto lesen kann. Unter Android verwaltet ihn Google auf dem Handy.</li>
</ul>
<p>Der Abgleich läuft direkt zwischen deinem Gerät und Google. Für die Speicherung in Google Drive gilt die <a href="https://policies.google.com/privacy?hl=de">Datenschutzerklärung von Google</a>.</p>
<h2>Verwendung der Google-Daten</h2>
<p>ShredIt verwendet Daten aus Google-Diensten nur für die hier beschriebenen Funktionen. Sie werden nicht verkauft, nicht für Werbung genutzt, nicht zum Trainieren von KI-Modellen verwendet und nicht an andere weitergegeben, außer an die Bandmitglieder, die du selbst einlädst, und an Claude, wenn du es verbindest. Die Nutzung und Weitergabe von Informationen aus Google-APIs hält sich an die <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a> einschließlich der Anforderungen zur eingeschränkten Nutzung (Limited Use).</p>
<h2>Gemeinsame Banddaten</h2>
<p>Was in Band Rehearsal steht, auch die Namen und E-Mail-Adressen der eingetragenen Personen, sehen alle, mit denen der Band-Ordner geteilt ist. Die Einladung verschickt Google per E-Mail. Trag bitte nur Personen ein, die damit einverstanden sind. Private Module landen nie im Band-Ordner.</p>
<h2>Merch-Stand bei Konzerten</h2>
<p>Lädst du jemanden ein, der bei Konzerten deinen Merch verkauft, gleicht ShredIt den Stand zwischen euren Geräten über den Webspace der Band waldgefluester.com ab, der bei Strato liegt. Übertragen werden die Konzerte dieser Person mit Artikeln, Produktbildern, Preisen, Verkäufen und Anteil sowie ihr Name. Die Daten werden auf dem Gerät verschlüsselt. Der Schlüssel steckt nur im Link der Einladung, auf dem Webspace sind die Inhalte nicht lesbar. Bestellungen, Adressen, Lager und Kassen werden dort nicht gespeichert.</p>
<p>Beim Abgleich erhält der Webspace wie bei jedem Aufruf die IP-Adresse des Geräts. Die Adresse des Webspace fragt ShredIt bei dieser Website ab. Was 400 Tage niemand benutzt hat, wird automatisch gelöscht. Auf Wunsch löscht der Verantwortliche die Daten früher. Wer den Link kennt, kann den Stand sehen und mitverkaufen, gib ihn deshalb nur der eingeladenen Person. Ohne Einladung wird der Webspace nicht genutzt.</p>
<h2>Produktbilder aus dem Shop</h2>
<p>Trägst du im Modul Merch die Adresse deines Shops bei Big Cartel ein, lädt dein Gerät die öffentliche Produktliste und die Bilder direkt von dort. Das passiert, wenn du das Fenster „Produktbilder“ öffnest oder dort etwas auswählst. Big Cartel erhält dabei wie bei jedem Aufruf deine IP-Adresse. Bestellungen, Bestand oder Angaben zu dir werden nicht mitgeschickt. Die Bilder liegen danach auf deinem Gerät und, wenn du angemeldet bist, in deinem Google Drive. Ohne Shop-Adresse wird nichts abgerufen.</p>
<h2>Claude verbinden</h2>
<p>Verbindest du Claude, den KI-Assistenten von Anthropic, mit ShredIt, liegt eine Kopie deiner Listen, Riffs, Shreds, Tabs und Notizen verschlüsselt auf dem Webspace der Band waldgefluester.com, der bei Strato liegt. Dort warten auch die Änderungen von Claude, bis eines deiner Geräte sie abholt. Nicht dabei sind Band Rehearsal, Merch, Live, Bilder, Anhänge, Tasks, die aus E‑Mails oder aus einer Band stammen, und wer für einen Task oder Tab verantwortlich oder daran beteiligt ist.</p>
<p>Der Webspace speichert den Schlüssel nicht. Claude schickt ihn aber bei jeder Anfrage mit, und solange das Skript dort antwortet, kann es die Inhalte lesen. Wer das Skript ändern darf, könnte sie also mitlesen. Was Claude liest, geht an Anthropic. Dafür gilt die <a href="https://www.anthropic.com/legal/privacy">Datenschutzerklärung von Anthropic</a>.</p>
<p>Beim Abgleich erhält der Webspace wie bei jedem Aufruf die IP-Adresse des Geräts. Gegen Missbrauch merkt er sich einen Tag lang einen Hash davon. Schaltest du die Verbindung aus, werden die Daten auf dem Webspace gelöscht, ebenso, wenn 30 Tage lang keines deiner Geräte nachfragt. Ohne diese Verbindung wird nichts davon übertragen.</p>
<h2>Links in Notizen</h2>
<p>Fügst du einen Link ein, fragt dein Gerät den Titel direkt bei der verlinkten Seite ab, bei YouTube-Links bei YouTube. Der Betreiber der Seite erhält dabei wie bei jedem Aufruf deine IP-Adresse und die eingestellte Sprache. Angaben zu dir oder deinen Notizen werden nicht mitgeschickt.</p>
<h2>Löschen und Zugriff entziehen</h2>
<ul>
<li>Gelöschte Einträge verschwinden aus der Anzeige. In den Dateien bleiben sie als gelöscht markiert, damit alle Geräte davon erfahren und du es rückgängig machen kannst.</li>
<li>Endgültig entfernst du alles, indem du in Google Drive die Ordner „Shredit“ und „Shredit Band“ löschst und den Papierkorb leerst. Auf dem Handy löscht das Deinstallieren die Daten. Unter Windows lösch nach dem Deinstallieren zusätzlich den Ordner <code>%LOCALAPPDATA%\\{ort}</code>. Auf dem Mac schalte in den Einstellungen von ShredIt den Start beim Anmelden aus, leg ShredIt in den Papierkorb und lösch den Ordner <code>~/Library/Application Support/ShredIt</code>.</li>
<li>Den Zugriff auf dein Google-Konto entziehst du jederzeit unter <a href="https://myaccount.google.com/connections">myaccount.google.com/connections</a>.</li>
</ul>
<h2>Updates</h2>
<p>ShredIt fragt höchstens einmal in der Stunde bei dieser Website nach, ob es eine neue Version gibt, auf dem Handy auch im Hintergrund. Installierst du das Update, lädt dein Gerät die Datei von GitHub, wo auch diese Website liegt. Übertragen wird dabei wie bei jedem Aufruf deine IP-Adresse, aber nichts über dich oder deine Daten.</p>
<h2>Diese Website</h2>
<p>Die Website setzt keine Cookies, lädt nichts von fremden Servern und wertet keine Besuche aus. Sie liegt bei GitHub, und auch die Downloads kommen von dort. GitHub kann technische Zugriffsdaten wie die IP-Adresse kurzzeitig protokollieren, um den Betrieb zu sichern (Art. 6 Abs. 1 lit. f DSGVO).</p>
<h2>Deine Rechte</h2>
<p>Du hast nach der DSGVO das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch und kannst dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Weil deine ShredIt-Daten auf deinen Geräten und in deinem Google Drive liegen, kannst du sie selbst einsehen, ändern und löschen. Schreib bei Fragen an {link}.</p>
<h2>Änderungen</h2><p>Ändert sich, wie ShredIt mit Daten umgeht, wird diese Seite vorher angepasst. Das Datum oben zeigt den Stand.</p>"""
    return f"""
<h1>Privacy policy</h1>
<p class="kurz">ShredIt stores your data on your devices and, if you want, in your own Google Drive. If you invite someone to the merch table, that part is stored encrypted on a web space. The developer cannot read any of it. If you connect Claude to ShredIt, the notes under “Connecting Claude” apply as well.</p>
<p>Last updated: {STAND[l]}. This policy applies to the ShredIt apps for Windows, Mac and Android and to this website.</p>
<h2>Who is responsible</h2><p>{n}, {link}</p>
<h2>What ShredIt stores on your device</h2>
<p>Everything you enter: tasks, lists, notes, pictures, links, attached e-mails, the people in your band with name and e-mail address, and your settings. Reminders are created by the device itself. ShredIt contains no ads, no analytics and no tracking, and does not send your entries to the developer.</p>
<h2>Access to your Google Account</h2>
<p>Signing in with Google is optional. It is only used to sync your devices and your band. ShredIt requests exactly one permission (<code>drive.file</code>) and uses it as follows:</p>
<ul>
<li><strong>Its own files in Google Drive.</strong> ShredIt creates the folders “Shredit” and, if you use the band features, “Shredit Band”. It only reads, changes and shares files that ShredIt has created. Your other files are not visible to ShredIt.</li>
<li><strong>Account details.</strong> ShredIt reads the name, e-mail address and ID of the Google Account. The e-mail address and ID stay stored on your device, so that you can see which account is connected and no other account is synced by mistake. For a shared band folder, ShredIt also shows the name and e-mail address of its owner.</li>
<li><strong>Sign-in.</strong> ShredIt never sees your Google password. On Windows the sign-in key is stored encrypted on your PC. On a Mac it is kept in a file that only your user account can read. On Android it is managed by Google on the phone.</li>
</ul>
<p>Syncing runs directly between your device and Google. Storage in Google Drive is covered by <a href="https://policies.google.com/privacy?hl=en">Google's privacy policy</a>.</p>
<h2>How Google user data is used</h2>
<p>ShredIt uses data from Google services only for the features described here. It is not sold, not used for advertising, not used to train AI models and not passed on to others, except to the band members you invite yourself and to Claude if you connect it. ShredIt's use and transfer of information received from Google APIs adheres to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<h2>Shared band data</h2>
<p>Everyone the band folder is shared with sees what is in Band Rehearsal, including the names and e-mail addresses of the people listed there. Google sends the invitation by e-mail. Please only add people who agree to this. Private modules never end up in the band folder.</p>
<h2>Merch table at gigs</h2>
<p>If you invite someone to sell your merch at gigs, ShredIt syncs the table between your devices through the web space of the band waldgefluester.com, hosted by Strato. What is transferred are this person's gigs with items, product pictures, prices, sales and share, and their name. The data is encrypted on the device. The key is only in the invitation link, so the contents cannot be read on the web space. Orders, addresses, stock and tills are not stored there.</p>
<p>As with any visit, the web space receives the IP address of the device when syncing. ShredIt asks this website for the address of the web space. Data nobody has used for 400 days is deleted automatically. On request, the person responsible deletes it earlier. Anyone who has the link can see the table and sell, so only give it to the person you invite. Without an invitation, the web space is not used.</p>
<h2>Product pictures from the shop</h2>
<p>If you enter the address of your Big Cartel shop in the Merch module, your device loads the public product list and the pictures directly from there. This happens when you open the window “Product pictures” or choose something in it. As with any visit, Big Cartel receives your IP address. Orders, stock or details about you are not sent along. The pictures are then stored on your device and, if you are signed in, in your Google Drive. Without a shop address nothing is requested.</p>
<h2>Connecting Claude</h2>
<p>If you connect Claude, the AI assistant by Anthropic, to ShredIt, a copy of your lists, riffs, shreds, tabs and notes is stored encrypted on the web space of the band waldgefluester.com, hosted by Strato. Changes made by Claude also wait there until one of your devices collects them. Band Rehearsal, Merch, Live, pictures, attachments, tasks that come from e‑mails or from a band, and who is responsible for or takes part in a task or tab are not included.</p>
<p>The web space does not store the key. However, Claude sends it with every request, and while the script there is answering, it can read the contents. Anyone who is allowed to change the script could therefore read them too. What Claude reads goes to Anthropic and is covered by <a href="https://www.anthropic.com/legal/privacy">Anthropic's privacy policy</a>.</p>
<p>As with any visit, the web space receives the IP address of the device when syncing. To prevent abuse, it keeps a hash of it for one day. If you turn the connection off, the data on the web space is deleted, and also if none of your devices checks in for 30 days. Without this connection, none of this is transferred.</p>
<h2>Links in notes</h2>
<p>When you paste a link, your device asks the linked page directly for its title, or YouTube for YouTube links. As with any visit, the operator of that page receives your IP address and the language you have set. Nothing about you or your notes is sent along.</p>
<h2>Deleting data and revoking access</h2>
<ul>
<li>Deleted entries disappear from view. In the files they stay marked as deleted, so that all devices learn about it and you can undo it.</li>
<li>To remove everything for good, delete the folders “Shredit” and “Shredit Band” in Google Drive and empty the bin. On the phone, uninstalling deletes the data. On Windows, also delete the folder <code>%LOCALAPPDATA%\\{ort}</code> after uninstalling. On a Mac, turn off starting at login in the ShredIt settings, move ShredIt to the bin and delete the folder <code>~/Library/Application Support/ShredIt</code>.</li>
<li>You can revoke access to your Google Account at any time at <a href="https://myaccount.google.com/connections">myaccount.google.com/connections</a>.</li>
</ul>
<h2>Updates</h2>
<p>At most once an hour, ShredIt asks this website whether there is a new version, on the phone also in the background. If you install the update, your device downloads the file from GitHub, which also hosts this website. As with any visit, your IP address is transmitted, but nothing about you or your data.</p>
<h2>This website</h2>
<p>The website sets no cookies, loads nothing from other servers and does not analyse visits. It is hosted by GitHub, and the downloads come from there as well. GitHub may briefly log technical access data such as the IP address to keep the service running (Art. 6(1)(f) GDPR).</p>
<h2>Your rights</h2>
<p>Under the GDPR you have the right to access, rectification, erasure, restriction of processing, data portability and objection, and you can lodge a complaint with a data protection authority. Because your ShredIt data is on your devices and in your Google Drive, you can view, change and delete it yourself. If you have questions, write to {link}.</p>
<h2>Changes</h2><p>If the way ShredIt handles data changes, this page is updated first. The date above shows the current version.</p>"""

def seite(l, k, titel, inhalt):
    # Kein Umbruch in "E-Mail".
    inhalt = inhalt.replace("E-Mail", "E\u2011Mail").replace("e-mail", "e\u2011mail")
    t = T[l]; o = "en" if l == "de" else "de"; home, ds = NAMEN[l]
    return f"""<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titel}</title><meta name="description" content="{t['besch']}"><meta name="theme-color" content="#0b0f12">
<link rel="icon" href="b/icon.png"><link rel="alternate" hreflang="{o}" href="{NAMEN[o][k]}"><link rel="stylesheet" href="stil.css"></head><body>
<header><div class="w"><a class="logo" href="{home}"><img src="b/logo.png" alt="">Shred<b style="margin-left:-10px">It</b></a>
<nav><a class="hide" href="{home}#module">{t['mod']}</a><a class="hide" href="{home}#download">{t['hol']}</a><a href="{ds}">{t['ds']}</a><a href="{NAMEN[o][k]}" lang="{o}">{t['andere']}</a></nav></div></header>
<main class="w{' text' if k else ''}">{inhalt}</main>
<footer><div class="w"><span>{t['fuss']}</span><nav><a href="{ds}">{t['ds']}</a><a href="{NAMEN[o][k]}" lang="{o}">{t['andere']}</a></nav></div></footer></body></html>
"""

def start(l):
    t = T[l]; ds = NAMEN[l][1]
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    ps = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    return f"""
<div class="hero"><h1>{t['h1']}</h1><p>{t['p']}</p><div class="go"><a class="btn" href="#download">{t['b1']}</a><a class="btn q" href="#module">{t['b2']}</a></div></div>
<div class="show"><img class="pc" src="i/pc-riffs-{l}.webp" width="2000" height="1265" alt="{t['alt1']}"><img class="ph" src="i/handy-tiles-{l}.webp" width="720" height="1559" alt="{t['alt2']}"></div>
<section id="module"><h2>{t['mh']}</h2><p class="lead">{t['ml']}</p><ul class="mods">{''.join(f'<li><img src="b/{i}.svg" alt=""><h3>{n}</h3><p>{x}</p></li>' for i,n,x in t['mods'])}</ul></section>
<section class="duo"><div><h2>{t['bh']}</h2>{ps(t['bp'])}</div><img src="i/pc-band-{l}.webp" width="2000" height="1265" loading="lazy" alt="{t['alt3']}"></section>
<section><h2>{t['dh']}</h2>{''.join(f'<p class="lead">{x}</p>' for x in t['dp'])}<p class="lead"><a href="{ds}">{t['dl']}</a></p></section>
<section id="download"><h2>{t['gh']}</h2><p class="lead">{t['gl']}</p><div class="get">
<div><h3>Windows</h3><ol>{li(t['win'])}</ol><div class="to"><a class="btn" href="{LADEN}ShredIt-Windows.exe" download>{t['bw']}</a></div></div>
<div><h3>Mac</h3><ol>{li(t['mac'])}</ol><div class="to"><a class="btn" href="{LADEN}ShredIt-Mac-Apple.dmg" download>{t['bm'][0]}</a><a class="btn" href="{LADEN}ShredIt-Mac-Intel.dmg" download>{t['bm'][1]}</a></div></div>
<div><h3>Android</h3><ol>{li(t['andr'])}</ol><div class="to"><a class="btn" href="{LADEN}ShredIt-Android.apk" download>{t['ba']}</a></div></div></div></section>"""

ORT = "ShredIt-Daten"
os.chdir(HIER); open("stil.css","w").write(CSS)
for l in T:
    a, b = NAMEN[l]
    open(a,"w").write(seite(l,0,T[l]['titel'],start(l)))
    open(b,"w").write(seite(l,1,T[l]['ds']+" – ShredIt" if l=="de" else "Privacy policy – ShredIt",policy(l,ORT)))
