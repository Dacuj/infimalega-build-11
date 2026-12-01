"""Bilingual notices based on the policy on the original Infimalega site."""

from html import escape
from os import environ

GITHUB_PRIVACY = "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection"
SITES_PRIVACY = "https://openai.com/policies/chatgpt-sites-terms/#3-privacy"
SITES_DPA = "https://openai.com/policies/chatgpt-sites-data-processing-addendum/"
GMAIL_PRIVACY = "https://policies.google.com/privacy"
GOOGLE_TRANSFERS = "https://policies.google.com/privacy/frameworks"
META_PRIVACY = "https://www.facebook.com/privacy/policy/"
GARANTE_COMPLAINT = "https://www.garanteprivacy.it/diritti/come-agire-per-tutelare-i-tuoi-dati-personali/reclamo"


def policy_pages(operator, location, email, navigation):
    host = environ.get("INFIMALEGA_POLICY_HOST", "github")
    person = escape(operator)
    city = escape(location)
    address = escape(email)
    contact = f'<a href="mailto:{address}">{address}</a>'
    hosting_en = {
        "local": "This preview runs on the machine that starts it.",
        "github": f'GitHub Pages hosts the website and retains visitor IP addresses for security. ChatGPT Sites provides updated content and media and processes the data needed to deliver and secure that service. See the <a href="{GITHUB_PRIVACY}">GitHub hosting notice</a> and <a href="{SITES_PRIVACY}">ChatGPT Sites privacy terms</a>.',
        "sites": f'OpenAI hosts this copy on ChatGPT Sites and processes the data it needs to deliver, maintain and secure the site. Its sign-in service controls access to the site. International processing by OpenAI is covered by the <a href="{SITES_DPA}">ChatGPT Sites Data Processing Addendum</a>, which sets out the applicable safeguards. See the <a href="{SITES_PRIVACY}">ChatGPT Sites privacy terms</a>.',
    }[host]
    hosting_it = {
        "local": "L’anteprima è servita dal computer su cui viene avviata.",
        "github": f'Il sito è ospitato su GitHub Pages, che conserva gli indirizzi IP dei visitatori per ragioni di sicurezza. ChatGPT Sites fornisce i contenuti e i media aggiornati e tratta i dati necessari per erogare e proteggere il servizio. Consulta <a href="{GITHUB_PRIVACY}">l’informativa di GitHub Pages</a> e le <a href="{SITES_PRIVACY}">condizioni privacy di ChatGPT Sites</a>.',
        "sites": f'OpenAI ospita questa copia su ChatGPT Sites e tratta i dati necessari per erogare, mantenere e proteggere il sito. Il suo servizio di autenticazione gestisce l’accesso. I trattamenti internazionali di OpenAI sono disciplinati dal <a href="{SITES_DPA}">Data Processing Addendum di ChatGPT Sites</a>, che descrive le garanzie applicabili. Consulta le <a href="{SITES_PRIVACY}">condizioni privacy di ChatGPT Sites</a>.',
    }[host]
    admin_en = (
        "The dashboard is reserved for authorised editors. After sign-in the dashboard keeps a session token in memory until the page closes or an editor signs out. The session expires after eight hours. We use password verification and count failed attempts to protect access. Expired sessions and old attempt counters are cleared during subsequent sign-in activity. The legal basis is our legitimate interest in securing the dashboard."
        if host == "github" else
        "The dashboard is reserved for authorised editors. A technical session cookie keeps the editor signed in to the admin API. It expires after eight hours and is removed on sign-out. The app stores a password verification value and counts failed attempts to protect access. Expired session records and old attempt counters are cleared during subsequent sign-in activity. The legal basis is our legitimate interest in securing the dashboard."
    )
    admin_it = (
        "La dashboard è riservata alle persone autorizzate. Dopo l’accesso la pagina conserva in memoria un token di sessione fino alla chiusura o all’uscita. La sessione scade dopo otto ore. Per proteggere l’accesso verifichiamo la password e contiamo i tentativi falliti. Le sessioni scadute e i contatori obsoleti vengono rimossi durante gli accessi successivi. La base giuridica è il legittimo interesse a proteggere la dashboard."
        if host == "github" else
        "La dashboard è riservata alle persone autorizzate. Un cookie tecnico di sessione mantiene l’accesso all’API amministrativa. Scade dopo otto ore e viene rimosso all’uscita. L’app conserva un valore di verifica della password e conta i tentativi falliti per proteggere l’accesso. I dati delle sessioni scadute e i contatori obsoleti vengono rimossi durante gli accessi successivi. La base giuridica è il legittimo interesse a proteggere la dashboard."
    )

    privacy = {
        "en": [
            ("controller", "Data controller", [
                f"{person}, {city}, is the controller for Infimalega. You can contact the controller at {contact}.",
            ]),
            ("contacting", "Enquiries and correspondence", [
                "When you contact Infimalega by email or on Instagram, we receive the contact information available on that channel and the message and attachments you choose to send. We use these details to answer and follow up on your request. The legal basis is our legitimate interest in handling enquiries under Article 6(1)(f) of the GDPR.",
                "Sending us your information is voluntary. A contact address or account is needed to receive a reply. This site has no public registration, checkout, mailing list or visitor profiling.",
            ]),
            ("browsing", "Browsing and security", [
                "Technical request information such as an IP address, requested page and time is used to deliver pages, diagnose errors and keep the service secure. Our legitimate interest in operating a reliable site is the legal basis. The portfolio briefly keeps navigation state in the browser tab for page transitions.",
                hosting_en,
            ]),
            ("admin-access", "Admin access", [admin_en]),
            ("recipients", "Recipients and transfers outside the EEA", [
                f'We use <a href="{GMAIL_PRIVACY}">Google Gmail</a> for correspondence. <a href="{META_PRIVACY}">Meta</a> handles your activity when you use Instagram. Hosting and communications providers process data to provide those services. Data can also be disclosed where required by law or necessary for a legal claim.',
                f'When providers process data outside the European Economic Area, applicable safeguards include adequacy decisions or standard contractual clauses. See <a href="{GOOGLE_TRANSFERS}">Google’s transfer safeguards</a> and the hosting terms above. You can request details or a copy of applicable safeguards from {contact}.',
            ]),
            ("retention", "Retention", [
                "Correspondence is kept while we handle the enquiry and its follow-up, and longer when required by law or needed for a dispute. The use and retention of technical logs depend on the security and troubleshooting need and the applicable hosting arrangements.",
            ]),
            ("rights", "Your rights", [
                f'Under Articles 15–22 of the GDPR, you may ask for access, correction, erasure or restriction of your personal data and object to processing based on legitimate interests. Where applicable, you may request portability or withdraw consent without affecting prior processing. Send requests to {contact}.',
                f'You can also lodge a complaint with a supervisory authority, including the <a href="{GARANTE_COMPLAINT}">Italian Data Protection Authority</a>.',
            ]),
        ],
        "it": [
            ("controller", "Titolare del trattamento", [
                f"{person}, Mariglianella, Italia, è il titolare del trattamento per Infimalega. Puoi contattarlo a {contact}.",
            ]),
            ("contacting", "Richieste e corrispondenza", [
                "Quando contatti Infimalega per email o su Instagram, riceviamo i recapiti disponibili su quel canale, il messaggio e gli eventuali allegati che scegli di inviare. Usiamo questi dati per rispondere alla tua richiesta e seguirne gli sviluppi. La base giuridica è il legittimo interesse alla gestione delle richieste, ai sensi dell’articolo 6, paragrafo 1, lettera f) del GDPR.",
                "Fornire i dati è facoltativo. Per ricevere una risposta serve un recapito o un account su cui ricontattarti. Il sito non prevede registrazione pubblica, acquisti online, newsletter o profilazione dei visitatori.",
            ]),
            ("browsing", "Navigazione e sicurezza", [
                "I dati tecnici della richiesta, come indirizzo IP, pagina richiesta e orario, servono a mostrare le pagine, individuare errori e proteggere il servizio. La base giuridica è il nostro legittimo interesse al funzionamento sicuro del sito. Il portfolio conserva brevemente nella scheda del browser lo stato necessario alle transizioni tra le pagine.",
                hosting_it,
            ]),
            ("admin-access", "Accesso amministrativo", [admin_it]),
            ("recipients", "Destinatari e trasferimenti fuori dallo SEE", [
                f'Per la corrispondenza usiamo <a href="{GMAIL_PRIVACY}">Google Gmail</a>. <a href="{META_PRIVACY}">Meta</a> gestisce l’attività svolta su Instagram. I fornitori di hosting e comunicazione trattano i dati per erogare i rispettivi servizi. I dati possono anche essere comunicati quando richiesto dalla legge o necessario per una controversia.',
                f'Quando un fornitore tratta dati fuori dallo Spazio economico europeo, le garanzie applicabili possono includere decisioni di adeguatezza o clausole contrattuali standard. Consulta <a href="{GOOGLE_TRANSFERS}">le garanzie di Google</a> e le condizioni del fornitore di hosting indicate sopra. Puoi chiedere dettagli o una copia delle garanzie applicabili scrivendo a {contact}.',
            ]),
            ("retention", "Conservazione", [
                "Conserviamo la corrispondenza per il tempo necessario a gestire la richiesta e il seguito. Possiamo conservarla più a lungo quando lo richiede la legge o per gestire una controversia. L’uso e la conservazione dei log tecnici dipendono dalle esigenze di sicurezza e diagnosi e dalle condizioni del fornitore di hosting.",
            ]),
            ("rights", "I tuoi diritti", [
                f'Ai sensi degli articoli 15–22 del GDPR puoi chiedere accesso, rettifica, cancellazione e limitazione del trattamento, e opporti al trattamento fondato sul legittimo interesse. Nei casi previsti puoi chiedere la portabilità o revocare il consenso senza pregiudicare il trattamento precedente. Per esercitare i diritti, scrivi a {contact}.',
                f'Puoi anche proporre reclamo a un’autorità di controllo, tra cui il <a href="{GARANTE_COMPLAINT}">Garante per la protezione dei dati personali</a>.',
            ]),
        ],
    }
    legal = {
        "en": [
            ("operator", "Site operator", [f'{person} · {city} · {contact}']),
            ("archive", "The archive", [
                "Infimalega is an independent fashion project. The archive documents individual pieces. Available and Archived describe their status in the catalogue. You can ask about a piece through Contact.",
            ]),
            ("content", "Use of site materials", [
                "Rights in photographs, films, graphics and text belong to their respective rights holders. Contact us for permission to reproduce, republish or systematically collect and reuse material, unless applicable law allows the use.",
                f'For a question about rights, credits or published material, write to {contact}.',
            ]),
        ],
        "it": [
            ("operator", "Gestore del sito", [f'{person} · Mariglianella, Italia · {contact}']),
            ("archive", "L’archivio", [
                "Infimalega è un progetto di moda indipendente. L’archivio documenta capi unici. Available e Archived indicano lo stato del capo a catalogo. Per informazioni su un pezzo, puoi scriverci tramite Contact.",
            ]),
            ("content", "Uso dei materiali del sito", [
                "I diritti su fotografie, filmati, grafiche e testi appartengono ai rispettivi titolari. Per riprodurre, ripubblicare o raccogliere sistematicamente e riutilizzare i materiali, chiedi l’autorizzazione, fatti salvi gli usi consentiti dalla legge.",
                f'Per domande su diritti, crediti o materiali pubblicati, scrivi a {contact}.',
            ]),
        ],
    }
    for kind, copies, titles in (
        ("privacy", privacy, {"en": "Privacy policy", "it": "Informativa privacy"}),
        ("legal", legal, {"en": "Legal notice", "it": "Note legali"}),
    ):
        for lang, sections in copies.items():
            suffix = "-it" if lang == "it" else ""
            other_lang = "en" if lang == "it" else "it"
            other_suffix = "-it" if lang == "en" else ""
            alternate = "Italiano" if lang == "en" else "English"
            other_kind = "legal" if kind == "privacy" else "privacy"
            other_title = {
                "en": {"legal": "Legal notice", "privacy": "Privacy policy"},
                "it": {"legal": "Note legali", "privacy": "Informativa privacy"},
            }[lang][other_kind]
            title = titles[lang]
            content = "\n".join(
                f'<section id="{anchor}"><h2>{heading}</h2>' +
                "".join(f"<p>{paragraph}</p>" for paragraph in paragraphs) +
                "</section>" for anchor, heading, paragraphs in sections
            )
            yield f"{kind}{suffix}.html", title, lang, f"""
{navigation}
<main class="policy-content" aria-labelledby="{kind}-title">
  <header>
    <h1 id="{kind}-title">{title}</h1>
    <a class="policy-language" href="{kind}{other_suffix}.html" hreflang="{other_lang}" lang="{other_lang}">{alternate}</a>
  </header>
  {content}
  <footer class="policy-links"><a href="{other_kind}{suffix}.html">{other_title}</a><a href="contatti.html">Contact</a></footer>
</main>"""
