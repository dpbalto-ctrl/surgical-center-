"""Builds the static site. Run from the repository root:  python3 build/build.py
Set SITE to the final address (e.g. "https://example.gr") once the domain is chosen."""
import os, sys
from html import escape as e
sys.path.insert(0, os.path.dirname(__file__))
from conditions import CONDITIONS
from endometriosis import ENDOMETRIOSIS
CONDITIONS.insert(1, ENDOMETRIOSIS)
SITE = ""
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "Athens Gynecologic Surgery Center"
PHONE, TEL, MAIL = "210 671 0270", "+302106710270", "dbmedicaloffice@gmail.com"
SUB = ("Προηγμένη Πυελική Χειρουργική και Γυναικολογική Ογκολογία", "Advanced Pelvic Surgery and Gynecologic Oncology")
DOC = ("Δρ. Δημήτρης Μπαλτογιάννης", "Dr. Dimitris Baltogiannis")
NAV = [("surgeon", "Ο χειρουργός", "The Surgeon"), ("conditions", "Παθήσεις", "Conditions"),
       ("approach", "Χειρουργική προσέγγιση", "Surgical Approach"), ("physicians", "Για ιατρούς", "For Physicians"),
       ("contact", "Επικοινωνία", "Contact")]
ul = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"

def page(path, l, title, desc, body, current=""):
    t = lambda a, b: (a, b)[l]
    full = ("en/" if l else "") + path
    up = "../" * full.count("/")          # to site root
    home = up + ("en/" if l else "")      # to language root
    other = up + ("" if l else "en/") + path
    nav = "".join(f'<a href="{home}{s}.html"{" aria-current=page" if s == current else ""}>{e(t(g, en))}</a>' for s, g, en in NAV)
    seo = ""
    if SITE:
        u = lambda p: SITE + "/" + p.replace("index.html", "")
        seo = (f'<link rel="canonical" href="{u(full)}"><link rel="alternate" hreflang="el" href="{u(path)}">'
               f'<link rel="alternate" hreflang="en" href="{u("en/" + path)}">')
    body = body.replace("@H/", home).replace("@R/", up)
    html = f'''<!DOCTYPE html>
<html lang="{t("el", "en")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {BRAND}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{seo}
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip" href="#main">{t("Μετάβαση στο περιεχόμενο", "Skip to content")}</a>
<header><div class="wrap"><a class="brand" href="{home}index.html">{BRAND}</a>
<button id="menu" aria-expanded="false" aria-controls="nav">{t("Μενού", "Menu")}</button>
<nav id="nav">{nav}<a class="lang" href="{other}" lang="{t("en", "el")}">{t("English", "Ελληνικά")}</a></nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="cols">
<div><h3>{BRAND}</h3><p>{SUB[l]}</p></div>
<div><h3>{t("Επικοινωνία", "Contact")}</h3><p>{t("Λεωφ. Κηφισίας 340, Νέο Ψυχικό, Αθήνα", "340 Kifisias Ave, Neo Psychiko, Athens")}<br><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h3>{t("Ιδιωτικό ιατρείο", "Private practice")}</h3><p>{t("Γενική γυναικολογία και μαιευτική:", "General gynecology and obstetrics:")}<br><a href="https://db-gynecology.gr{t("", "/en")}">db-gynecology.gr</a></p></div>
</div><p class="fine">{t("Οι πληροφορίες έχουν ενημερωτικό χαρακτήρα και δεν αντικαθιστούν την ιατρική εξέταση.", "The information on this website is for general education and does not replace a medical consultation.")} © 2026 {BRAND}</p></div></footer>
<script>const m=document.getElementById("menu"),n=document.getElementById("nav");m.onclick=()=>m.setAttribute("aria-expanded",n.classList.toggle("open"))</script>
</body>
</html>
'''
    f = os.path.join(ROOT, full); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(html)

