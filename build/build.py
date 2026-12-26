"""Builds the static site. Run from the repository root:  python3 build/build.py
Set SITE to the final address (e.g. "https://example.gr") once the domain is chosen."""
import os, sys
from html import escape as e
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conditions import CONDITIONS
from endometriosis import ENDOMETRIOSIS
CONDITIONS.insert(1, ENDOMETRIOSIS)
import german
from extra import JOURNEY, SECOND, FAQ, FAQ_H
PRE, LANG, LABEL = ("", "en/", "de/"), ("el", "en", "de"), ("Ελληνικά", "English", "Deutsch")
used = {}
def T(l):
    def t(a, b):
        if l < 2: return (a, b)[l]
        k = b if b in german.UI else max((k for k in german.UI if b.startswith(k)), key=len, default=None)
        assert k, "No German text for: " + b
        assert used.setdefault(k, b) == b, "Ambiguous German key: " + k
        return german.UI[k]
    return t
for c in CONDITIONS:                      # add German as the third entry of every text
    for k, v in german.COND[c["slug"]].items():
        assert type(v) is type(c[k][1]) and (isinstance(v, str) or len(v) == len(c[k][1])), (c["slug"], k)
        c[k] = (*c[k], v)
    assert all(len(c[k]) == 3 for k in ("name","short","route","overview","signs","prevention","diagnosis","treatment","surgery")) and ("followup" not in c or len(c["followup"]) == 3)
SITE = ""
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "Athens Gynecologic Surgery Center"
PHONE, TEL, MAIL = "210 671 0270", "+302106710270", "dbmedicaloffice@gmail.com"
SUB = ("Προηγμένη Πυελική Χειρουργική και Γυναικολογική Ογκολογία", "Advanced Pelvic Surgery and Gynecologic Oncology", german.SUB)
DOC = ("Δημήτριος Μπαλτογιάννης", "Dr. Dimitris Baltogiannis", "Dr. Dimitris Baltogiannis")
NAV = [("surgeon", "Ο χειρουργός", "The Surgeon"), ("conditions", "Παθήσεις και θεραπείες", "Conditions & Treatments"),
       ("approach", "Χειρουργική προσέγγιση", "Surgical Approach"), ("physicians", "Για ιατρούς", "For Physicians"), ("contact", "Επικοινωνία", "Contact")]
ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
card = lambda h, p: f"<div class=\"card\"><h3>{h}</h3><p>{p}</p></div>"
esc = lambda xs: [e(x) for x in xs]

