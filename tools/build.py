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
 ('Behavioral Scientist | Executive &amp; Team Coach | Helping HR &amp; L&amp;D build AI coaches and learning agents people actually use | Speaker &amp; Moderator',
  'Verhaltenswissenschaftlerin | Executive &amp; Team Coach | Ich helfe HR &amp; L&amp;D, KI-Coaches und Lernagenten zu bauen, die Menschen wirklich nutzen | Speakerin &amp; Moderatorin'),
 ('aria-label="Jule Deges, home"',
  'aria-label="Jule Deges, Startseite"'),
 ('Book a 30 min intro call',
  '30 Min. Kennenlernen'),
 ('aria-label="Main"',
  'aria-label="Hauptmenü"'),
 ('Individual &amp; Team Coaching',
  'Einzel- &amp; Teamcoaching'),
 ('Moderation &amp; Speaking',
  'Moderation &amp; Keynotes'),
 ('AI in HR, Learning &amp; Coaching',
  'KI für HR &amp; L&amp;D'),
 ('>About me<',
  '>Über mich<'),
 ("Let's talk.",
  'Lass uns sprechen.'),
 ("Let's talk",
  'Lass uns sprechen'),
 ("Hi there, I'm Jule.",
  'Hallo, ich bin Jule.'),
 ('<span class="dim">Insight is easy.</span><br>Behavior change<br>is hard.',
  '<span class="dim">Einsicht ist leicht.</span><br>Verhaltensänderung<br>ist schwer.'),
 ('Companies invest heavily in their people. Little of it changes how work gets done. My work as an organizational psychologist sits in that gap:',
  'Unternehmen investieren viel in ihre Leute. Im Arbeitsalltag kommt davon wenig an. Genau hier setze ich als Organisationspsychologin an:'),
 ('<li>Start with the business</li><li>Design for how people really learn and change</li><li>Measure what shifts</li>',
  '<li>Vom Business-Ziel aus denken, nicht vom Trainingskatalog</li><li>Entwicklung so gestalten, dass sie im Alltag ankommt</li><li>Wirkung messen statt Teilnahme zählen</li>'),
 ('Three patterns I see again and again. And with AI, they are repeating.',
  'Drei Muster sehe ich immer wieder. Und mit KI wiederholen sie sich gerade.'),
 ('3 ways to work together: coaching, keynotes and AI consulting for HR &amp; L&amp;D',
  '3 Wege der Zusammenarbeit: Coaching, Keynotes und KI-Beratung für HR &amp; L&amp;D'),
 ('alt="Portrait of Jule Deges"',
  'alt="Porträt von Jule Deges"'),
 ('>How I help<',
  '>So arbeite ich<'),
 ('One foundation. Three ways to work together.',
  'Eine Grundlage. Drei Wege zusammenzuarbeiten.'),
 ('>The foundation<',
  '>Die Grundlage<'),
 ('>Behavioral science<',
  '>Verhaltenswissenschaft<'),
 ('How people really learn and change, grounded in research and tested in practice.',
  'Wie Menschen wirklich lernen und sich verändern. Auf Forschung basiert, in der Praxis erprobt.'),
 ('For executives, leadership teams and the leaders HR develops. Coaching that turns intent into behavior.',
  'Für Führungskräfte und Führungsteams, die Veränderung gestalten wollen. Und für HR, wenn Führung im ganzen Unternehmen wachsen soll.'),
 ('<li>Individual coaching</li><li>Team coaching</li><li>Leadership development</li>',
  '<li>Einzelcoaching</li><li>Teamcoaching</li><li>Führungskräfteentwicklung</li>'),
 ('Learn more',
  'Mehr erfahren'),
 ('Keynotes and moderation for leadership offsites, conferences and large-group events.',
  'Keynotes und Moderation für Führungskräfte-Offsites, Konferenzen und Großgruppenevents.'),
 ('<li>Keynotes</li><li>Moderation</li>',
  '<li>Keynotes</li><li>Moderation</li>'),
 ('Bringing AI into HR and L&amp;D strategically, with agents that hold good conversations and actually get used.',
  'KI strategisch in HR und L&amp;D verankern: mit Agenten, die gute Gespräche führen und wirklich genutzt werden.'),
 ('AI strategy &amp; agents for HR &amp; L&amp;D',
  'KI-Strategie &amp; Agenten für HR &amp; L&amp;D'),
 ('AI operating model',
  'KI-Operating-Model'),
 ("What's Next Academy for HR &amp; L&amp;D",
  "What's Next Academy für HR &amp; L&amp;D"),
 ('aria-label="Jule on stage at TEDxNuremberg"',
  'aria-label="Jule auf der Bühne bei TEDxNuremberg"'),
 ('>The challenge<',
  '>Die Herausforderung<'),
 ('<h2>Why so little shows up in everyday work.</h2>',
  '<h2>Warum so wenig im Alltag ankommt.</h2>'),
 ('Built far from the business',
  'Am Business vorbei geplant'),
 ('Programs start from trends, catalogs or new tools, not from the outcome the business needs.',
  'Programme folgen Trends, Katalogen oder dem neuesten Tool. Was das Business wirklich braucht, gerät aus dem Blick.'),
 ('Training rarely becomes behavior',
  'Training wird selten zu Verhalten'),
 ('The most common training methods show minimal effects on measurable behavior (Albarracín et al., 2024).',
  'Die gängigsten Trainingsformate verändern messbares Verhalten kaum (Albarracín et al., 2024).'),
 ('Measured by attendance, not impact',
  'Gemessen an Teilnahme, nicht an Wirkung'),
 ('We measure attendance, satisfaction and launches. Rarely what people do differently.',
  'Gemessen werden Teilnahmequoten, Zufriedenheit und Launches. Was Menschen danach anders machen, kaum.'),
 ('Move AI in HR and L&amp;D forward, strategically.',
  'KI in HR und L&amp;D strategisch voranbringen.'),
 ('In the founding cohort from March 2027 you build your AI strategy for people and learning and take one of your own use cases all the way into everyday work. To get started, download our canvas for free.',
  'In der Founding Cohort ab März 2027 entwickelst du deine KI-Strategie für People &amp; Learning und bringst einen eigenen Use Case bis in den Arbeitsalltag. Zum Einstieg gibt es unseren Canvas kostenlos.'),
 ('Go to the Academy',
  'Zur Academy'),
 ('>Rooted in science<',
  '>Wissenschaftlich fundiert<'),
 ('My work is grounded in research, and I do research myself, for example on positive nudging.',
  'Ich arbeite wissenschaftlich fundiert und forsche selbst, zum Beispiel zu Positive Nudging.'),
 ('Research and publications',
  'Forschung und Publikationen'),
 ('Coaching that turns intent into behavior',
  'Coaching, das aus Vorsätzen Verhalten macht'),
 ('For leaders and leadership teams in change, and for the HR and L&amp;D teams who develop them.',
  'Für Führungskräfte und Führungsteams in Veränderung. Und für die HR- und L&amp;D-Teams, die sie entwickeln.'),
 ('<h3>Individual coaching</h3>',
  '<h3>Einzelcoaching</h3>'),
 ('For leaders who want to take their team and their company into the future, drive transformation and are ready to start with themselves. I take on a coaching when the chemistry is right: when I believe I can really help and we are a good match.',
  'Für Führungskräfte, die ihr Team und ihr Unternehmen in die Zukunft führen wollen, Transformation vorantreiben und bereit sind, bei sich selbst anzufangen. Ich übernehme ein Coaching, wenn die Chemie stimmt: wenn ich überzeugt bin, wirklich helfen zu können, und wir gut zusammenpassen.'),
 ('For leaders and executives',
  'Für Führungskräfte und Executives'),
 ('<h3>Team coaching</h3>',
  '<h3>Teamcoaching</h3>'),
 ('For executive and leadership teams who need to reinvent themselves and their organization. Together we clarify roles, make decisions and build the base to lead the transformation as a team.',
  'Für Geschäftsleitungen und Führungsteams, die sich und ihre Organisation neu finden müssen. Gemeinsam klären wir Rollen, treffen Entscheidungen und schaffen die Basis, um die Transformation als Team zu führen.'),
 ('For leadership teams and teams in change',
  'Für Führungsteams und Teams in Veränderung'),
 ('<h3>Leadership development</h3>',
  '<h3>Führungskräfteentwicklung</h3>'),
 ("Development that doesn't happen in the training room but shows up in everyday leadership. With peer coaching on real cases, practical tools and AI support between sessions. We measure what leaders do differently, not how they felt about a session.",
  'Entwicklung, die nicht im Seminarraum stattfindet, sondern im Führungsalltag ankommt. Mit Peer Coaching an echten Fällen, praktischen Tools und KI-Begleitung zwischen den Terminen. Gemessen wird, was Führungskräfte anders machen, nicht wie ihnen die Session gefallen hat.'),
 ('For HR and L&amp;D teams',
  'Für HR- und L&amp;D-Teams'),
 ('>My approach<',
  '>Mein Ansatz<'),
 ('Behavior change, made simple.',
  'Verhaltensänderung, einfach gemacht.'),
 ('Insight in a session is only the start. I design the environment, the content and the methods around it, so the new behavior becomes the easy one.',
  'Die Einsicht im Coaching ist nur der Anfang. Ich gestalte das Umfeld, die Inhalte und die Methoden drumherum. So wird das neue Verhalten zur einfachen Wahl.'),
 ('<strong>Insight</strong><span class="muted">in the session</span>',
  '<strong>Einsicht</strong><span class="muted">in der Session</span>'),
 ('<span class="muted">environment, content, methods</span>',
  '<span class="muted">Umfeld, Inhalte, Methoden</span>'),
 ('<strong>Behavior</strong><span class="muted">that lasts</span>',
  '<strong>Verhalten</strong><span class="muted">das bleibt</span>'),
 ('Rooted in behavioral science and my own research',
  'Fundiert in Verhaltenswissenschaft und eigener Forschung'),
 ('On stage at leadership and company events',
  'Auf der Bühne bei Führungs- und Unternehmensevents'),
 ('alt="Jule Deges moderating a summit"',
  'alt="Jule Deges moderiert einen Summit"'),
 ('alt="Jule Deges speaking to a large audience"',
  'alt="Jule Deges spricht vor großem Publikum"'),
 ('alt="Jule Deges on a panel"',
  'alt="Jule Deges auf einem Panel"'),
 ('alt="Jule Deges facilitating a leadership session"',
  'alt="Jule Deges leitet eine Führungssession"'),
 ("A psychologist's eye for the room.",
  'Mit dem Gespür einer Psychologin für den Raum.'),
 ("I don't just moderate, I bring expertise and content too. That way an event is more than a nice day everyone goes home from: it becomes the start of momentum that really changes behavior.",
  'Ich moderiere nicht nur, ich bringe auch Expertise und Inhalte mit. So wird ein Event mehr als ein netter Tag, von dem alle wieder nach Hause gehen: Es wird zum Start für Momentum, das Verhalten wirklich verändert.'),
 ('Behavioral science at work: why insight rarely changes behavior, and what does',
  'Verhaltenswissenschaft im Job: Warum Einsicht selten Verhalten ändert und was stattdessen wirkt'),
 ('The future of HR and L&amp;D in the age of AI',
  'Die Zukunft von HR und L&amp;D in Zeiten von KI'),
 ('The future of learning at work',
  'Die Zukunft des Lernens im Job'),
 ('AI your people actually use.',
  'KI, die deine Leute wirklich nutzen.'),
 ('Jobs are changing through AI, HR included. Up- and reskilling is becoming the core task of HR and L&amp;D. At the same time, many AI tools get launched with a bang and then barely used. I help you set up AI in HR and L&amp;D strategically: with the use cases that matter and agents people actually want to talk to.',
  'Jobs verändern sich durch KI, auch in HR. Up- und Reskilling wird zur Kernaufgabe von HR und L&amp;D. Gleichzeitig werden viele KI-Lösungen groß gelauncht und dann kaum genutzt. Ich helfe dir, KI in HR und L&amp;D strategisch aufzusetzen: mit den Use Cases, die zählen, und Agenten, mit denen Menschen gern sprechen.'),
 ('For HR, L&amp;D and People &amp; Culture leads',
  'Für HR-, L&amp;D- und People-&amp;-Culture-Leads'),
 ('Sparring for executive teams: how AI changes roles, processes, skills and collaboration, and what that means for your organization.',
  'Sparring für Geschäftsleitungen: Wie verändern sich Rollen, Prozesse, Skills und Zusammenarbeit durch KI, und was heißt das für eure Organisation?'),
 ('For senior executives and division heads',
  'Für Geschäftsführung und Bereichsleitungen'),
 ('The AI Coaching &amp; Learning Canvas',
  'Der AI Coaching &amp; Learning Canvas'),
 ('From use case to a companion that holds good conversations. A clear use case in 60 to 90 minutes, with a guide.',
  'Vom Use Case zum Companion, der gute Gespräche führt. In 60 bis 90 Minuten zu einem klaren Use Case, mit Leitfaden.'),
 ('Your first MVP in two weeks',
  'In zwei Wochen zum ersten MVP'),
 ('Download the canvas for free',
  'Canvas kostenlos herunterladen'),
 ('Register your interest',
  'Interesse vormerken'),
 ('>My position<',
  '>Meine Haltung<'),
 ('Launches are easy. Adoption is hard. Design for the second.',
  'Launchen ist leicht. Nutzung braucht Design.'),
 ("Hi, I'm Jule.",
  'Hallo, ich bin Jule.'),
 ("I'm an organizational psychologist, and one question drives me: why do companies invest so much in their people, when so little changes in everyday work?",
  'Ich bin Organisationspsychologin, und mich treibt eine Frage an: Warum investieren Unternehmen so viel in ihre Leute, und im Alltag ändert sich so wenig?'),
 ("I've been working on that question for about eleven years. What interests me is development that doesn't stay in the training room but shows up where the work happens. I bring together behavioral science, coaching and AI, with a lot of curiosity and a clear eye on what the business needs.",
  'Seit rund elf Jahren arbeite ich an dieser Frage. Mich interessiert Entwicklung, die nicht im Seminarraum hängen bleibt, sondern dort ankommt, wo gearbeitet wird. Dafür verbinde ich Verhaltenswissenschaft, Coaching und KI, mit viel Neugier und einem klaren Blick auf das, was das Business braucht.'),
 ('alt="Jule Deges speaking on stage"',
  'alt="Jule Deges auf der Bühne"'),
 ('>My story<',
  '>Mein Weg<'),
 ('Eleven years, one question.',
  'Elf Jahre, eine Frage.'),
 ('Aon · Kincentric · Glint/LinkedIn',
  'Aon · Kincentric · Glint/LinkedIn'),
 ('Understanding people',
  'Mitarbeitende verstehen'),
 ('Employee surveys, leadership assessments and engagement analytics for large organizations. That is where I saw it: data is rarely the problem. What happens afterwards is.',
  'Mitarbeiterbefragungen, Leadership Assessments und Engagement-Analysen für große Organisationen. Dort habe ich gesehen: An Daten fehlt es selten. Es fehlt an dem, was danach passiert.'),
 ('CoachHub',
  'CoachHub'),
 ('Scaling coaching',
  'Coaching skalieren'),
 ('As Senior and later Principal Behavioral Scientist I implemented and evaluated large enterprise coaching programs and helped develop AI coaching from the inside.',
  'Als Senior und später Principal Behavioral Scientist habe ich große Enterprise-Coaching-Programme umgesetzt und evaluiert und KI-Coaching von innen mitentwickelt.'),
 ('Since 2024 · independent',
  'Seit 2024 · unabhängig'),
 ('Designing for impact',
  'Wirkung gestalten'),
 ('From Verona I work with companies across the DACH region and internationally: coaching, leadership development, keynotes and AI for HR &amp; L&amp;D. Alongside, I keep researching how learning works in everyday work.',
  'Von Verona aus arbeite ich mit Unternehmen im DACH-Raum und international: Coaching, Führungskräfteentwicklung, Keynotes und KI für HR &amp; L&amp;D. Parallel forsche ich weiter dazu, wie Lernen im Arbeitsalltag gelingt.'),
 ('<span class="mono">Studied</span>',
  '<span class="mono">Studium</span>'),
 ('University of East London (Distinction). BSc Psychology,',
  'University of East London (mit Auszeichnung). BSc Psychologie,'),
 ('<span class="mono">Coaching since</span><span>2018, with leaders and teams in organizations.</span>',
  '<span class="mono">Coaching seit</span><span>2018, mit Führungskräften und Teams in Organisationen.</span>'),
 ('<span class="mono">Works in</span><span>German and English.</span>',
  '<span class="mono">Sprachen</span><span>Deutsch und Englisch.</span>'),
 ('Research &amp; writing',
  'Forschung &amp; Publikationen'),
 ('<h2>Rooted in science.</h2>',
  '<h2>Wissenschaftlich fundiert.</h2>'),
 ('Practice and research feed each other in my work.',
  'Bei mir gehen Praxis und Forschung Hand in Hand.'),
 ('· Book chapter',
  '· Buchkapitel'),
 ('<h3>Ethical decision-making frameworks</h3>',
  '<h3 lang="en">Ethical decision-making frameworks</h3>'),
 ('<h3><a href="https://doi.org/10.1007/s41042-023-00140-3">',
  '<h3 lang="en"><a href="https://doi.org/10.1007/s41042-023-00140-3">'),
 ('>Featured in<',
  '>Bekannt aus<'),
 ('>Legal notice<',
  '>Rechtliches<'),
 ('>Privacy policy<',
  '>Datenschutz<'),
 ('font-size:clamp(36px,4.4vw,60px)">Privacy</h1>',
  'font-size:clamp(36px,4.4vw,60px)">Datenschutzerklärung</h1>'),
 ('<div class="legal" lang="de">',
  '<div class="legal">'),
 ('<span class="mono">Contact</span>',
  '<span class="mono">Kontakt</span>'),
 ('Tell me how I can help.',
  'Erzähl mir, wobei ich helfen kann.'),
 ('Your message could not be sent. Please try again.',
  'Deine Nachricht konnte nicht gesendet werden. Bitte versuch es noch einmal.'),
 ('Thanks! Your message is on its way. I&#39;ll get back to you soon.',
  'Danke! Deine Nachricht ist unterwegs. Ich melde mich bald bei dir.'),
 ('>Work email<',
  '>Geschäftliche E-Mail<'),
 ('What&#39;s on your mind?',
  'Was beschäftigt dich gerade?'),
 ('A change that won&#39;t stick, an event you&#39;re planning, an idea you&#39;d like to test…',
  'Eine Veränderung, die nicht hält, ein Event, das du planst, eine Idee, die du testen willst …'),
 ('</svg>Send</button>',
  '</svg>Senden</button>'),
 ('<input type="hidden" name="locale" value="en">',
  '<input type="hidden" name="locale" value="de">'),
 ("window.LOCALE = 'en';",
  "window.LOCALE = 'de';"),
 ('"Please check this entry and try again."',
  '"Bitte prüfe diese Eingabe und versuch es noch einmal."'),
 ('"This field cannot be left blank."',
  '"Dieses Feld darf nicht leer sein."'),
 ('aria-label="Trusted by"',
  'aria-label="Kund*innen"'),
 ('Trusted by · a selection of clients',
  'Eine Auswahl meiner Kund*innen'),
 ("You invest in your people. Let's make it show in how work gets done.",
  'Was du in Menschen investierst, soll im Arbeitsalltag ankommen.'),
 ('<a href="#privacy">Privacy</a>',
  '<a href="#privacy">Datenschutz</a>'),
 ("'Play video':'Pause video'",
  "'Video abspielen':'Video pausieren'"),
 ('aria-label="Pause video"',
  'aria-label="Video pausieren"'),
 ('Consulting &amp; sparring',
  'Beratung &amp; Sparring'),
 ('No graveyard of AI coaches in 2027.',
  'Kein Friedhof der KI-Coaches in 2027.'),
 ('Wherever you are right now: I help you make sure your AI solutions show up in everyday work.',
  'Egal, wo du gerade stehst: Ich helfe dir, dass deine KI-Lösungen im Arbeitsalltag ankommen.'),
 ('You are just starting',
  'Du startest gerade'),
 ('Start with the right use case',
  'Mit dem richtigen Use Case beginnen'),
 ('You want to understand what is possible and start with the use case your organization really needs, not the next best tool.',
  'Du willst verstehen, was möglich ist, und mit dem Use Case starten, den deine Organisation wirklich braucht, statt mit dem nächstbesten Tool.'),
 ('You are already building',
  'Du baust schon'),
 ('Build it so it gets used',
  'Richtig bauen, damit es genutzt wird'),
 ('You have built your first agents or companions and want them to be used and backed by the business.',
  'Du hast erste Agenten oder Companions gebaut und willst, dass sie genutzt werden und vom Business getragen sind.'),
 ('You lead the organization',
  'Du führst die Organisation'),
 ('Design AI yourself instead of just buying it.',
  'KI selbst gestalten statt nur einkaufen.'),
 ('Build expertise in-house instead of buying it in. In the founding cohort you develop your AI strategy for people and learning and implement a use case from your own organization, whether it is your first agent or your next one.',
  'Expertise intern aufbauen, statt sie einzukaufen. In der Founding Cohort entwickelst du deine KI-Strategie für People &amp; Learning und setzt einen Use Case aus deinem Haus um, ob es dein erster Agent ist oder dein nächster.'),
 ('March 2027 · 8 weeks live online · Applications from 11 January · Limited places',
  'März 2027 · 8 Wochen live online · Bewerbung ab 11. Januar · Begrenzte Plätze'),
 ('<h3>Strategic clarity</h3><p>Which AI topics in HR and learning matter, and in which order you tackle them.</p>',
  '<h3>Strategische Klarheit</h3><p>Welche KI-Themen in HR und Learning zählen und in welcher Reihenfolge du sie angehst.</p>'),
 ('<h3>A tested use case</h3><p>Built and tested with your own target group.</p>',
  '<h3>Ein getesteter Use Case</h3><p>Gebaut und mit deiner eigenen Zielgruppe getestet.</p>'),
 ('<h3>Your role</h3><p>You become the person who moves AI in HR and learning forward in your organization, with a network of peers.</p>',
  '<h3>Deine Rolle</h3><p>Du wirst die Person, die KI in HR und Learning in deiner Organisation voranbringt, mit einem Netzwerk von Peers.</p>'),
 ('>Free starting point<',
  '>Kostenloser Einstieg<'),
 ('The use case that really works for you',
  'Der Use Case, der bei dir wirklich zieht'),
 ("Conversations that don't sound like a chatbot",
  'Gespräche, die nicht nach Chatbot klingen'),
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
<p>Der Button „30 Min. Kennenlernen“ führt zu einer Buchungsseite von Google Kalender. Erst wenn du ihn anklickst, verlässt du diese Website, und Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, verarbeitet die Daten, die du dort eingibst (etwa Name, E-Mail-Adresse und den gewählten Termin). Dabei können Daten an Google LLC in den USA übermittelt werden, die unter dem EU-U.S. Data Privacy Framework zertifiziert ist. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO. Details: Datenschutzerklärung von Google unter policies.google.com/privacy.</p>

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
 'de': ('Einzel- und Teamcoaching anzeigen', 'Keynotes und Moderation anzeigen', 'KI für HR und L&D anzeigen'),
 'en': ('Show Individual and Team Coaching', 'Show Moderation and Speaking', 'Show AI in HR, Learning and Coaching'),
}

def finish(html, lang):
    for k, v in zip(('dotA', 'dotB', 'dotC'), DOTS[lang]):
        html = html.replace('{{%s}}' % k, v)
    html = html.replace('{{LANG}}', lang).replace('{{OGLOCALE}}', 'de_DE' if lang == 'de' else 'en_US')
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