for l in (0, 1):
    t = lambda a, b: (a, b)[l]
    head = lambda h, p: f'<div class="page"><div class="wrap"><h1>{h}</h1><p>{p}</p></div></div>'
    cta = f'''<section class="navy"><div class="wrap"><h2>{t("Κλείστε ραντεβού", "Book a consultation")}</h2><p class="lead">{t("Για πρώτη εκτίμηση, δεύτερη γνώμη ή παραπομπή ασθενούς.", "For a first assessment, a second opinion or a referral.")}</p><a class="btn" href="tel:{TEL}">{t("Καλέστε", "Call")} {PHONE}</a></div></section>'''
    posts = [t("Α΄ Κλινική Γυναικολογικής Ογκολογίας, Νοσοκομείο Υγεία, Αθήνα", "1st Gynecologic Oncology Clinic, Hygeia Hospital, Athens"),
             t("Κλινική Μαιευτικής και Γυναικολογικής Χειρουργικής Epicurus, Ιωάννινα", "Epicurus Obstetrics & Gynecological Surgery Clinic, Ioannina")]
    approaches = [
     (t("Λαπαροσκοπική", "Laparoscopic"), t("Οι περισσότερες καλοήθεις επεμβάσεις, η ενδομητρίωση και πολλοί καρκίνοι ενδομητρίου.", "Most benign operations, endometriosis and many endometrial cancers."), t("Μικρές τομές, λιγότερος πόνος, γρήγορη επιστροφή στην καθημερινότητα.", "Small incisions, less pain, a quick return to daily life.")),
     (t("Ρομποτική", "Robotic"), t("Επιλεγμένες σύνθετες επεμβάσεις όπου η ακρίβεια σε στενό χώρο βοηθά ουσιαστικά.", "Selected complex procedures where precision in a confined space truly helps."), t("Τρισδιάστατη εικόνα και λεπτοί χειρισμοί, με τα οφέλη της ελάχιστα επεμβατικής χειρουργικής.", "Three-dimensional vision and fine movement, with the benefits of minimally invasive surgery.")),
     (t("Ανοιχτή", "Open"), t("Προχωρημένος καρκίνος ωοθηκών, ριζική υστερεκτομή για καρκίνο τραχήλου, υποψία σαρκώματος, πολύ μεγάλοι όγκοι.", "Advanced ovarian cancer, radical hysterectomy for cervical cancer, suspected sarcoma, very large tumors."), t("Πλήρης πρόσβαση, όταν η ολική αφαίρεση της νόσου είναι η προτεραιότητα.", "Full access when complete removal of disease is the priority.")),
     (t("Κολπική", "Vaginal"), t("Πρόπτωση πυελικών οργάνων και επιλεγμένες υστερεκτομές.", "Pelvic organ prolapse and selected hysterectomies."), t("Καμία τομή στην κοιλιά και ήπια ανάρρωση.", "No abdominal incisions and a gentle recovery."))]
    atable = f'<table><thead><tr><th>{t("Τεχνική", "Technique")}</th><th>{t("Πότε ενδείκνυται", "When it is indicated")}</th><th>{t("Τι προσφέρει", "What it offers")}</th></tr></thead><tbody>' + "".join(f"<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in approaches) + "</tbody></table>"
    clist = lambda g: '<ul class="list">' + "".join(f'<li><a href="@H/conditions/{c["slug"]}.html"><b>{e(c["name"][l])}</b>{e(c["short"][l])}</a></li>' for c in CONDITIONS if c["group"] == g) + "</ul>"
    ben, onc = t("Καλοήθεις παθήσεις", "Benign conditions"), t("Γυναικολογική ογκολογία", "Gynecologic oncology")

    page("index.html", l, SUB[l], t("Λαπαροσκοπική, ρομποτική, ανοιχτή και κολπική γυναικολογική χειρουργική με βάση την ένδειξη. Δρ. Δημήτρης Μπαλτογιάννης, Αθήνα.", "Laparoscopic, robotic, open and vaginal gynecologic surgery chosen by clinical indication. Dr. Dimitris Baltogiannis, Athens."), f'''
<div class="hero"><div class="wrap"><div class="txt"><h1>{t("Η σωστή επέμβαση για κάθε γυναίκα", "The right operation for each woman")}</h1>
<p>{SUB[l]}. {t("Λαπαροσκοπικά, ρομποτικά, ανοιχτά ή κολπικά, με κριτήριο την ένδειξη και όχι τη μόδα.", "Laparoscopic, robotic, open or vaginal, chosen by clinical indication and never by trend.")}</p>
<div class="acts"><a class="btn" href="@H/contact.html">{t("Κλείστε ραντεβού", "Book a consultation")}</a><a class="btn alt" href="@H/physicians.html">{t("Παραπομπή ασθενούς", "Refer a patient")}</a></div></div>
<div class="photo"><img src="@R/images/dr-baltogiannis.jpg" alt="{DOC[l]}" onerror="this.remove()"><div><b>{DOC[l]}</b>{t("Γυναικολόγος χειρουργός, γυναικολογική ογκολογία", "Gynecologic surgeon, gynecologic oncology")}</div></div></div></div>
<section><div class="wrap"><h2>{t("Πρώτα η ένδειξη, μετά η τεχνική", "Indication first, then technique")}</h2>
<p class="lead">{t("Περίπου εννέα στις δέκα γυναικολογικές επεμβάσεις μπορούν να γίνουν με ελάχιστα επεμβατικό τρόπο. Οι υπόλοιπες, κυρίως σύνθετες ή ογκολογικές, μπορεί να χρειάζονται πραγματικά ανοιχτό χειρουργείο. Επιλέγουμε αυτό που δίνει στην ασθενή το ασφαλέστερο αποτέλεσμα.", "About nine in ten gynecologic operations are suited to a minimally invasive approach. The rest, mainly complex or oncologic cases, may truly need open surgery. We choose what gives the patient the safest result.")}</p>
{atable}</div></section>
<section class="tint"><div class="wrap"><h2>{t("Τι αντιμετωπίζουμε", "What we treat")}</h2><div class="cols"><div><h3>{ben}</h3>{clist("benign")}</div><div><h3>{onc}</h3>{clist("onc")}</div></div></div></section>
<section><div class="wrap split"><h2>{t("Χειρουργός με πλήρη εκπαίδευση στη Γερμανία", "A surgeon fully trained in Germany")}</h2><div><p class="lead">{t("Ο Δρ. Μπαλτογιάννης εκπαιδεύτηκε και εργάστηκε στη Γερμανία από το 2010 έως το 2019. Εκτελεί συστηματικά επεμβάσεις πυελικής και ογκολογικής χειρουργικής, με έμπειρη ομάδα σε κάθε νοσοκομείο όπου χειρουργεί.", "Dr. Baltogiannis trained and worked in Germany from 2010 to 2019. He performs pelvic and oncologic surgery regularly, with an experienced team at every hospital where he operates.")}</p>{ul(posts)}<p><a href="@H/surgeon.html">{t("Δείτε το βιογραφικό", "Read the full profile")}</a></p></div></div></section>
<section class="tint"><div class="wrap split"><h2>{t("Για τον ιατρό που παραπέμπει", "For the referring physician")}</h2><div><p class="lead">{t("Η ασθενής σας παραμένει ασθενής σας. Αναλαμβάνουμε το χειρουργείο και σας την επιστρέφουμε με πλήρη ενημέρωση.", "Your patient remains your patient. We take care of the surgery and return her to you with a full report.")}</p><a href="@H/physicians.html">{t("Πώς συνεργαζόμαστε", "How we work together")}</a></div></div></section>{cta}''')

    page("surgeon.html", l, DOC[l], t("Βιογραφικό, εκπαίδευση και χειρουργική εμπειρία του Δρ. Δημήτρη Μπαλτογιάννη.", "Background, training and surgical experience of Dr. Dimitris Baltogiannis."),
     head(DOC[l] + ", MD, MHBA", t("Γυναικολόγος χειρουργός με εξειδίκευση στη γυναικολογική ογκολογία και στη σύνθετη πυελική χειρουργική.", "Gynecologic surgeon focused on gynecologic oncology and complex pelvic surgery.")) + f'''
<section><div class="wrap split"><h2>{t("Κλινικές", "Clinics")}</h2>{ul(posts)}
<h2>{t("Εκπαίδευση", "Training")}</h2>{ul([
 t("Ιατρική Σχολή, Εθνικό και Καποδιστριακό Πανεπιστήμιο Αθηνών", "Medical School, National and Kapodistrian University of Athens"),
 t("Τίτλος ειδικότητας Μαιευτικής και Γυναικολογίας, Ιατρικός Σύλλογος Βαυαρίας, Μόναχο", "Board certification in Obstetrics and Gynecology, Bavarian Medical Association, Munich"),
 t("Λαπαροσκοπική χειρουργική, MIC Zentrum, Γκίσεν, Γερμανία", "Laparoscopic surgery, MIC Zentrum, Giessen, Germany"),
 t("Ρομποτική χειρουργική, STAN Institute, Université de Lorraine, Γαλλία", "Robotic surgery, STAN Institute, Université de Lorraine, France"),
 t("Master in Healthcare Business Administration, Frankfurt School of Finance & Management", "Master in Healthcare Business Administration, Frankfurt School of Finance & Management")])}
<h2>{t("Κλινική εμπειρία", "Clinical experience")}</h2><div><p>{t("Από το 2010 έως το 2019 εργάστηκε στη Μαιευτική και Γυναικολογική Κλινική του Klinikum Aschaffenburg, αρχικά ως ειδικευόμενος και στη συνέχεια ως επιμελητής (Oberarzt), στην ομάδα του Καθ. Δρ. A. T. Teichmann.", "From 2010 to 2019 he worked at the Obstetrics and Gynecology Clinic of Klinikum Aschaffenburg, first as a resident and then as a senior consultant (Oberarzt), in the team of Prof. Dr. A. T. Teichmann.")}</p><br>{ul([
 t("Συστηματική χειρουργική δραστηριότητα σε καλοήθεις και ογκολογικές επεμβάσεις", "Regular surgical activity in benign and oncologic operations"),
 t("Λαπαροσκοπική, ρομποτική, ανοιχτή και κολπική χειρουργική από τον ίδιο χειρουργό", "Laparoscopic, robotic, open and vaginal surgery by the same surgeon"),
 t("Χαρτογράφηση λεμφαδένα φρουρού με ICG στον καρκίνο ενδομητρίου και τραχήλου", "Sentinel lymph node mapping with ICG in endometrial and cervical cancer"),
 t("Συμμετοχή σε διεθνείς κλινικές μελέτες, ομιλίες σε συνέδρια και δημοσιεύσεις", "Participation in international clinical trials, conference lectures and publications")])}</div>
<h2>{t("Ομάδα και νοσοκομεία", "Team and hospitals")}</h2><p>{t("Χειρουργεί στην Αθήνα, στα Ιωάννινα και στη Χίο. Σε κάθε νοσοκομείο συνεργάζεται με σταθερή, έμπειρη ομάδα και με τις ειδικότητες που απαιτεί κάθε περίπτωση.", "He operates in Athens, Ioannina and Chios. At each hospital he works with an experienced team and with the specialties each case requires.")}</p></div></section>{cta}''', "surgeon")

    page("conditions.html", l, t("Παθήσεις και θεραπείες", "Conditions and treatments"), t("Πρόληψη, διάγνωση και θεραπεία καλοήθων και ογκολογικών γυναικολογικών παθήσεων.", "Prevention, diagnosis and treatment of benign and oncologic gynecologic conditions."),
     head(t("Παθήσεις και θεραπείες", "Conditions and treatments"), t("Για κάθε πάθηση: πρόληψη, διάγνωση, θεραπεία και η χειρουργική οδός που συνήθως ενδείκνυται.", "For each condition: prevention, diagnosis, treatment and the surgical route usually indicated.")) + f'<section><div class="wrap cols"><div><h2>{ben}</h2>{clist("benign")}</div><div><h2>{onc}</h2>{clist("onc")}</div></div></section>{cta}', "conditions")

    for c in CONDITIONS:
        g = lambda k: c[k][l]
        fu = f'<h2>{t("Παρακολούθηση", "Follow-up")}</h2>{ul(g("followup"))}' if "followup" in c else ""
        onco = c["group"] == "onc"
        refs = (f'<h2>{t("Κατευθυντήριες οδηγίες", "Guidelines")}</h2><div class="refs">' + (f'<p>{t("Λαμβάνονται επίσης υπόψη οι οδηγίες NCCN και της γερμανικής AGO.", "NCCN and German AGO guidelines are also taken into account.")}</p><br>' if onco else "") + (ul(c["refs"]) if c["refs"] else "") + "</div>") if onco or c["refs"] else ""
        page(f'conditions/{c["slug"]}.html', l, g("name"), g("short"), f'''<div class="page"><div class="wrap"><p class="crumb"><a href="@H/conditions.html">{t("Παθήσεις και θεραπείες", "Conditions and treatments")}</a></p><h1>{e(g("name"))}</h1><p>{e(g("short"))}</p></div></div>
<section><div class="wrap cond"><article><h2>{t("Τι είναι", "Overview")}</h2><p>{e(g("overview"))}</p>
<h2>{t("Συμπτώματα", "Symptoms")}</h2>{ul(g("signs"))}<h2>{t("Πρόληψη", "Prevention")}</h2>{ul(g("prevention"))}
<h2>{t("Διάγνωση", "Diagnosis")}</h2>{ul(g("diagnosis"))}<h2>{t("Θεραπεία", "Treatment")}</h2>{ul(g("treatment"))}{fu}
<div class="box"><h2>{t("Η χειρουργική μας προσέγγιση", "Our surgical approach")}</h2><p>{e(g("surgery"))}</p></div>{refs}</article>
<aside><h3>{t("Συνήθης χειρουργική οδός", "Usual surgical route")}</h3><p>{e(g("route"))}</p><h3>{t("Ραντεβού", "Appointments")}</h3><p><a href="tel:{TEL}">{PHONE}</a></p></aside></div></section>''', "conditions")

    page("approach.html", l, t("Χειρουργική προσέγγιση", "Surgical approach"), t("Πώς επιλέγεται η λαπαροσκοπική, ρομποτική, ανοιχτή ή κολπική χειρουργική.", "How laparoscopic, robotic, open or vaginal surgery is chosen."),
     head(t("Χειρουργική προσέγγιση", "Surgical approach"), t("Τέσσερις τεχνικές και μία αρχή: η σωστή για εσάς. Η πρόταση δεν περιορίζεται από το τι μπορεί να κάνει ο χειρουργός.", "Four techniques and one principle: the right one for you. The recommendation is never limited by what the surgeon can do.")) + f'''<section><div class="wrap">{atable}</div></section>
<section class="tint"><div class="wrap"><h2>{t("Συνήθης οδός ανά πάθηση", "Usual route by condition")}</h2><p class="lead">{t("Η τελική απόφαση είναι πάντα εξατομικευμένη.", "The final decision is always individual.")}</p><table><thead><tr><th>{t("Πάθηση", "Condition")}</th><th>{t("Χειρουργική οδός", "Surgical route")}</th></tr></thead><tbody>{"".join(f'<tr><th><a href="@H/conditions/{c["slug"]}.html">{e(c["name"][l])}</a></th><td>{e(c["route"][l])}</td></tr>' for c in CONDITIONS)}</tbody></table></div></section>
<section><div class="wrap cols">{"".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in [
 (t("Ασφάλεια", "Safety"), t("Ο ογκολογικός στόχος και η χειρουργική ασφάλεια προηγούνται πάντα του μεγέθους της τομής.", "The oncologic goal and operative safety always come before the size of the incision.")),
 (t("Σύντομη νοσηλεία", "Short hospital stay"), t("Προσεκτικός σχεδιασμός, ακριβής τεχνική και σύγχρονη περιεγχειρητική φροντίδα βοηθούν στη γρηγορότερη ανάρρωση.", "Careful planning, precise technique and modern perioperative care support a faster recovery.")),
 (t("Διεθνείς οδηγίες", "International guidelines"), t("Οι αποφάσεις βασίζονται στις ισχύουσες οδηγίες, όπως των NCCN, ESGO και AGO.", "Decisions are based on current guidelines, including those of NCCN, ESGO and AGO.")),
 (t("Εξατομίκευση", "Individual planning"), t("Η ηλικία, η επιθυμία εγκυμοσύνης, τα προηγούμενα χειρουργεία και οι προτεραιότητές σας διαμορφώνουν το σχέδιο.", "Age, plans for pregnancy, previous surgery and your own priorities shape the plan."))])}</div></section>{cta}''', "approach")

    page("physicians.html", l, t("Για ιατρούς", "For physicians"), t("Παραπομπή ασθενών για γυναικολογική και ογκολογική χειρουργική.", "Referring patients for gynecologic and oncologic surgery."),
     head(t("Χειρουργικός συνεργάτης για τις ασθενείς σας", "A surgical partner for your patients"), t("Όταν παραπέμπετε μια ασθενή για χειρουργείο, παραμένει δική σας ασθενής. Λειτουργούμε ως προέκταση της φροντίδας σας.", "When you refer a patient for surgery, she remains your patient. We work as an extension of your care.")) + f'''<section><div class="wrap split">{"".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in [
 (t("Η σχέση σας προστατεύεται", "Your relationship is protected"), t("Μετά το χειρουργείο η ασθενής επιστρέφει σε εσάς για την τακτική γυναικολογική της παρακολούθηση.", "After surgery the patient returns to you for her regular gynecologic care.")),
 (t("Πλήρης ενημέρωση", "Clear communication"), t("Λαμβάνετε το χειρουργικό πλάνο, το πρακτικό χειρουργείου, την ιστολογική έκθεση και τις οδηγίες παρακολούθησης.", "You receive the surgical plan, the operative report, the histology and our follow-up recommendations.")),
 (t("Κοινές αποφάσεις", "Shared decisions"), t("Γνωρίζετε την ασθενή σας καλύτερα. Η γνώμη σας είναι σημαντική πριν από το χειρουργείο.", "You know your patient best. Your view matters before surgery.")),
 (t("Πώς να παραπέμψετε", "How to refer"), t(f'Καλέστε στο <a href="tel:{TEL}">{PHONE}</a>. Χρήσιμα στοιχεία: ένδειξη, ιστορικό, απεικονίσεις και ιστολογικές εξετάσεις. Παρακαλούμε μην στέλνετε προσωπικά δεδομένα ασθενών με απλό email.', f'Call <a href="tel:{TEL}">{PHONE}</a>. Helpful details: indication, history, imaging and histology. Please do not send identifiable patient data by ordinary email.'))])}</div></section>''', "physicians")

    page("contact.html", l, t("Επικοινωνία", "Contact"), t("Ιδιωτικό ιατρείο στο Νέο Ψυχικό, Λεωφ. Κηφισίας 340.", "Private practice in Neo Psychiko, 340 Kifisias Ave, Athens."),
     head(t("Επικοινωνία", "Contact"), t("Οι εκτιμήσεις γίνονται στο ιδιωτικό ιατρείο του Δρ. Μπαλτογιάννη στο Νέο Ψυχικό.", "Consultations take place at Dr. Baltogiannis's private practice in Neo Psychiko.")) + f'''<section><div class="wrap cols"><div><h2>{t("Ιατρείο", "Practice")}</h2><p>{t("Λεωφ. Κηφισίας 340<br>Νέο Ψυχικό, Αθήνα", "340 Kifisias Ave<br>Neo Psychiko, Athens")}</p><br><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Kifisias+340+Neo+Psychiko">{t("Άνοιγμα στον χάρτη", "Open in Maps")}</a></p></div>
<div><h2>{t("Ραντεβού", "Appointments")}</h2><p><a class="btn" href="tel:{TEL}">{PHONE}</a></p><br><p><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>{t("Πριν έρθετε", "Before your visit")}</h2><p>{t("Φέρτε προηγούμενες εξετάσεις, απεικονίσεις, ιστολογικές και πρακτικά χειρουργείων. Για επείγοντα συμπτώματα καλέστε το 166 ή το 112.", "Bring earlier test results, imaging, histology and operative reports. For urgent symptoms, call 166 or 112.")}</p></div></div></section>''', "contact")
print("built")