def page(path, l, title, desc, body):
    t = T(l)
    full = PRE[l] + path
    up = "../" * full.count("/")
    home = up + PRE[l] + "index.html"
    top = "" if path == "index.html" else home
    switch = "".join(f'<a lang="{LANG[i]}" hreflang="{LANG[i]}" href="{up + PRE[i] + path}" aria-label="{LABEL[i]}"{" aria-current=true" if i == l else ""}>{("ΕΛ", "EN", "DE")[i]}</a>' for i in range(3))
    extra = {k: f'<a href="{top}#{k}">{d["label"][l]}</a>' for k, d in (("your-surgery", JOURNEY), ("second-opinion", SECOND))}
    links = [f'<a href="{top}#{s}">{e(t(g, en))}</a>' for s, g, en in NAV]
    seo = ""
    if SITE:
        u = lambda p: SITE + "/" + p.replace("index.html", "")
        seo = f'\n<link rel="canonical" href="{u(full)}"><link rel="alternate" hreflang="el" href="{u(path)}"><link rel="alternate" hreflang="en" href="{u("en/" + path)}"><link rel="alternate" hreflang="de" href="{u("de/" + path)}">'
    f = os.path.join(ROOT, full); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="{LANG[l]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{seo}
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header><div class="container"><nav>
<a class="brand" href="{top or "#top"}">{BRAND}<span>{SUB[l]}</span></a>
<div class="langs">{switch}</div>
<ul>{"".join(f"<li>{x}</li>" for x in links[:3] + [extra["second-opinion"]] + links[3:])}</ul>
</nav></div></header>
{body.replace("@R/", up).replace("@HOME", top)}
<footer><div class="container"><div class="cols">
<div><h4>{BRAND}</h4><p>{SUB[l]}</p></div>
<div><h4>{t("Περιεχόμενα", "Explore")}</h4><p>{"<br>".join(links[:3] + list(extra.values()) + links[3:])}</p></div>
<div><h4>{t("Ιδιωτικό ιατρείο", "Private practice")}</h4><p>{t("Γενική γυναικολογία και μαιευτική:", "General gynecology and obstetrics:")}<br><a href="https://db-gynecology.gr{"/en" if l else ""}" target="_blank" rel="noopener">db-gynecology.gr</a></p></div>
</div><p class="notice">{t("Οι πληροφορίες της ιστοσελίδας έχουν ενημερωτικό χαρακτήρα και δεν αντικαθιστούν την ιατρική εξέταση.", "The information on this website is for general education and does not replace a medical consultation.")} &copy; 2026 {BRAND}.</p></div></footer>
</body>
</html>
''')

for l in (0, 1, 2):
    t = T(l)
    posts = [t("Α΄ Κλινική Γυναικολογικής Ογκολογίας, Νοσοκομείο Υγεία, Αθήνα", "1st Gynecologic Oncology Clinic, Hygeia Hospital, Athens"),
             t("Κλινική Μαιευτικής και Γυναικολογικής Χειρουργικής Epicurus, Ιωάννινα", "Epicurus Obstetrics &amp; Gynecological Surgery Clinic, Ioannina")]
    clist = lambda g: ul(f'<a href="conditions/{c["slug"]}.html">{e(c["name"][l])}</a><small>{e(c["short"][l])}</small>' for c in CONDITIONS if c["group"] == g)
    sec = lambda i, cls, lab, h, lead, body: f'<section id="{i}"{cls and " class=" + cls}><div class="container"><div class="label">{lab}</div><h2>{h}</h2><p class="lead">{lead}</p>{body}</div></section>\n'
    cta = f'''<section class="cta"><div class="container"><h2>{t("Κλείστε ραντεβού", "Book a consultation")}</h2><p>{t("Για πρώτη εκτίμηση, δεύτερη γνώμη ή παραπομπή ασθενούς.", "For a first assessment, a second opinion or a referral.")}</p><a class="btn" href="tel:{TEL}">{t("Καλέστε", "Call")} {PHONE}</a></div></section>'''
    ben, onc = t("Καλοήθεις παθήσεις", "Benign conditions"), t("Γυναικολογική ογκολογία", "Gynecologic oncology")
    body = f'''<div class="hero" id="top"><div class="container"><div>
