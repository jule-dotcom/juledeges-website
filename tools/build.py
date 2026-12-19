#!/usr/bin/env python3
"""Builds the two language versions of juledeges.com from src/site.html.

German is the main language (index.html at the root), English lives in en/index.html.
Edit texts in src/site.html (English) and the German strings below, then run:
    python3 tools/build.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / 'src' / 'site.html').read_text(encoding='utf-8')

# English source text -> German text. Longest strings are replaced first.
DE = [
 # head
 ('Jule Deges, organizational psychologist. Coaching, moderation and speaking, and AI in HR, learning and coaching, grounded in behavioral science.',
  'Jule Deges, Organisationspsychologin. Coaching, Moderation und Keynotes sowie KI in HR, Lernen und Coaching, fundiert in Verhaltenswissenschaft.'),
 ('Jule Deges · Organizational psychologist &amp; coach', 'Jule Deges · Organisationspsychologin &amp; Coach'),
 # header + nav
 ('aria-label="Jule Deges, home"', 'aria-label="Jule Deges, Startseite"'),
 ('Book a 30 min intro call', '30 Min. Kennenlernen buchen'),
 ('aria-label="Main"', 'aria-label="Hauptmenü"'),
 ('Individual &amp; Team Coaching', 'Einzel- &amp; Teamcoaching'),
 ('Moderation &amp; Speaking', 'Moderation &amp; Keynotes'),
 ('AI in HR, Learning &amp; Coaching', 'KI in HR, Lernen &amp; Coaching'),
 ('>About me<', '>Über mich<'),
 ("Let's talk.", 'Lass uns sprechen.'),
 ("Let's talk", 'Lass uns sprechen'),
 # hero
 ("Hi there, I'm Jule.", 'Hallo, ich bin Jule.'),
 ('<span class="dim">Insight is easy.</span><br>Behavior change<br>is hard.',
  '<span class="dim">Verstehen ist leicht.</span><br>Verändern ist schwer.'),
 ("And it's my favorite problem. I'm an organizational psychologist, and I help companies make change stick: start with what the business needs, design for how people really learn, and measure what actually shifts.",
  'Und genau das ist mein Lieblingsproblem. Als Organisationspsychologin helfe ich Unternehmen, dass Veränderung bleibt: Ich setze bei dem an, was das Geschäft braucht, gestalte so, wie Menschen wirklich lernen, und messe, was sich tatsächlich verändert.'),
 ('See how I help', 'So helfe ich'),
 ('alt="Portrait of Jule Deges"', 'alt="Porträt von Jule Deges"'),
 # offers
 ('>How I help<', '>So arbeite ich<'),
 ('One foundation. Three ways to work together.', 'Eine Grundlage. Drei Wege der Zusammenarbeit.'),
 ('>The foundation<', '>Die Grundlage<'),
 ('>Behavioral science<', '>Verhaltenswissenschaft<'),
 ('How people really learn and change, grounded in research and tested in practice.',
  'Wie Menschen wirklich lernen und sich verändern. Fundiert in der Forschung, erprobt in der Praxis.'),
 ('For executives, leadership teams and the leaders HR develops. Coaching that turns intent into behavior.',
  'Für Führungskräfte, Führungsteams und Programme der Führungskräfteentwicklung. Coaching, das aus Vorsätzen Verhalten macht.'),
 ('<li>Individual coaching</li><li>Team coaching</li><li>Leadership development</li>',
  '<li>Einzelcoaching</li><li>Teamcoaching</li><li>Führungskräfteentwicklung</li>'),
 ('Learn more', 'Mehr erfahren'),
 ('Keynotes and moderation for leadership conferences, large-group formats and company events.',
  'Keynotes und Moderation für Führungskonferenzen, Großgruppenformate und Unternehmensevents.'),
 ('<li>Keynotes</li><li>Moderation</li>', '<li>Keynotes</li><li>Moderation</li>'),
 ('AI coaches and learning agents that help people learn, lead and work differently.',
  'KI-Coaches und Lernagenten, die Menschen helfen, anders zu lernen, zu führen und zu arbeiten.'),
 ('Building AI agents for HR, learning &amp; coaching', 'KI-Agenten für HR, Lernen &amp; Coaching bauen'),
 ('AI operating model', 'KI-Operating-Model'),
 ('AI Academy for HR and L&amp;D', 'KI-Academy für HR und L&amp;D'),
 ('aria-label="Jule on stage at TEDxNuremberg"', 'aria-label="Jule auf der Bühne bei TEDxNuremberg"'),
 # challenge
 ('>The challenge<', '>Die Herausforderung<'),
 ('Companies invest in their people. Little of it changes how work gets done.',
  'Unternehmen investieren in ihre Leute. Am Arbeitsalltag ändert das oft wenig.'),
 ('What it takes: start with the business, design for how people really learn and change, and measure what shifts.',
  'Was es braucht: beim Geschäft ansetzen, so gestalten, wie Menschen wirklich lernen und sich verändern, und messen, was sich bewegt.'),
 ('Built far from the business', 'Am Geschäft vorbei geplant'),
 ('Programs start from trends, catalogs or new tools, not from the outcome the business needs.',
  'Programme entstehen aus Trends, Katalogen oder neuen Tools, nicht aus dem Ergebnis, das das Unternehmen braucht.'),
 ('Training rarely becomes behavior', 'Training wird selten zu Verhalten'),
 ('The most common training methods show minimal effects on measurable behavior (Albarracín et al., 2024).',
  'Die gängigsten Trainingsmethoden zeigen kaum Wirkung auf messbares Verhalten (Albarracín et al., 2024).'),
 ('Measured by activity, not impact', 'Gemessen an Aktivität, nicht an Wirkung'),
 ('We count participants, completions and launches. Rarely what people do differently.',
  'Gezählt werden Teilnehmende, Abschlüsse und Launches. Selten, was Menschen anders machen.'),
 # academy teaser
 ('Build your own AI coaches and learning agents.', 'Bau deine eigenen KI-Coaches und Lernagenten.'),
 ('Download the free canvas to plan your first one, or register your interest in the first cohort, starting March 2027.',
  'Plane deinen ersten mit dem kostenlosen Canvas oder merk dich für die erste Kohorte ab März 2027 vor.'),
 ('Go to the Academy', 'Zur Academy'),
 ('>Rooted in science<', '>Wissenschaftlich fundiert<'),
 ('My practice rests on research, including my own peer-reviewed work on nudging.',
  'Meine Arbeit baut auf Forschung auf, auch auf meiner eigenen, peer-reviewten Arbeit zu Nudging.'),
 ('Research and publications', 'Forschung und Publikationen'),
 # coaching
 ('Coaching that turns intent into behavior', 'Coaching, das aus Vorsätzen Verhalten macht'),
 ('For leaders and leadership teams in change, and for the HR and L&amp;D teams who develop them.',
  'Für Führungskräfte und Führungsteams in Veränderung und für die HR- und L&amp;D-Teams, die sie entwickeln.'),
 ('<h3>Individual coaching</h3>', '<h3>Einzelcoaching</h3>'),
 ('For executives and senior leaders facing a new role, a transformation or a tough leadership call. Solution-focused, transfer-built, and grounded in coaching science.',
  'Für Executives und Führungskräfte vor einer neuen Rolle, einer Transformation oder einer schwierigen Führungsentscheidung. Lösungsorientiert, auf Transfer ausgelegt und fundiert in der Coaching-Wissenschaft.'),
 ('For leaders, division heads and executives', 'Für Führungskräfte, Bereichsleitungen und Executives'),
 ('<h3>Team coaching</h3>', '<h3>Teamcoaching</h3>'),
 ('For executive and leadership teams that need to align in change: clarify roles, decide together and lead the organization through transformation.',
  'Für Geschäftsführungs- und Führungsteams, die sich in Veränderung neu ausrichten: Rollen klären, gemeinsam entscheiden und die Organisation durch die Transformation führen.'),
 ('For leadership teams and teams in change', 'Für Führungsteams und Teams in Veränderung'),
 ('<h3>Leadership development</h3>', '<h3>Führungskräfteentwicklung</h3>'),
 ('Multi-method programs that combine coaching, training, peer learning and AI coaching and learning technology, with transfer designed in from day one. Success is measured by what leaders do differently.',
  'Programme, die Coaching, Training, Peer Learning sowie KI-Coaching- und Lerntechnologie verbinden, mit Transfer von Anfang an mitgedacht. Erfolg misst sich daran, was Führungskräfte anders machen.'),
 ('For HR and L&amp;D teams', 'Für HR- und L&amp;D-Teams'),
 ('>What makes it different<', '>Was es anders macht<'),
 ('Behavior change, made simple.', 'Verhaltensänderung, einfach gemacht.'),
 ('Insight in a session is only the start. I design the environment, the content and the methods around it, so the new behavior becomes the easy one.',
  'Die Erkenntnis in der Session ist nur der Anfang. Ich gestalte das Umfeld, die Inhalte und die Methoden drumherum, damit das neue Verhalten das leichte wird.'),
 ('<strong>Insight</strong><span class="muted">in the session</span>', '<strong>Erkenntnis</strong><span class="muted">in der Session</span>'),
 ('<span class="muted">environment, content, methods</span>', '<span class="muted">Umfeld, Inhalte, Methoden</span>'),
 ('<strong>Behavior</strong><span class="muted">that lasts</span>', '<strong>Verhalten</strong><span class="muted">das bleibt</span>'),
 ('Rooted in behavioral science and my own research', 'Fundiert in Verhaltenswissenschaft und eigener Forschung'),
 # speaking
 ('On stage at leadership and company events', 'Auf der Bühne bei Führungs- und Unternehmensevents'),
 ('alt="Jule Deges moderating a summit"', 'alt="Jule Deges moderiert einen Summit"'),
 ('alt="Jule Deges speaking to a large audience"', 'alt="Jule Deges spricht vor großem Publikum"'),
 ('alt="Jule Deges on a panel"', 'alt="Jule Deges auf einem Panel"'),
 ('alt="Jule Deges facilitating a leadership session"', 'alt="Jule Deges leitet eine Führungssession"'),
 ("A psychologist's eye for the room.", 'Mit dem Blick einer Psychologin für den Raum.'),
 ("Large-group formats, leadership conferences and company offsites, moderated with a psychologist's eye for what makes the difference in in-person events.",
  'Großgruppenformate, Führungskonferenzen und Offsites, moderiert mit dem Blick einer Psychologin dafür, was bei Präsenzformaten den Unterschied macht.'),
 ('Behavioral science at work: why insight rarely changes behavior, and what does',
  'Verhaltenswissenschaft im Job: Warum Erkenntnis selten Verhalten ändert und was stattdessen wirkt'),
 ("AI coaching: where AI amplifies human coaching and where it can't replace it",
  'KI-Coaching: Wo KI menschliches Coaching verstärkt und wo sie es nicht ersetzen kann'),
 ('The future of learning at work', 'Die Zukunft des Lernens im Job'),
 # AI page
 ('AI your people actually use.', 'KI, die deine Leute wirklich nutzen.'),
 ('Most AI in HR and learning gets launched, then quietly ignored. I help you pick the use cases that matter, design for how people really learn and work, and build adoption in from day one.',
  'Die meisten KI-Lösungen in HR und Lernen werden gelauncht und dann still ignoriert. Ich helfe dir, die Use Cases zu wählen, die zählen, so zu gestalten, wie Menschen wirklich lernen und arbeiten, und die Nutzung von Anfang an mitzudenken.'),
 ('<span class="mono">Consulting</span>', '<span class="mono">Beratung</span>'),
 ('Hands-on support to design AI agents and coaches for HR, P&amp;C and L&amp;D: from purpose and conversation design to testing and rollout.',
  'Praktische Begleitung beim Gestalten von KI-Agenten und -Coaches für HR, P&amp;C und L&amp;D: vom Zweck über das Gesprächsdesign bis zu Test und Rollout.'),
 ('For HR, People &amp; Culture and L&amp;D', 'Für HR, People &amp; Culture und L&amp;D'),
 ('Modular sparring for leadership teams on redesigning work, roles, processes and skills for AI.',
  'Modulares Sparring für Führungsteams: Arbeit, Rollen, Prozesse und Skills für KI neu gestalten.'),
 ('For senior executives and division heads', 'Für Geschäftsführung und Bereichsleitungen'),
 ('Start with the free AI Coaching &amp; Learning Canvas, or join the first 8-week cohort in March 2027 and build your own AI coach or learning agent.',
  'Starte mit dem kostenlosen AI Coaching &amp; Learning Canvas oder bau in der ersten 8-wöchigen Kohorte ab März 2027 deinen eigenen KI-Coach oder Lernagenten.'),
 ("Design AI yourself, not just buy it.", 'KI selbst gestalten, nicht nur einkaufen.'),
 ("For HR, L&amp;D and People &amp; Culture teams. Whether you are looking for the right first use case or have built agents that people don't use yet.",
  'Für HR-, L&amp;D- und People-&amp;-Culture-Teams. Egal, ob du den richtigen ersten Use Case suchst oder schon Agenten gebaut hast, die noch kaum jemand nutzt.'),
 ('01 · Free download', '01 · Kostenloser Download'),
 ('The AI Coaching &amp; Learning Canvas', 'Der AI Coaching &amp; Learning Canvas'),
 ('Go from a first idea to a clear use case for an AI coach or learning companion in 60 to 90 minutes. With a guide, sent to you by e-mail.',
  'In 60 bis 90 Minuten von der ersten Idee zum klaren Use Case für einen KI-Coach oder Lernbegleiter. Mit Anleitung, per E-Mail.'),
 ('Five phases, from purpose to impact', 'Fünf Phasen, vom Zweck bis zur Wirkung'),
 ('Every field explained, with two examples', 'Jedes Feld erklärt, mit zwei Beispielen'),
 ('Three test questions and a self-check', 'Drei Testfragen und ein Selbstcheck'),
 ('Download the canvas for free', 'Canvas kostenlos herunterladen'),
 ('02 · Founding cohort', '02 · Erste Kohorte'),
 ('Build your own AI coach in 8 weeks', 'In 8 Wochen zum eigenen KI-Coach'),
 ('Live online, in six steps: strategy, use cases, build, test, feedback and showcase. An AI transfer coach supports you between sessions.',
  'Live online, in sechs Schritten: Strategie, Use Cases, Bauen, Testen, Feedback und Showcase. Ein KI-Transfercoach begleitet dich zwischen den Sessions.'),
 ('<span>March 2027</span>', '<span>März 2027</span>'),
 ('<span class="mono">Places</span><span>12 to 16, by application</span>', '<span class="mono">Plätze</span><span>12 bis 16, per Bewerbung</span>'),
 ('<span class="mono">Applications</span><span>Open on 11 January 2027</span>', '<span class="mono">Bewerbung</span><span>ab 11. Januar 2027</span>'),
 ('<span class="mono">Certificate</span>', '<span class="mono">Zertifikat</span>'),
 ('Register your interest', 'Interesse vormerken'),
 ('>My position<', '>Meine Haltung<'),
 ('Launches are easy. Adoption is hard. Design for the second.', 'Launchen ist leicht. Nutzung ist schwer. Ich gestalte für das Zweite.'),
 # about
 ("Hi, I'm Jule.", 'Hallo, ich bin Jule.'),
 ("I'm an organizational psychologist, and I'm a little obsessed with one question: why do people know what to do differently, and then don't?",
  'Ich bin Organisationspsychologin und ein bisschen besessen von einer Frage: Warum wissen Menschen, was sie anders machen sollten, und tun es dann doch nicht?'),
 ("That gap between insight and behavior is where I love to work. It's where good intentions get lost, where programs quietly fade, and where the right design can change how a whole team works. I bring science to it, a lot of curiosity and real joy in the moment something finally clicks for people.",
  'In dieser Lücke zwischen Erkenntnis und Verhalten arbeite ich am liebsten. Dort gehen gute Vorsätze verloren, dort versanden Programme leise, und dort kann das richtige Design verändern, wie ein ganzes Team arbeitet. Ich bringe Wissenschaft mit, viel Neugier und echte Freude an dem Moment, in dem es bei Menschen endlich Klick macht.'),
 ('alt="Jule Deges speaking on stage"', 'alt="Jule Deges auf der Bühne"'),
 ('>My story<', '>Mein Weg<'),
 ('From people data to people in the room.', 'Von People-Daten zu Menschen im Raum.'),
 ('Where I started', 'Wo ich angefangen habe'),
 ('Seeing the gap', 'Die Lücke sehen'),
 ("At Aon, Kincentric and Glint/LinkedIn I helped large organizations listen to their people and assess their leaders. The data was rich. What happened afterwards often wasn't. That's when I knew which problem I wanted to work on.",
  'Bei Aon, Kincentric und Glint/LinkedIn habe ich großen Organisationen geholfen, ihren Mitarbeitenden zuzuhören und ihre Führungskräfte einzuschätzen. Die Daten waren reichhaltig. Was danach passierte, oft nicht. Da wusste ich, an welchem Problem ich arbeiten will.'),
 ('Where I went deep', 'Wo ich tief eingestiegen bin'),
 ('Coaching at scale', 'Coaching im großen Maßstab'),
 ('At CoachHub I became Principal Behavioral Scientist, designing and evaluating large coaching programs and helping shape AI coaching from the inside. I learned what technology can do for learning, and where only people can make the difference.',
  'Bei CoachHub wurde ich Principal Behavioral Scientist, habe große Coaching-Programme gestaltet und evaluiert und KI-Coaching von innen mitgeprägt. Ich habe gelernt, was Technologie für das Lernen leisten kann und wo nur Menschen den Unterschied machen.'),
 ('Where I am now', 'Wo ich heute bin'),
 ('Independent, on purpose', 'Bewusst unabhängig'),
 ('Since 2024 I work independently from Verona, across the DACH region and beyond. I coach leaders and teams, design development that sticks, speak on stage and keep researching how nudges help learning last.',
  'Seit 2024 arbeite ich unabhängig von Verona aus, im DACH-Raum und darüber hinaus. Ich coache Führungskräfte und Teams, gestalte Entwicklung, die bleibt, stehe auf der Bühne und forsche weiter dazu, wie Nudges Lernen nachhaltig machen.'),
 ('<span class="mono">Studied</span>', '<span class="mono">Studium</span>'),
 ('University of East London (Distinction). BSc Psychology,', 'University of East London (mit Auszeichnung). BSc Psychologie,'),
 ('<span class="mono">Coaching since</span><span>2018, with leaders and teams in organizations.</span>',
  '<span class="mono">Coaching seit</span><span>2018, mit Führungskräften und Teams in Organisationen.</span>'),
 ('<span class="mono">Works in</span><span>German and English.</span>', '<span class="mono">Sprachen</span><span>Deutsch und Englisch.</span>'),
 ('Research &amp; writing', 'Forschung &amp; Publikationen'),
 ('<h2>Rooted in science.</h2>', '<h2>Wissenschaftlich fundiert.</h2>'),
 ('Practice and research feed each other in my work.', 'Praxis und Forschung befruchten sich in meiner Arbeit gegenseitig.'),
 ('· Book chapter', '· Buchkapitel'),
 ('<h3>Ethical decision-making frameworks</h3>', '<h3 lang="en">Ethical decision-making frameworks</h3>'),
 ('<h3><a href="https://doi.org/10.1007/s41042-023-00140-3">', '<h3 lang="en"><a href="https://doi.org/10.1007/s41042-023-00140-3">'),
 ('>Featured in<', '>Bekannt aus<'),
 # legal
 ('>Legal notice<', '>Rechtliches<'),
 ('>Privacy policy<', '>Datenschutz<'),
 ('font-size:clamp(36px,4.4vw,60px)">Privacy</h1>', 'font-size:clamp(36px,4.4vw,60px)">Datenschutzerklärung</h1>'),
 ('<div class="legal" lang="de">', '<div class="legal">'),
 # contact
 ('<span class="mono">Contact</span>', '<span class="mono">Kontakt</span>'),
 ('Tell me how I can help.', 'Erzähl mir, wobei ich helfen kann.'),
 ('Your message could not be sent. Please try again.', 'Deine Nachricht konnte nicht gesendet werden. Bitte versuch es noch einmal.'),
 ('Thanks! Your message is on its way. I&#39;ll get back to you soon.', 'Danke! Deine Nachricht ist unterwegs. Ich melde mich bald bei dir.'),
 ('>Work email<', '>Geschäftliche E-Mail<'),
 ('What&#39;s on your mind?', 'Worum geht es dir?'),
 ('A change that won&#39;t stick, an event you&#39;re planning, an idea you&#39;d like to test…',
  'Eine Veränderung, die nicht hält, ein Event, das du planst, eine Idee, die du testen möchtest …'),
 ('</svg>Send</button>', '</svg>Senden</button>'),
 ('<input type="hidden" name="locale" value="en">', '<input type="hidden" name="locale" value="de">'),
 ("window.LOCALE = 'en';", "window.LOCALE = 'de';"),
 ('"Please check this entry and try again."', '"Bitte prüfe diese Eingabe und versuch es noch einmal."'),
 ('"This field cannot be left blank."', '"Dieses Feld darf nicht leer sein."'),
 # band + footer
 ('aria-label="Trusted by"', 'aria-label="Kund:innen"'),
 ('Trusted by · a selection of clients', 'Eine Auswahl meiner Kund:innen'),
 ("You invest in your people. Let's make it show in how work gets done.",
  'Du investierst in deine Leute. Lass uns dafür sorgen, dass man es im Arbeitsalltag sieht.'),
 ('<a href="#privacy">Privacy</a>', '<a href="#privacy">Datenschutz</a>'),
 ("'Play video':'Pause video'", "'Video abspielen':'Video pausieren'"),
 ('aria-label="Pause video"', 'aria-label="Video pausieren"'),
]

PRIV_DE = '''<div class="legal">
<p>Diese Erklärung beschreibt, welche personenbezogenen Daten beim Besuch dieser Website verarbeitet werden und warum. Stand: 1. Dezember 2026.</p>

<h2>1. Verantwortliche</h2>
<p>Jule Deges, Leykestraße 3, 12052 Berlin, Deutschland. E-Mail: jule@juledeges.com. Telefon: +49 1575 3298112.</p>

<h2>2. Hosting und Server-Logfiles</h2>
<p>Diese Website wird bei GitHub Pages gehostet, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf einer Seite verarbeitet GitHub technische Daten wie deine IP-Adresse, Datum und Uhrzeit des Abrufs und deinen Browser, um die Website auszuliefern und sicher zu betreiben. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren, funktionierenden Website). Details: Datenschutzerklärung von GitHub unter docs.github.com/site-policy/privacy-policies/github-general-privacy-statement.</p>
<p>GitHub ist unter dem EU-U.S. Data Privacy Framework zertifiziert, das die Übermittlung von Daten in die USA abdeckt (Art. 45 DSGVO). Die Domain juledeges.com ist bei GoDaddy registriert.</p>

<h2>3. Keine Cookies, kein Tracking</h2>
<p>Diese Website setzt keine Cookies und nutzt keine Analyse- oder Tracking-Tools. Schriften, Bilder und das Video werden vom eigenen Server dieser Website geladen; dabei werden keine Daten an Dritte übermittelt. Einziger externer Inhalt ist das Kontaktformular (siehe Abschnitt 4).</p>

<h2>4. Kontaktformular</h2>
<p>Wenn du das Kontaktformular nutzt, werden deine Angaben (Name, E-Mail-Adresse und deine Nachricht) verarbeitet, um deine Anfrage zu beantworten. Das Formular wird von Brevo bereitgestellt (Sendinblue SAS, 17 rue Salneuve, 75017 Paris, Frankreich), das die Daten in meinem Auftrag auf Grundlage eines Auftragsverarbeitungsvertrags verarbeitet. Beim Öffnen der Kontaktseite werden Stylesheet und Skript des Formulars von Servern von Brevo geladen, die dafür deine IP-Adresse und Browserinformationen erhalten.</p>
<p>Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen) und Art. 6 Abs. 1 lit. f DSGVO (Beantwortung deiner Anfrage). Ich lösche die Daten, sobald deine Anfrage erledigt ist, sofern keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

<h2>5. Kontakt per E-Mail oder Telefon</h2>
<p>Wenn du mich direkt kontaktierst, verarbeite ich deine Angaben, um deine Anfrage zu bearbeiten. Rechtsgrundlage: Art. 6 Abs. 1 lit. b und f DSGVO.</p>

<h2>6. Buchung eines Kennenlerngesprächs</h2>
<p>Der Button „30 Min. Kennenlernen buchen“ führt zu einer Buchungsseite von Google Kalender. Erst wenn du ihn anklickst, verlässt du diese Website, und Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, verarbeitet die Daten, die du dort eingibst (etwa Name, E-Mail-Adresse und den gewählten Termin). Dabei können Daten an Google LLC in den USA übermittelt werden, die unter dem EU-U.S. Data Privacy Framework zertifiziert ist. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO. Details: Datenschutzerklärung von Google unter policies.google.com/privacy.</p>

<h2>7. Links zu LinkedIn und zur Academy-Seite</h2>
<p>Diese Website verlinkt mit einfachen Links auf mein LinkedIn-Profil und auf die separate Academy-Landingpage (whats-next-canvas.vercel.app). An diese Seiten werden erst Daten übermittelt, wenn du einen Link anklickst; was dort geschieht, beschreiben deren eigene Datenschutzerklärungen.</p>

<h2>8. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18) und Datenübertragbarkeit (Art. 20) sowie das Recht, eine Einwilligung jederzeit mit Wirkung für die Zukunft zu widerrufen (Art. 7 Abs. 3).</p>
<p><strong>Widerspruchsrecht:</strong> Soweit die Verarbeitung auf Art. 6 Abs. 1 lit. f DSGVO beruht, kannst du ihr jederzeit aus Gründen, die sich aus deiner besonderen Situation ergeben, widersprechen (Art. 21 DSGVO).</p>
<p>Außerdem hast du das Recht, dich bei einer Datenschutzaufsichtsbehörde zu beschweren, zum Beispiel bei der Berliner Beauftragten für Datenschutz und Informationsfreiheit.</p>

<h2>9. Verschlüsselung</h2>
<p>Diese Website nutzt SSL-/TLS-Verschlüsselung. Eine verschlüsselte Verbindung erkennst du an „https://“ in der Adresszeile deines Browsers.</p>
</div>'''

DOTS = {
 'de': ('Einzel- und Teamcoaching anzeigen', 'Moderation und Keynotes anzeigen', 'KI in HR, Lernen und Coaching anzeigen'),
 'en': ('Show Individual and Team Coaching', 'Show Moderation and Speaking', 'Show AI in HR, Learning and Coaching'),
}

def finish(html, lang):
    for k, v in zip(('dotA', 'dotB', 'dotC'), DOTS[lang]):
        html = html.replace('{{%s}}' % k, v)
    html = html.replace('{{LANG}}', lang)
    if lang == 'de':
        sw = '<div class="lang" aria-label="Sprache"><a aria-current="true" lang="de">DE</a><span aria-hidden="true">/</span><a href="en/" data-base="en/" lang="en" hreflang="en">EN</a></div>'
    else:
        sw = '<div class="lang" aria-label="Language"><a href="../" data-base="../" lang="de" hreflang="de">DE</a><span aria-hidden="true">/</span><a aria-current="true" lang="en">EN</a></div>'
    html = html.replace('{{LANGSWITCH}}', sw)
    left = re.findall(r'\{\{[A-Za-z]+\}\}', html)
    assert not left, left
    return html

def build_de():
    html = SRC
    a, b = html.index('<!--PRIV-->'), html.index('<!--/PRIV-->') + len('<!--/PRIV-->')
    html = html[:a] + PRIV_DE + html[b:]
    missing = []
    for en, de in sorted(DE, key=lambda p: -len(p[0])):
        if en not in html:
            missing.append(en)
        html = html.replace(en, de)
    if missing:
        sys.exit('Not found in src/site.html (update the DE list):\n- ' + '\n- '.join(missing))
    return finish(html, 'de')

def build_en():
    html = SRC.replace('<!--PRIV-->', '').replace('<!--/PRIV-->', '')
    html = finish(html, 'en')
    # one folder down: point to shared files at the root
    html = re.sub(r'''(src|href|poster)="(img|media|fonts)/''', r'\1="../\2/', html)
    html = html.replace("url('fonts/", "url('../fonts/")
    return html

(ROOT / 'index.html').write_text(build_de(), encoding='utf-8')
(ROOT / 'en').mkdir(exist_ok=True)
(ROOT / 'en' / 'index.html').write_text(build_en(), encoding='utf-8')
print('Built index.html (de) and en/index.html (en)')