<div class="eyebrow">{BRAND}</div><h1>{DOC[l]}</h1><div class="role">{SUB[l]}</div>
<p>{t("Λαπαροσκοπική, ρομποτική, ανοιχτή και κολπική χειρουργική. Η σωστή επέμβαση για κάθε ασθενή, με κριτήριο την ένδειξη και ποτέ τη μόδα.", "Laparoscopic, robotic, open and vaginal surgery. The right operation for each patient, chosen by clinical indication and never by trend.")}</p>
{ul(posts + [t("Τέως Επιμελητής Α΄, Klinikum Aschaffenburg, Γερμανία", "Former senior consultant (Oberarzt), Klinikum Aschaffenburg, Germany")])}
<div class="actions"><a class="btn" href="#contact">{t("Κλείστε ραντεβού", "Book a Consultation")}</a><a class="btn outline" href="#physicians">{t("Παραπομπή ασθενούς", "Refer a Patient")}</a></div></div>
<div class="portrait"><div class="photo"><!-- Save the portrait as images/dr-baltogiannis.jpg --><img src="@R/images/dr-baltogiannis.jpg" alt="{DOC[l]}" onerror="this.remove()"></div></div></div></div>
'''
    body += sec("philosophy", "", t("Η φιλοσοφία μας", "Our Philosophy"), t("Χειρουργική με επίκεντρο την ασθενή. Κάθε περίπτωση είναι μοναδική.", "Patient-centered surgery. Every case is unique."),
      t("Περίπου το 90% των γυναικολογικών επεμβάσεων μπορεί να γίνει με ελάχιστα επεμβατικό τρόπο. Οι υπόλοιπες, κυρίως σύνθετες παθήσεις της πυέλου και ορισμένοι γυναικολογικοί καρκίνοι, μπορεί να χρειάζονται πραγματικά ανοιχτό χειρουργείο. Δεν ευνοούμε μία τεχνική έναντι άλλης. Επιλέγουμε αυτή που δίνει σε κάθε ασθενή την ασφαλέστερη επέμβαση και το καλύτερο αποτέλεσμα.", "Around 90% of gynecologic operations are suited to a minimally invasive approach. The remaining cases, mainly complex pelvic disease and some gynecologic cancers, may truly need open surgery. We do not favor one technique over another. We choose the approach that gives each patient the safest operation and the best outcome."),
      '<div class="grid">' + card(t("Επιλογή με βάση την ένδειξη", "Indication-driven choice"), t("Λαπαροσκοπική, ρομποτική, ανοιχτή ή κολπική: κάθε τεχνική έχει τη θέση της. Αποφασίζουν η διάγνωση, η ανατομία και η ασθενής.", "Laparoscopic, robotic, open or vaginal: each technique has its place. The decision follows the diagnosis, the anatomy and the patient."))
      + card(t("Ογκολογική και χειρουργική ασφάλεια", "Oncologic and operative safety"), t("Η θεραπεία ακολουθεί τις ισχύουσες διεθνείς οδηγίες, με σταθερές προτεραιότητες την ογκολογική ριζικότητα και την ασφάλεια.", "Treatment follows current international guidelines, with oncologic radicality and surgical safety as fixed priorities."))
      + card(t("Σύντομη νοσηλεία", "Short hospital stay"), t("Προσεκτικός σχεδιασμός, ακριβής τεχνική και σύγχρονη περιεγχειρητική φροντίδα βοηθούν στη γρηγορότερη ανάρρωση.", "Careful planning, precise technique and modern perioperative care support a faster recovery and less time in hospital."))
      + card(t("Προσαρμοσμένη στην ασθενή", "Tailored to the patient"), t("Η ηλικία, η επιθυμία εγκυμοσύνης, τα προηγούμενα χειρουργεία και οι προσωπικές προτεραιότητες διαμορφώνουν το σχέδιο.", "Age, plans for fertility, previous surgery and personal priorities all shape the plan.")) + "</div>")
    body += sec("surgeon", "alt", t("Ο χειρουργός", "Meet the Surgeon"), DOC[l] + ", MD, MHBA",
      t("Χειρουργός γυναικολόγος με πλήρη εκπαίδευση στη Γερμανία και συστηματική ενασχόληση με την προηγμένη πυελική και ογκολογική χειρουργική, με έμπειρη ομάδα σε κάθε νοσοκομείο όπου χειρουργεί.", "A gynecologic surgeon with full specialty training in Germany who performs advanced pelvic and oncologic operations regularly, with an experienced team at every hospital where he operates."),
      f'''<div class="two"><div class="card"><h3>{t("Κλινικές και εκπαίδευση", "Clinics and training")}</h3>{ul(posts + [
       t("Klinikum Aschaffenburg, Γερμανία, 2010–2019: ειδικευόμενος και στη συνέχεια Επιμελητής Α΄ (Oberarzt), στην ομάδα του Καθ. Δρ. A. T. Teichmann", "Klinikum Aschaffenburg, Germany, 2010–2019: resident, then senior consultant (Oberarzt), in the team of Prof. Dr. A. T. Teichmann"),
       t("Τίτλος ειδικότητας Μαιευτικής και Γυναικολογίας, Ιατρικός Σύλλογος Βαυαρίας", "Board certification in Obstetrics and Gynecology, Bavarian Medical Association"),
       t("Λαπαροσκοπική χειρουργική, MIC Zentrum, Γκίσεν", "Laparoscopic surgery, MIC Zentrum, Giessen"),
       t("Ρομποτική χειρουργική, STAN Institute, Université de Lorraine", "Robotic surgery, STAN Institute, Université de Lorraine"),
       t("Ιατρική Σχολή, Πανεπιστήμιο Αθηνών", "Medical School, University of Athens"), t("MHBA, Frankfurt School of Finance &amp; Management", "MHBA, Frankfurt School of Finance &amp; Management")])}</div>
<div class="card"><h3>{t("Τι χαρακτηρίζει τη δουλειά μας", "What defines our work")}</h3>{ul([
       t("Και οι τέσσερις χειρουργικές προσεγγίσεις από τον ίδιο χειρουργό", "All four surgical approaches offered by the same surgeon"),
       t("Καλοήθεις και ογκολογικές επεμβάσεις πυέλου σε τακτική βάση, όλο τον χρόνο", "Benign and oncologic pelvic surgery performed regularly, year-round"),
       t("Χαρτογράφηση λεμφαδένα φρουρού με ICG στον καρκίνο ενδομητρίου και τραχήλου", "Sentinel lymph node mapping with ICG in endometrial and cervical cancer"),
       t("Έμπειρη ομάδα σε κάθε νοσοκομείο", "An experienced team at each operating site"),
       t("Συμμετοχή σε διεθνείς κλινικές μελέτες, ομιλίες σε συνέδρια και δημοσιεύσεις", "International clinical trials, conference lectures and publications"),
       t("Ιδιωτικό ιατρείο: ", "Private practice: ") + f'<a href="https://db-gynecology.gr{"/en" if l else ""}" target="_blank" rel="noopener">db-gynecology.gr</a>'])}</div></div>
<div class="stats"><div class="stat"><b>~90%</b><span>{t("των περιπτώσεων κατάλληλες για ελάχιστα επεμβατική χειρουργική", "of cases suited to minimally invasive surgery")}</span></div><div class="stat"><b>4</b><span>{t("χειρουργικές προσεγγίσεις, με βάση την ένδειξη", "surgical approaches, chosen by indication")}</span></div><div class="stat"><b>3</b><span>{t("πόλεις στην Ελλάδα όπου χειρουργεί", "operating locations across Greece")}</span></div></div>''')
    body += sec("conditions", "", t("Παθήσεις και θεραπείες", "Conditions &amp; Treatments"), t("Τι αντιμετωπίζουμε", "What we treat"),
      t("Επιλέξτε μια πάθηση για την πρόληψη, τη διάγνωση και τη θεραπεία της.", "Choose a condition to read about its prevention, diagnosis and treatment."),
      f'''<div class="two"><div class="card"><span class="tag benign">{ben}</span><h3>{t("Καλοήθης γυναικολογική χειρουργική", "Benign gynecologic surgery")}</h3>{clist("benign")}</div><div class="card"><span class="tag onc">{onc}</span><h3>{t("Καρκίνος και προκαρκινικές παθήσεις", "Cancer and precancerous disease")}</h3>{clist("onc")}</div></div>
<div class="guidelines">{t("Λαμβάνουμε υπόψη τις οδηγίες των <strong>NCCN</strong>, <strong>ESGO</strong> και της γερμανικής <strong>AGO</strong> για την ογκολογία, και των <strong>ASRM</strong> και <strong>World Endometriosis Society</strong> για την ενδομητρίωση.", "We take into account the guidelines of the <strong>NCCN</strong>, <strong>ESGO</strong> and the German <strong>AGO</strong> for oncology, and of the <strong>ASRM</strong> and <strong>World Endometriosis Society</strong> for endometriosis.")}</div>''')
    body += sec("approach", "alt", t("Χειρουργική προσέγγιση", "Surgical Approach"), t("Τέσσερις τεχνικές. Μία αρχή: η σωστή για εσάς.", "Four techniques. One principle: the right one for you."),
      t("Κάθε προσέγγιση έχει σαφείς ενδείξεις. Επειδή προσφέρουμε και τις τέσσερις, η πρόταση δεν περιορίζεται από το τι μπορεί να κάνει ο χειρουργός.", "Each approach has clear indications. Offering all four means the recommendation is never limited by what the surgeon can do."),
      '<div class="grid">' + card(t("Λαπαροσκοπική", "Laparoscopic surgery"), t("Μικρές τομές, λιγότερος πόνος και γρήγορη επιστροφή στην καθημερινότητα. Κατάλληλη για τις περισσότερες γυναικολογικές επεμβάσεις.", "Small incisions, less pain and a quick return to daily life. Suitable for the large majority of gynecologic operations."))
      + card(t("Ρομποτική", "Robotic surgery"), t("Μεγαλύτερη ακρίβεια και καλύτερη εικόνα σε επιλεγμένες σύνθετες επεμβάσεις, με τα οφέλη της ελάχιστα επεμβατικής χειρουργικής.", "Enhanced precision and visualization for selected complex procedures, with the benefits of a minimally invasive approach."))
      + card(t("Ανοιχτή", "Open surgery"), t("Η ενδεδειγμένη επιλογή σε ορισμένες ογκολογικές και σύνθετες περιπτώσεις, όπου προέχει η πλήρης αφαίρεση της νόσου.", "The right option in certain oncologic and complex cases, where complete removal of disease is the priority."))
      + card(t("Κολπική", "Vaginal surgery"), t("Χωρίς τομές στην κοιλιά. Πολύ καλή επιλογή για την πρόπτωση και για επιλεγμένες υστερεκτομές.", "No abdominal incisions. An excellent option for prolapse repair and selected hysterectomies.")) + "</div>"
      + f'<div class="card feature"><img src="@R/images/robotic-surgery.jpg" width="1100" height="825" loading="lazy" alt="{t("Ο Δημήτριος Μπαλτογιάννης στην κονσόλα ρομποτικής χειρουργικής", "Dr. Dimitris Baltogiannis at the robotic surgery console")}"><div><h3>{t("Εκπαίδευση στη ρομποτική χειρουργική", "Trained in robotic surgery")}</h3><p>{t("Ο Δημήτριος Μπαλτογιάννης εκπαιδεύτηκε στη ρομποτική χειρουργική στο STAN Institute του Université de Lorraine, στη Γαλλία. Η ρομποτική προτείνεται όταν προσφέρει ουσιαστικό όφελος στη συγκεκριμένη ασθενή.", "Dr. Baltogiannis trained in robotic surgery at the STAN Institute of the Université de Lorraine in France. We recommend the robotic approach when it offers a real benefit to the individual patient.")}</p></div></div>')
    J, S = JOURNEY, SECOND
    body += sec("your-surgery", "", J["label"][l], J["h"][l], J["lead"][l], '<ol class="steps">' + "".join(f"<li><h3>{h[l]}</h3><p>{p[l]}</p></li>" for h, p in J["steps"]) + f'</ol><div class="guidelines warn">{J["warn"][l]}</div>')
    body += sec("second-opinion", "alt", S["label"][l], S["h"][l], S["lead"][l], '<div class="grid">' + "".join(f'<div class="card"><h3>{h[l]}</h3>{ul(x[l] for x in xs)}</div>' for h, xs in S["cards"]) + f'</div><div class="guidelines">{S["note"][l]}</div><p style="margin-top:32px"><a class="btn" href="#contact">{S["btn"][l]}</a></p>')
    body += sec("physicians", "", t("Για ιατρούς", "For Physicians"), t("Χειρουργικός συνεργάτης για τις ασθενείς σας", "A surgical partner for your patients"),
      t("Όταν παραπέμπετε μια ασθενή για χειρουργείο, παραμένει δική σας ασθενής. Λειτουργούμε ως προέκταση της φροντίδας σας και όχι ως υποκατάστατό της.", "When you refer a patient for surgery, she remains your patient. We work as an extension of your care, not as a replacement for it."),
      '<div class="grid">' + card(t("Η σχέση σας προστατεύεται", "Your relationship is protected"), t("Κάνουμε την επέμβαση και η ασθενής επιστρέφει σε εσάς για τη γυναικολογική της παρακολούθηση.", "We perform the operation and return the patient to you for her ongoing gynecologic care and follow-up."))
      + card(t("Πλήρης ενημέρωση", "Clear communication"), t("Λαμβάνετε το χειρουργικό πλάνο, το πρακτικό χειρουργείου, την ιστολογική έκθεση και τις οδηγίες παρακολούθησης.", "You receive the surgical plan, the operative report, the histology and our follow-up recommendations."))
      + card(t("Κοινές αποφάσεις", "Shared decisions"), t("Γνωρίζετε την ασθενή σας καλύτερα. Η γνώμη σας πριν από το χειρουργείο είναι ευπρόσδεκτη, όπως και η συμμετοχή σας στη φροντίδα της.", "You know your patient best. We welcome your input before surgery and you are welcome to take part in her care."))
      + f'</div><p style="margin-top:32px"><a class="btn" href="#contact">{t("Παραπομπή ασθενούς", "Refer a Patient")}</a></p>')
    body += sec("contact", "alt", t("Επικοινωνία", "Contact"), t("Η έδρα μας", "Our base"),
      t("Τα ραντεβού γίνονται στο Νέο Ψυχικό, στην Αθήνα.", "Consultations take place in Neo Psychiko, Athens."),
      '<div class="two">' + card(t("Αθήνα", "Athens"), t("Λεωφ. Κηφισίας 340<br>Νέο Ψυχικό, Αθήνα", "340 Kifisias Ave<br>Neo Psychiko, Athens") + f'<br><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{MAIL}">{MAIL}</a>')
      + card(t("Ραντεβού και παραπομπές", "Appointments and referrals"), t("Με τηλέφωνο ή email. Φέρτε προηγούμενες εξετάσεις, απεικονίσεις και ιστολογικές. Συνάδελφοι: παρακαλούμε μην στέλνετε προσωπικά δεδομένα ασθενών με απλό email.", "By phone or email. Please bring earlier test results, imaging and histology. Colleagues: please do not send identifiable patient data by ordinary email.")) + "</div>")
    page("index.html", l, f"{BRAND} | {SUB[l]}", t("Δημήτριος Μπαλτογιάννης: λαπαροσκοπική, ρομποτική, ανοιχτή και κολπική γυναικολογική χειρουργική με βάση την ένδειξη. Αθήνα, Ιωάννινα, Χίος.", "Dr. Dimitris Baltogiannis: laparoscopic, robotic, open and vaginal gynecologic surgery chosen by clinical indication. Athens, Ioannina and Chios."), body + cta)

    for c in CONDITIONS:
        g = lambda k: c[k][l]
        box = lambda h, k: f'<div class="card"><h2>{h}</h2>{ul(esc(g(k)))}</div>'
        onco = c["group"] == "onc"
        faq = f'<div class="card faq"><h2>{FAQ_H[l]}</h2>' + "".join(f"<details><summary>{e(q[l])}</summary><p>{e(a[l])}</p></details>" for q, a in FAQ[c["slug"]]) + "</div>"
        refs = (f'<div class="guidelines"><strong>{t("Κατευθυντήριες οδηγίες", "Guidelines")}</strong>' + (f' {t("Λαμβάνονται επίσης υπόψη οι οδηγίες NCCN και AGO.", "NCCN and AGO guidelines are also taken into account.")}' if onco else "") + (ul(esc(c["refs"])) if c["refs"] else "") + "</div>") if onco or c["refs"] else ""
        page(f'conditions/{c["slug"]}.html', l, f'{g("name")} | {BRAND}', g("short"), f'''<div class="hero sub"><div class="container"><p class="crumb"><a href="@HOME#conditions">{t("Παθήσεις και θεραπείες", "Conditions &amp; Treatments")}</a></p><div class="eyebrow">{onc if onco else ben}</div><h1>{e(g("name"))}</h1><p>{e(g("short"))}</p></div></div>
<section class="alt"><div class="container detail"><div class="card"><h2>{t("Τι είναι", "Overview")}</h2><p>{e(g("overview"))}</p></div>
<div class="two">{box(t("Συμπτώματα", "Symptoms"), "signs")}{box(t("Πρόληψη", "Prevention"), "prevention")}</div>
<div class="two">{box(t("Διάγνωση", "Diagnosis"), "diagnosis")}{box(t("Θεραπεία", "Treatment"), "treatment")}</div>
{box(t("Παρακολούθηση", "Follow-up"), "followup") if "followup" in c else ""}
<div class="card"><h2>{t("Η χειρουργική μας προσέγγιση", "Our surgical approach")}</h2><p><strong>{e(g("route"))}</strong></p><p>{e(g("surgery"))}</p></div>{faq}{refs}</div></section>{cta}''')
assert set(german.UI) == set(used), set(german.UI) - set(used)
print("built")
