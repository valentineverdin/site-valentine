#!/usr/bin/env python3
"""Fabrique les pages du site à partir des contenus ci-dessous.

Usage :  python3 construire.py
Puis  :  python3 verifier.py

L'en-tête, le pied de page et les métadonnées sont écrits une seule fois,
ici. Les textes de chaque page sont dans la section CONTENUS, en français
lisible, séparés du code de mise en page.
"""
import os

RACINE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.valentineverdin.be"
RDV = "https://www.doctoranytime.be/d/dieteticien/verdin-valentine"
ROSA = "https://rosa.be/fr/hp/valentine-verdin-1/"

# ---------------------------------------------------------------- identité
IDENTITE = {
    "societe": "VVERDIN DIET SRL",
    "bce": "1037.780.531",
    "agrement": "28349",
    "inami": "5 62 413 90 601",
    # Adresse du siège volontairement non publiée (domicile privé).
    # Le numéro BCE identifie légalement la société, cela suffit.
    "siege_fr": "Siège social communiqué sur demande",
    "siege_en": "Registered office available on request",
    "email": "vverdin.diet@gmail.com",
    "tel": "+32 473 34 15 27",
    "tel_lien": "+32473341527",
}

# Dernier champ : mode de prise de rendez-vous.
#   "enligne"   -> agenda Doctor Anytime
#   "telephone" -> Delta n'apparait pas sur l'agenda Doctor Anytime
LIEUX = [
    ("CHIREC, Hôpital Delta", "Boulevard du Triomphe 201, 1160 Auderghem",
     "CHIREC Delta", "telephone"),
    ("City Clinic Louise", "Avenue Louise 235b, 1050 Ixelles",
     "City Clinic Louise", "enligne"),
    ("Uccle, CEDAD Medical Center", "Rue Beeckman 71, 1180 Uccle",
     "CEDAD Uccle", "enligne"),
]

TARIFS = [("15 minutes", "appel téléphonique ou vidéo", "40 €"),
          ("30 minutes", "consultation de suivi", "80 €"),
          ("45 minutes", "consultation longue", "100 €"),
          ("60 minutes", "bilan initial", "120 €")]

TARIFS_EN = [("15 minutes", "phone or video call", "€40"),
             ("30 minutes", "follow-up consultation", "€80"),
             ("45 minutes", "long consultation", "€100"),
             ("60 minutes", "initial assessment", "€120")]

# ---------------------------------------------------------------- gabarits
def tete(lang, titre, description, chemin, jumelle, profondeur, extra=""):
    """<head> complet. `profondeur` = nombre de dossiers à remonter."""
    haut = "../" * profondeur
    canon = f"{SITE}{chemin}"
    fr = canon if lang == "fr" else f"{SITE}{jumelle}"
    en = f"{SITE}{jumelle}" if lang == "fr" else canon
    og = "og-valentine-verdin.jpg" if lang == "fr" else "og-valentine-verdin-en.jpg"
    locale = "fr_BE" if lang == "fr" else "en_GB"
    autre = "en_GB" if lang == "fr" else "fr_BE"
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="fr-BE" href="{fr}">
<link rel="alternate" hreflang="fr" href="{fr}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{fr}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{autre}">
<meta property="og:site_name" content="Valentine Verdin">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{SITE}/assets/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{haut}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display:ital@0;1&display=swap">
<link rel="stylesheet" href="{haut}styles.css">
{extra}</head>
<body>
"""


def entete(lang, profondeur, jumelle):
    haut = "../" * profondeur
    # `base` pointe vers la racine de la langue : la racine du site en FR,
    # le dossier /en/ en anglais. Tous les liens internes partent de là.
    base = haut + ("" if lang == "fr" else "en/")
    if lang == "fr":
        liens = [(f"{base}#digestif", "Troubles digestifs"),
                 (f"{base}#femme", "Santé de la femme"),
                 (f"{base}#methode", "Ma méthode"),
                 (f"{base}deroulement-et-tarifs/", "Déroulement et tarifs"),
                 (f"{base}a-propos/", "À propos"),
                 (f"{base}blog/", "Blog"),
                 (f"{base}rendez-vous/", "Prendre rendez-vous")]
        sous = "Diététicienne · Nutritionniste"
        bouton, autre_lang, aria = "Prendre rendez‑vous", "EN", "View this site in English"
    else:
        liens = [(f"{base}#digestif", "Gut health"),
                 (f"{base}#femme", "Women's health"),
                 (f"{base}#methode", "My method"),
                 (f"{base}how-it-works-fees/", "How it works &amp; fees"),
                 (f"{base}about/", "About"),
                 (f"{base}blog/", "Blog"),
                 (f"{base}book-an-appointment/", "Book an appointment")]
        sous = "Dietitian · Nutritionist"
        bouton, autre_lang, aria = "Book an appointment", "FR", "Voir ce site en français"
    nav = "\n      ".join(f'<a class="navlink" href="{u}">{t}</a>' for u, t in liens)
    rdv = f"{base}rendez-vous/" if lang == "fr" else f"{base}book-an-appointment/"
    return f"""<header style="width:100%;background:#F6F1E9;border-bottom:1px solid #E2DAC8">
  <div class="wrap" style="display:flex;flex-wrap:wrap;align-items:center;gap:1rem 2rem;padding-top:1.1rem;padding-bottom:1.1rem">
    <a href="{haut}" style="display:flex;flex-direction:column;line-height:1.05;margin-right:auto">
      <span style="font-family:'DM Serif Display',Georgia,serif;font-size:1.45rem">Valentine Verdin</span>
      <span style="font-size:.68rem;letter-spacing:.2em;text-transform:uppercase;color:#8A7E6B;font-weight:600;margin-top:.2rem">{sous}</span>
    </a>
    <nav aria-label="Navigation" style="display:flex;flex-wrap:wrap;gap:1.4rem;align-items:center">
      {nav}
    </nav>
    <div style="display:flex;align-items:center;gap:1.2rem">
      <a href="{SITE}{jumelle}" aria-label="{aria}" class="navlink" style="font-weight:600;color:#2F3A33">{autre_lang}</a>
      <a href="{rdv}" class="btn btn-primary">{bouton}</a>
    </div>
  </div>
</header>
"""


def pied(lang, profondeur):
    haut = "../" * profondeur
    base = haut + ("" if lang == "fr" else "en/")
    i = IDENTITE
    if lang == "fr":
        metier = "Diététicienne‑nutritionniste · troubles digestifs &amp; santé de la femme"
        titres = ("Navigation", "Contact")
        liens = [(f"{base}deroulement-et-tarifs/", "Déroulement et tarifs"),
                 (f"{base}blog/", "Blog"),
                 (f"{base}rendez-vous/", "Prendre rendez-vous"),
                 (f"{base}contact/", "Contact")]
        legal = (f'<a href="{haut}mentions-legales.html" style="color:#B9C1B4;text-decoration:underline">Mentions légales</a> · '
                 f'<a href="{haut}confidentialite.html" style="color:#B9C1B4;text-decoration:underline">Politique de confidentialité (RGPD)</a>')
        mentions = (f"{i['societe']} · BCE {i['bce']} · N° d'agrément diététicien {i['agrement']} · "
                    f"INAMI {i['inami']} · {i['siege_fr']} · {legal} · © 2026")
    else:
        metier = "Dietitian‑nutritionist · digestive disorders &amp; women's health"
        titres = ("Navigation", "Contact")
        liens = [(f"{base}how-it-works-fees/", "How it works &amp; fees"),
                 (f"{base}blog/", "Blog"),
                 (f"{base}book-an-appointment/", "Book an appointment"),
                 (f"{base}contact/", "Contact")]
        legal = (f'<a href="{SITE}/mentions-legales.html" hreflang="fr" lang="fr" style="color:#B9C1B4;text-decoration:underline">Mentions légales (in French)</a> · '
                 f'<a href="{SITE}/confidentialite.html" hreflang="fr" lang="fr" style="color:#B9C1B4;text-decoration:underline">Privacy policy (in French)</a>')
        mentions = (f"{i['societe']} · Company number {i['bce']} · Dietitian registration {i['agrement']} · "
                    f"INAMI {i['inami']} · {i['siege_en']} · {legal} · © 2026")
    nav = "\n        ".join(
        f'<p style="margin:.3rem 0"><a href="{u}" style="color:#C7BFB0">{t}</a></p>' for u, t in liens)
    return f"""<footer style="width:100%;background:#2F3A33;color:#C7BFB0">
  <div class="wrap" style="padding-top:clamp(2.5rem,5vw,4rem);padding-bottom:2.5rem">
    <div style="display:flex;flex-wrap:wrap;gap:2rem 3rem;justify-content:space-between">
      <div style="flex:1 1 280px;min-width:0">
        <p style="font-family:'DM Serif Display',Georgia,serif;font-size:1.4rem;color:#F6F1E9">Valentine Verdin</p>
        <p style="margin-top:.4rem;font-size:.9rem">{metier}</p>
      </div>
      <div style="flex:1 1 180px;min-width:0">
        <p style="color:#9FA79B;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:.8rem">{titres[0]}</p>
        {nav}
      </div>
      <div style="flex:1 1 220px;min-width:0">
        <p style="color:#9FA79B;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:.8rem">{titres[1]}</p>
        <p style="margin:.3rem 0;font-size:.9rem"><a href="mailto:{i['email']}" style="color:#C7BFB0">{i['email']}</a></p>
        <p style="margin:.3rem 0;font-size:.9rem"><a href="tel:{i['tel_lien']}" style="color:#C7BFB0">{i['tel']}</a></p>
      </div>
    </div>
    <hr style="border:none;border-top:1px solid #45544A;margin:2.2rem 0 1.4rem">
    <p style="font-size:.78rem;color:#8E978B;line-height:1.8">{mentions}</p>
  </div>
</footer>
</body></html>
"""


def barre_mobile(lang, profondeur):
    """Bouton de rendez-vous fixé en bas de l'écran, sur téléphone uniquement."""
    haut = "../" * profondeur
    base = haut + ("" if lang == "fr" else "en/")
    cible = f"{base}rendez-vous/" if lang == "fr" else f"{base}book-an-appointment/"
    texte = "Prendre rendez‑vous" if lang == "fr" else "Book an appointment"
    return f"""<div class="barre-rdv"><a href="{cible}" class="btn btn-primary" style="width:100%;justify-content:center">{texte}</a></div>
"""


def bloc_json(contenu):
    return f'<script type="application/ld+json">\n{contenu}\n</script>\n'


# ---------------------------------------------------------------- contenus
def tableau_tarifs(tarifs, entetes):
    lignes = "\n".join(
        f'        <tr><td style="padding:.85rem 1rem;border-bottom:1px solid #E6DECB">{d}</td>'
        f'<td style="padding:.85rem 1rem;border-bottom:1px solid #E6DECB;color:#4A544C">{q}</td>'
        f'<td style="padding:.85rem 1rem;border-bottom:1px solid #E6DECB;font-weight:600;text-align:right">{p}</td></tr>'
        for d, q, p in tarifs)
    return f"""<table style="width:100%;border-collapse:collapse;max-width:620px;margin-top:1.5rem">
      <thead><tr>
        <th scope="col" style="text-align:left;padding:.6rem 1rem;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:#8A7E6B">{entetes[0]}</th>
        <th scope="col" style="text-align:left;padding:.6rem 1rem;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:#8A7E6B">{entetes[1]}</th>
        <th scope="col" style="text-align:right;padding:.6rem 1rem;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:#8A7E6B">{entetes[2]}</th>
      </tr></thead>
      <tbody>
{lignes}
      </tbody>
    </table>"""


FAQ_FR = [
    ("Combien coûte une consultation ?",
     "Le tarif dépend uniquement de la durée : 40 € pour 15 minutes, 80 € pour 30 minutes, "
     "100 € pour 45 minutes et 120 € pour le bilan initial d'une heure. La visioconsultation "
     "suit exactement la même grille."),
    ("Suis-je remboursée par ma mutuelle ?",
     "En partie. Le montant varie d'une mutuelle à l'autre et peut aller jusqu'à 25 € par "
     "consultation. Je suis non-conventionnée : le remboursement passe par votre assurance "
     "complémentaire. Je vous remets une attestation de soin à chaque consultation, c'est elle "
     "qui vous permet de vous faire rembourser."),
    ("Faut-il une prescription de mon médecin ?",
     "Non, elle n'est pas obligatoire pour me consulter. Elle reste utile : avec une "
     "prescription, votre mutuelle rembourse en général davantage de séances, entre 4 et 8 par an."),
    ("Consultez-vous en visioconsultation ?",
     "Oui, depuis le monde entier, en français, en anglais et en italien. Le tarif est le même "
     "qu'en présentiel."),
    ("Combien de temps dure le suivi ?",
     "Cela dépend de votre situation. Parfois, une seule consultation suffit à débloquer les "
     "choses. Le plus souvent, comptez 3 à 5 rendez-vous : mon objectif est de vous rendre "
     "autonome le plus rapidement possible."),
    ("Où se déroulent les consultations ?",
     "À trois adresses bruxelloises : le CHIREC, Hôpital Delta (Boulevard du Triomphe 201, "
     "1160 Auderghem), la City Clinic Louise (Avenue Louise 235b, 1050 Ixelles) et le CEDAD "
     "Medical Center à Uccle (Rue Beeckman 71, 1180 Uccle). Et en visioconsultation."),
    ("Le Low FODMAP, est-ce un régime à vie ?",
     "Non, surtout pas. Le protocole se déroule en trois phases : une éviction d'environ quatre "
     "semaines, puis une réintroduction guidée famille d'aliments par famille d'aliments, et "
     "enfin votre alimentation personnalisée, durable, la plus large possible."),
    ("Je viens avec mon Breath test : pouvez-vous m'aider à le comprendre ?",
     "Oui. Je vous aide à y voir plus clair dans votre résultat et à comprendre ce qui "
     "distingue le SIBO (hydrogène), l'IMO (méthane) et l'ISO (sulfure d'hydrogène), ainsi que "
     "ce que chacun implique concrètement pour votre alimentation. Ce travail s'appuie sur ma "
     "pratique et sur mes collaborations avec des gastro-entérologues et des médecins "
     "internistes. Le diagnostic, lui, relève de votre médecin : mon rôle est de traduire le "
     "résultat en choix alimentaires, pas de poser ni de modifier un diagnostic."),
    ("Comment puis-je payer, et que se passe-t-il si j'annule ?",
     "Le paiement se fait en espèces ou par QR code. Pour les annulations : sans frais au-delà "
     "de 48 heures, 50 % du montant entre 48 et 24 heures, et la séance est due en totalité en "
     "deçà de 24 heures ou en cas d'absence non justifiée."),
]

FAQ_EN = [
    ("How much does a consultation cost?",
     "The fee depends only on the length: €40 for 15 minutes, €80 for 30 minutes, €100 for 45 "
     "minutes and €120 for the one-hour initial assessment. Online consultations follow exactly "
     "the same scale."),
    ("Will my health insurance reimburse me?",
     "Partly. The amount varies between Belgian mutuelles and can go up to €25 per consultation. "
     "I am not conventionné, so reimbursement goes through your complementary insurance. I give "
     "you a care certificate at every consultation, that is the document you claim with."),
    ("Do I need a referral from my doctor?",
     "No, a referral is not required to see me. It is still useful: with one, your mutuelle "
     "usually reimburses more sessions, typically between four and eight a year."),
    ("Do you consult online?",
     "Yes, from anywhere in the world, in English, French or Italian. The fee is the same as "
     "for an in-person consultation."),
    ("How long does the follow-up last?",
     "It depends on your situation. Sometimes a single consultation is enough to unlock things. "
     "More often, expect three to five appointments: my aim is to make you independent as "
     "quickly as possible."),
    ("Where do consultations take place?",
     "At three addresses in Brussels: CHIREC, Delta Hospital (Boulevard du Triomphe 201, 1160 "
     "Auderghem), City Clinic Louise (Avenue Louise 235b, 1050 Ixelles) and the CEDAD Medical "
     "Center in Uccle (Rue Beeckman 71, 1180 Uccle). And online."),
    ("Is Low FODMAP a diet for life?",
     "No, quite the opposite. The protocol runs in three phases: roughly four weeks of "
     "elimination, then a guided reintroduction food group by food group, and finally your own "
     "personalised, sustainable and as varied as possible way of eating."),
    ("I have my breath test results, can you help me make sense of them?",
     "Yes. I help you read your result and understand what separates SIBO (hydrogen), IMO "
     "(methane) and ISO (hydrogen sulfide), and what each of them means in practice for the way "
     "you eat. This draws on my own practice and on my work alongside gastroenterologists and "
     "internal medicine specialists. The diagnosis itself belongs to your doctor: my role is to "
     "translate the result into food choices, not to make or change a diagnosis."),
    ("How do I pay, and what happens if I cancel?",
     "Payment is by cash or QR code. For cancellations: free of charge more than 48 hours "
     "ahead, 50% of the fee between 48 and 24 hours, and the full fee under 24 hours or if you "
     "do not attend."),
]


def faq_html(questions, titre):
    items = "\n".join(
        f"""      <div style="border-top:1px solid #E6DECB;padding:1.4rem 0">
        <h3 style="margin:0 0 .6rem;font-size:1.15rem">{q}</h3>
        <p style="color:#4A544C;line-height:1.7;margin:0">{r}</p>
      </div>""" for q, r in questions)
    return f"""<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h2 style="margin:0 0 1.8rem;font-size:clamp(1.8rem,3.2vw,2.4rem)">{titre}</h2>
    <div style="max-width:760px">
{items}
    </div>
  </div>
</section>
"""


def faq_donnees(questions):
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in questions]
    }, ensure_ascii=False, indent=2)


def donnees_lieu(lang):
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "MedicalBusiness",
        "@id": f"{SITE}/#cabinet",
        "name": "Valentine Verdin, " + ("Diététicienne-nutritionniste" if lang == "fr"
                                         else "Dietitian-nutritionist"),
        "url": SITE + ("/" if lang == "fr" else "/en/"),
        "email": IDENTITE["email"],
        "telephone": IDENTITE["tel"],
        "priceRange": "€€",
        "availableLanguage": ["fr", "en", "it"],
        "areaServed": {"@type": "City", "name": "Bruxelles"},
        "medicalSpecialty": "Dietetics",
        "location": [
            {"@type": "Place", "name": nom,
             "address": {"@type": "PostalAddress", "streetAddress": adr,
                         "addressLocality": "Bruxelles", "addressCountry": "BE"}}
            for nom, adr, _, _mode in LIEUX],
    }, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------- pages
def page_tarifs(lang):
    if lang == "fr":
        chemin, jumelle = "/deroulement-et-tarifs/", "/en/how-it-works-fees/"
        titre = "Tarifs et déroulement, Diététicienne à Bruxelles"
        desc = ("Tarifs, remboursement mutuelle et déroulement du suivi chez Valentine Verdin, "
                "diététicienne-nutritionniste à Bruxelles. De 40 à 120 € selon la durée.")
        h1 = "Déroulement et tarifs"
        intro = ("Tout est annoncé à l'avance : ce que coûte une consultation, ce que votre "
                 "mutuelle vous rembourse, et comment se déroule le suivi. Aucune surprise.")
        t_tarifs, entetes = TARIFS, ("Durée", "Type de consultation", "Tarif")
        faq, titre_faq = FAQ_FR, "Questions fréquentes"
    else:
        chemin, jumelle = "/en/how-it-works-fees/", "/deroulement-et-tarifs/"
        titre = "Fees and how it works, Dietitian in Brussels"
        desc = ("Fees, health insurance reimbursement and how the follow-up works with Valentine "
                "Verdin, English-speaking dietitian in Brussels. From €40 to €120.")
        h1 = "How it works &amp; fees"
        intro = ("Everything is stated upfront: what a consultation costs, what your mutuelle "
                 "reimburses, and how the follow-up runs. No surprises.")
        t_tarifs, entetes = TARIFS_EN, ("Length", "Type of consultation", "Fee")
        faq, titre_faq = FAQ_EN, "Frequently asked questions"

    prof = 1 if lang == "fr" else 2
    etapes_fr = [
        ("Bilan initial · 60 min",
         "Votre histoire, vos symptômes, vos examens. On fait le point ensemble, en lien avec votre médecin."),
        ("Plan sur mesure",
         "Besoin d'un cadre précis, nutrition du sport, objectif de perte de poids ? Je construis un plan tenant compte de vos goûts et de vos besoins."),
        ("Personnalisation",
         "Un service de consultance : on travaille ce dont vous avez besoin, coaching motivationnel, liste de courses, ou tout autre appui utile."),
        ("Lien avec votre médecin",
         "Un courrier de suivi adressé à votre médecin après chaque bilan."),
    ]
    etapes_en = [
        ("Initial assessment · 60 min",
         "Your history, your symptoms, your test results. We take stock together, in contact with your doctor."),
        ("A tailored plan",
         "Need a precise framework, sports nutrition, a weight-loss goal? I build a plan around your tastes and your needs."),
        ("Personalisation",
         "A consultancy service: we work on what you actually need, motivational coaching, a shopping list, or any other support."),
        ("Link with your doctor",
         "A follow-up letter sent to your doctor after every assessment."),
    ]
    etapes = etapes_fr if lang == "fr" else etapes_en
    t_etapes = "Comment se passe le suivi" if lang == "fr" else "How the follow-up works"
    t_duree = ("Parfois, une seule consultation suffit à débloquer la situation. Le plus souvent, "
               "comptez 3 à 5 rendez-vous." if lang == "fr" else
               "Sometimes a single consultation is enough to unlock things. More often, expect "
               "three to five appointments.")
    t_rdv = "Prendre rendez‑vous" if lang == "fr" else "Book an appointment"
    cartes = "\n".join(
        f"""      <div style="flex:1 1 240px;min-width:0;border-top:2px solid #C77B58;padding-top:1.1rem">
        <p style="font-weight:600;margin-bottom:.4rem">{t}</p>
        <p style="color:#4A544C;line-height:1.65;font-size:.95rem;margin:0">{d}</p>
      </div>""" for t, d in etapes)

    extra = bloc_json(faq_donnees(faq)) + bloc_json(donnees_lieu(lang))
    rdv_cible = "../rendez-vous/" if lang == "fr" else "../book-an-appointment/"
    html = tete(lang, titre, desc, chemin, jumelle, prof, extra)
    html += entete(lang, prof, jumelle)
    html += f"""<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">{h1}</h1>
    <p class="lede" style="margin-top:1.2rem;max-width:62ch">{intro}</p>
  </div>
</section>

<section style="width:100%;background:#FBF8F1;border-top:1px solid #E6DECB">
  <div class="wrap sct">
    <h2 style="margin:0;font-size:clamp(1.8rem,3.2vw,2.4rem)">{'Tarifs' if lang == 'fr' else 'Fees'}</h2>
    {tableau_tarifs(t_tarifs, entetes)}
    <p style="margin-top:1.4rem;color:#4A544C;max-width:62ch;line-height:1.7">{t_duree}</p>
  </div>
</section>

<section style="width:100%;background:#2F3A33;color:#F2ECDF">
  <div class="wrap sct">
    <h2 style="margin:0 0 2rem;font-size:clamp(1.8rem,3.2vw,2.4rem);color:#F6F1E9">{t_etapes}</h2>
    <div style="display:flex;flex-wrap:wrap;gap:1.5rem">
{cartes.replace('color:#4A544C', 'color:#C7BFB0')}
    </div>
    <a href="{rdv_cible}" class="btn btn-primary" style="margin-top:2.4rem;background:#E0A684;color:#2F3A33">{t_rdv}</a>
  </div>
</section>

{faq_html(faq, titre_faq)}
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return chemin, html


def page_rdv(lang):
    if lang == "fr":
        chemin, jumelle = "/rendez-vous/", "/en/book-an-appointment/"
        titre = "Prendre rendez-vous, Diététicienne à Bruxelles"
        desc = ("Prenez rendez-vous avec Valentine Verdin, diététicienne-nutritionniste à "
                "Bruxelles : Delta, Louise, Uccle ou en visioconsultation, en FR, EN et IT.")
        h1 = "Où souhaitez-vous consulter ?"
        intro = ("Trois adresses à Bruxelles, et la visioconsultation depuis le monde entier. "
                 "Choisissez le lieu qui vous arrange.")
        visio = ("Visioconsultation", "Depuis le monde entier, en français, en anglais ou en italien.")
        bouton = "Prendre rendez‑vous"
    else:
        chemin, jumelle = "/en/book-an-appointment/", "/rendez-vous/"
        titre = "Book an appointment, Dietitian in Brussels"
        desc = ("Book with Valentine Verdin, English-speaking dietitian in Brussels: Delta, "
                "Louise, Uccle or online from anywhere in the world, in English or French.")
        h1 = "Where would you like to be seen?"
        intro = ("Three addresses in Brussels, and online consultations from anywhere in the "
                 "world. Pick whichever suits you.")
        visio = ("Online consultation", "From anywhere in the world, in English, French or Italian.")
        bouton = "Book an appointment"

    prof = 1 if lang == "fr" else 2
    tel_txt = ("Rendez-vous par téléphone auprès du CHIREC, ce site n'apparaît pas "
               "sur mon agenda en ligne."
               if lang == "fr" else
               "By phone through CHIREC, this site is not on my online diary.")
    tel_lien = ("Me contacter" if lang == "fr" else "Contact me")
    contact = "../contact/" if lang == "fr" else "../contact/"
    cartes = []
    for nom, adr, _, mode in LIEUX:
        if mode == "telephone":
            action = (f'<p style="color:#8A7E6B;line-height:1.6;font-size:.92rem;margin:0">'
                      f'{tel_txt}</p>\n'
                      f'        <a href="{contact}" class="btn btn-ghost" '
                      f'style="margin-top:auto">{tel_lien}</a>')
        else:
            action = (f'<a href="{RDV}" class="btn btn-primary" style="margin-top:auto" '
                      f'rel="noopener" target="_blank">{bouton}</a>')
        cartes.append(f"""      <article class="card" style="flex:1 1 300px;min-width:0">
        <h2 style="margin:0;font-size:1.3rem">{nom}</h2>
        <p style="color:#4A544C;line-height:1.6;margin:0">{adr}</p>
        {action}
      </article>""")
    cartes.append(f"""      <article class="card" style="flex:1 1 300px;min-width:0;border-top:3px solid #8FA68E">
        <h2 style="margin:0;font-size:1.3rem">{visio[0]}</h2>
        <p style="color:#4A544C;line-height:1.6;margin:0">{visio[1]}</p>
        <a href="{RDV}" class="btn btn-primary" style="margin-top:auto" rel="noopener" target="_blank">{bouton}</a>
      </article>""")

    autre = ("Vous pouvez aussi passer par Rosa pour les sites Delta et Louise."
             if lang == "fr" else
             "You can also book through Rosa for the Delta and Louise sites.")
    extra = bloc_json(donnees_lieu(lang))
    html = tete(lang, titre, desc, chemin, jumelle, prof, extra)
    html += entete(lang, prof, jumelle)
    html += f"""<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">{h1}</h1>
    <p class="lede" style="margin-top:1.2rem;max-width:62ch">{intro}</p>
    <div style="margin-top:2.6rem;display:flex;flex-wrap:wrap;gap:1.5rem">
{chr(10).join(cartes)}
    </div>
    <p style="margin-top:2rem;color:#4A544C;font-size:.95rem">{autre} <a href="{ROSA}" rel="noopener" target="_blank" style="text-decoration:underline">Rosa</a></p>
  </div>
</section>
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return chemin, html


def page_contact(lang):
    i = IDENTITE
    if lang == "fr":
        chemin, jumelle = "/contact/", "/en/contact/"
        titre = "Contact, Valentine Verdin, diététicienne à Bruxelles"
        desc = ("Contactez Valentine Verdin, diététicienne-nutritionniste à Bruxelles : "
                "e-mail, téléphone et trois adresses de consultation, à Delta, Louise et Uccle.")
        h1 = "Me contacter"
        intro = ("Pour une question d'organisation, une demande d'intervention en entreprise ou "
                 "toute autre question. Pour un rendez-vous, passez plutôt par l'agenda en ligne.")
        t_adr, t_coord, t_rdv = "Adresses de consultation", "Coordonnées", "Prendre rendez‑vous"
        t_langues = "Langues : français, anglais, italien."
    else:
        chemin, jumelle = "/en/contact/", "/contact/"
        titre = "Contact, Valentine Verdin, dietitian in Brussels"
        desc = ("Contact Valentine Verdin, English-speaking dietitian in Brussels: email, phone "
                "and three consultation addresses, at Delta, Louise and Uccle.")
        h1 = "Get in touch"
        intro = ("For a practical question, a request for a workplace talk, or anything else. "
                 "For an appointment, please use the online diary instead.")
        t_adr, t_coord, t_rdv = "Consultation addresses", "Contact details", "Book an appointment"
        t_langues = "Languages: English, French, Italian."

    prof = 1 if lang == "fr" else 2
    adresses = "\n".join(
        f'      <p style="margin:.5rem 0;line-height:1.7"><strong>{nom}</strong><br>{adr}</p>'
        for nom, adr, _, _mode in LIEUX)
    rdv_cible = "../rendez-vous/" if lang == "fr" else "../book-an-appointment/"
    extra = bloc_json(donnees_lieu(lang))
    html = tete(lang, titre, desc, chemin, jumelle, prof, extra)
    html += entete(lang, prof, jumelle)
    html += f"""<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">{h1}</h1>
    <p class="lede" style="margin-top:1.2rem;max-width:62ch">{intro}</p>
    <div style="margin-top:2.6rem;display:flex;flex-wrap:wrap;gap:2.5rem">
      <div style="flex:1 1 280px;min-width:0">
        <p class="eyebrow" style="margin-bottom:1rem">{t_coord}</p>
        <p style="margin:.5rem 0;font-size:1.05rem"><a href="mailto:{i['email']}" style="text-decoration:underline">{i['email']}</a></p>
        <p style="margin:.5rem 0;font-size:1.05rem"><a href="tel:{i['tel_lien']}" style="text-decoration:underline">{i['tel']}</a></p>
        <p style="margin:1rem 0 0;color:#4A544C">{t_langues}</p>
        <a href="{rdv_cible}" class="btn btn-primary" style="margin-top:1.6rem">{t_rdv}</a>
      </div>
      <div style="flex:1 1 320px;min-width:0">
        <p class="eyebrow" style="margin-bottom:1rem">{t_adr}</p>
{adresses}
      </div>
    </div>
  </div>
</section>
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return chemin, html


def page_apropos(lang):
    if lang == "fr":
        chemin, jumelle = "/a-propos/", "/en/about/"
        titre = "À propos, Valentine Verdin, diététicienne à Bruxelles"
        desc = ("Parcours, formations et approche de Valentine Verdin, "
                "diététicienne-nutritionniste à Bruxelles : IPL, ULB et certification "
                "FODMAP Monash University.")
        h1 = "Comprendre d'abord, accompagner ensuite"
        intro = ("Je suis Valentine Verdin, diététicienne-nutritionniste à Bruxelles. Ma "
                 "conviction : derrière des symptômes digestifs ou hormonaux qui durent, il "
                 "y a presque toujours une explication, et une alimentation à reconstruire, "
                 "avec méthode et sans culpabilité.")
        t_approche, t_parcours, t_spe = "Mon approche", "Mon parcours", "Spécialisations"
        approche = [
            "Une démarche scientifique, mais traduite simplement",
            "Un travail en équipe, en lien avec votre médecin",
            "Le corps entier : microbiote, stress, sommeil, nerf vague",
            "Un accompagnement en français, en anglais et en italien",
        ]
        parcours = [
            ("Institut Paul Lambin (IPL)", "bachelier en nutrition et diététique"),
            ("Université libre de Bruxelles (ULB)", "nutrition humaine, grande distinction"),
            ("Monash University",
             "programme FODMAP, la référence internationale, grande distinction"),
        ]
        spe = ("SIBO, IMO et ISO (H2S), et interprétation diététique du Breath test · méthode des "
               "8 étapes, développée par le diététicien comportementaliste Florian Saffer · "
               "nutrition anti-inflammatoire et longévité · nutrition du sport, formée par "
               "Nouchka Simic.")
        t_rdv = "Prendre rendez‑vous"
        t_histoire = "Mon histoire"
        histoire = [
            "Je suis belge, née à Rio de Janeiro, au Brésil. C'est vers 15-16 ans que la "
            "nutrition a commencé à me passionner : j'ai pris conscience que certains aliments "
            "nous font du bien, et que d'autres, en excès, peuvent nous rendre malades.",
            "Un détail m'a marquée. Je me demandais ce qui fait qu'une tomate est une tomate : "
            "sa forme, sa couleur, sa tenue. J'ai fini par en chercher la composition, et j'ai "
            "compris que tout cela, au fond, c'était de la chimie. Le jour où mes parents m'ont "
            "demandé ce que je voulais étudier, la réponse était une évidence, pour eux comme "
            "pour moi : la nutrition et la diététique. C'est de là que vient mon approche très "
            "scientifique du métier.",
        ]
        t_vision = "Ma vision de la santé"
        vision = [
            "J'ai toujours été quelqu'un d'empathique, qui aime aider les autres. Allier cette "
            "envie d'aider et ma passion pour la nutrition, c'est devenu mon <strong>ikigai</strong> : "
            "un concept japonais qui désigne la raison d'être, ce qui donne du sens à nos "
            "journées, à la croisée de ce que l'on aime, de ce pour quoi l'on est fait et de ce "
            "qui est utile aux autres. Pour rester à la hauteur, je me forme en continu et je "
            "lis très régulièrement des articles scientifiques, au plus près de l'actualité de "
            "la recherche.",
            "Pour moi, la santé, c'est prendre soin de son corps, mais aussi de son mental. Mon "
            "objectif est que chacun se sente bien dans sa peau. C'est pour cela que je le "
            "répète : le poids n'est pas qu'un chiffre sur la balance. Résumer une personne à "
            "« vous pesez tant, vous devez perdre tant », c'est passer à côté de l'essentiel. Je "
            "vous aide à trouver un poids qui vous convienne à vous d'abord, et qui vous garde "
            "en bonne santé.",
            "Car ce qui m'anime vraiment, c'est la <strong>longévité</strong> : non pas seulement "
            "vivre longtemps, mais vieillir en bonne santé. Tout ce que je propose, qu'il "
            "s'agisse de troubles digestifs, de perte de poids ou de nutrition du sport, "
            "s'inscrit dans cette vision. Il s'agit d'agir sur l'hygiène de vie pour réduire les "
            "facteurs de risque des maladies de civilisation. L'alimentation en est un pilier "
            "fondamental, mais pas le seul : la gestion du stress, l'activité physique et "
            "l'environnement, social comme personnel, comptent tout autant. Ce sont toutes ces "
            "dimensions que je prends en compte dans mon accompagnement.",
        ]
    else:
        chemin, jumelle = "/en/about/", "/a-propos/"
        titre = "About, Valentine Verdin, dietitian in Brussels"
        desc = ("Background, training and approach of Valentine Verdin, English-speaking "
                "dietitian in Brussels: IPL, ULB and the Monash University FODMAP "
                "certification.")
        h1 = "Understand first, then support"
        intro = ("I am Valentine Verdin, a dietitian-nutritionist in Brussels. What I "
                 "believe: behind digestive or hormonal symptoms that drag on, there is "
                 "almost always an explanation, and a way of eating to rebuild, with "
                 "method and without guilt.")
        t_approche, t_parcours, t_spe = "My approach", "My background", "Areas of focus"
        approche = [
            "A scientific approach, put into plain words",
            "Teamwork, in contact with your doctor",
            "The whole body: microbiome, stress, sleep, vagus nerve",
            "Care in English, French and Italian",
        ]
        parcours = [
            ("Institut Paul Lambin (IPL)", "bachelor's degree in nutrition and dietetics"),
            ("Université libre de Bruxelles (ULB)", "human nutrition, with high distinction"),
            ("Monash University",
             "FODMAP programme, the international reference, with high distinction"),
        ]
        spe = ("SIBO, IMO and ISO (H2S), and dietary breath test interpretation · the eight-step "
               "method developed by behavioural dietitian Florian Saffer · "
               "anti-inflammatory nutrition and longevity · sports nutrition, trained by "
               "Nouchka Simic.")
        t_rdv = "Book an appointment"
        t_histoire = "My story"
        histoire = [
            "I am Belgian, born in Rio de Janeiro, Brazil. It was around the age of 15 or 16 that "
            "nutrition began to fascinate me: I realised that some foods are good for us, while "
            "others, in excess, can make us ill.",
            "One detail stayed with me. I kept wondering what makes a tomato a tomato: its shape, "
            "its colour, the way it holds together. I ended up looking up its composition, and I "
            "understood that all of it, in the end, was chemistry. The day my parents asked what "
            "I wanted to study, the answer was obvious, to them as much as to me: nutrition and "
            "dietetics. That is where my very scientific approach to the profession comes from.",
        ]
        t_vision = "My view of health"
        vision = [
            "I have always been an empathetic person, someone who likes to help others. Bringing "
            "together this wish to help and my passion for nutrition became my "
            "<strong>ikigai</strong>: a Japanese concept for one's reason for being, what gives "
            "meaning to our days, at the crossroads of what we love, what we are made for and "
            "what is useful to others. To stay at my best, I train continuously and read "
            "scientific articles very regularly, keeping as close as possible to current research.",
            "For me, health means taking care of your body, but also of your mind. My aim is for "
            "everyone to feel good in their own skin. That is why I keep saying it: weight is not "
            "just a number on the scale. Reducing a person to « you weigh this much, you must "
            "lose that much » misses the essential. I help you find a weight that suits you first "
            "of all, and that keeps you healthy.",
            "Because what truly drives me is <strong>longevity</strong>: not simply living long, "
            "but ageing in good health. Everything I offer, whether for digestive disorders, "
            "weight loss or sports nutrition, is part of this vision. It is about working on "
            "lifestyle to reduce the risk factors for the diseases of modern life. Food is a "
            "fundamental pillar, but not the only one: stress management, physical activity and "
            "your environment, social as well as personal, matter just as much. These are all "
            "dimensions I take into account in how I support you.",
        ]

    prof = 1 if lang == "fr" else 2
    haut = "../" * prof
    rdv_cible = "../rendez-vous/" if lang == "fr" else "../book-an-appointment/"

    puces = "\n".join(
        '      <li style="margin:.7rem 0;padding-left:1.1rem;'
        'border-left:2px solid #C77B58;line-height:1.7;color:#4A544C">' + p + "</li>"
        for p in approche)
    etapes = "\n".join(
        '      <div style="flex:1 1 250px;min-width:0;border-top:2px solid #8FA68E;'
        'padding-top:1.1rem">\n'
        '        <p style="font-weight:600;margin-bottom:.35rem">' + nom + "</p>\n"
        '        <p style="color:#4A544C;line-height:1.65;font-size:.95rem;margin:0">'
        + d + "</p>\n      </div>"
        for nom, d in parcours)

    def para(textes):
        return "\n".join(
            f'      <p style="color:#4A544C;line-height:1.8;margin:0 0 1.1rem;max-width:68ch">{t}</p>'
            for t in textes)
    histoire_html = para(histoire)
    vision_html = para(vision)

    extra = bloc_json(donnees_lieu(lang))
    html = tete(lang, titre, desc, chemin, jumelle, prof, extra)
    html += entete(lang, prof, jumelle)
    html += f"""<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct" style="display:flex;flex-wrap:wrap;gap:clamp(2rem,5vw,4rem);align-items:center">
    <div style="flex:1 1 380px;min-width:0">
      <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">{h1}</h1>
      <p class="lede" style="margin-top:1.3rem">{intro}</p>
      <a href="{rdv_cible}" class="btn btn-primary" style="margin-top:1.9rem">{t_rdv}</a>
    </div>
    <div style="flex:1 1 320px;min-width:0">
      <img src="{haut}assets/valentine.jpg" alt="Valentine Verdin" loading="lazy"
           decoding="async" width="1137" height="1137"
           style="width:100%;aspect-ratio:4/5;object-fit:cover;object-position:center top;border-radius:24px;display:block;background:#1A1A1A">
    </div>
  </div>
</section>

<section style="width:100%;background:#FBF8F1;border-top:1px solid #E6DECB">
  <div class="wrap sct">
    <h2 style="margin:0 0 1.4rem;font-size:clamp(1.8rem,3.2vw,2.4rem)">{t_histoire}</h2>
{histoire_html}
  </div>
</section>

<section style="width:100%;background:#E8EEE6">
  <div class="wrap sct">
    <h2 style="margin:0 0 1.4rem;font-size:clamp(1.8rem,3.2vw,2.4rem)">{t_approche}</h2>
    <ul style="list-style:none;margin:0;padding:0;max-width:640px">
{puces}
    </ul>
  </div>
</section>

<section style="width:100%;background:#FBF8F1;border-top:1px solid #E6DECB">
  <div class="wrap sct">
    <h2 style="margin:0 0 1.4rem;font-size:clamp(1.8rem,3.2vw,2.4rem)">{t_vision}</h2>
{vision_html}
  </div>
</section>

<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h2 style="margin:0 0 2rem;font-size:clamp(1.8rem,3.2vw,2.4rem)">{t_parcours}</h2>
    <div style="display:flex;flex-wrap:wrap;gap:1.5rem">
{etapes}
    </div>
    <h3 style="margin:2.6rem 0 .8rem;font-size:1.25rem">{t_spe}</h3>
    <p style="color:#4A544C;line-height:1.75;max-width:70ch;margin:0">{spe}</p>
  </div>
</section>
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return chemin, html


# ---------------------------------------------------------------- blog
# Un article = une entrée ici. Pour en ajouter un, on écrit sa fonction
# de contenu et on l'inscrit dans ARTICLES (et dans main + sitemap.xml).
def article_sibo(lang):
    """Contenu de l'article SIBO, dans les deux langues. Texte de Valentine."""
    if lang == "fr":
        meta = {
            "chemin": "/blog/sibo-ou-intestin-irritable/",
            "jumelle": "/en/blog/sibo-or-ibs/",
            "titre": "SIBO ou intestin irritable : la différence | V. Verdin",
            "desc": ("Ballonnements, transit en dents de scie, fatigue… Et si votre « intestin "
                     "irritable » cachait un SIBO ? Comment faire la différence, et agir."),
            "h1": "SIBO ou syndrome de l'intestin irritable : comment faire la différence ?",
            "date_iso": "2026-11-16", "date_aff": "16 novembre 2026",
            "lede": ("Des ballonnements qui reviennent, un transit qui passe de la constipation à "
                     "la diarrhée, des lourdeurs après les repas, parfois des nausées. Vous avez "
                     "peut-être déjà entendu « c'est l'intestin irritable » ou « c'est le stress », "
                     "et passé plusieurs examens qui « ne montrent rien ». Et si une partie de "
                     "l'explication se trouvait dans votre flore intestinale ?"),
            "hero_alt": "Un bol repas coloré et gourmand : tofu, légumes rôtis, betterave et tomates",
            "cta_titre": "Vous vous reconnaissez ?",
            "cta_texte": ("Si ces symptômes vous parlent, un accompagnement structuré peut vous "
                          "aider à y voir clair et à retrouver un confort digestif durable."),
            "cta_bouton": "Prendre rendez‑vous",
            "disclaimer": "Cet article est informatif et ne remplace pas un avis médical personnalisé.",
            "auteur_url": "/a-propos/",
            "faq_titre": "Questions fréquentes",
            "faq": [
                ("Quelle est la différence entre le SIBO et le syndrome de l'intestin irritable ?",
                 "Le syndrome de l'intestin irritable (SII) est un diagnostic posé sur les symptômes "
                 "lorsque les examens ne montrent rien d'anormal. Le SIBO est une cause concrète et "
                 "mesurable : une prolifération de bactéries dans l'intestin grêle, que l'on confirme "
                 "par un test respiratoire. Une grande partie des personnes étiquetées « intestin "
                 "irritable » présentent en réalité un SIBO ou un déséquilibre proche de la flore."),
                ("Comment savoir si j'ai un SIBO ?",
                 "Le SIBO se confirme par un test respiratoire, simple et non invasif : on avale un "
                 "sucre, puis on souffle dans de petits tubes toutes les 20 minutes pendant environ "
                 "deux heures, et on mesure l'hydrogène et le méthane expirés. Ce test distingue "
                 "aussi le SIBO (hydrogène) de l'IMO (méthane)."),
                ("Quels sont les symptômes du SIBO ?",
                 "Les symptômes les plus fréquents sont les ballonnements, les gaz et une alternance "
                 "entre constipation et diarrhée. Le SIBO s'accompagne souvent de signes généraux : "
                 "fatigue, brouillard mental, fringales de sucre, troubles du sommeil, et parfois des "
                 "carences en fer, en vitamine B12 ou en zinc."),
                ("Le SIBO se soigne-t-il ?",
                 "Oui. La prise en charge se fait par étapes : un régime pauvre en FODMAP en trois "
                 "phases, un traitement pour assainir la flore (phytothérapie ou antibiotiques "
                 "ciblés, selon le cas et toujours avec votre médecin), puis un travail sur l'axe "
                 "intestin-cerveau. L'objectif n'est jamais de restreindre à vie."),
                ("Faut-il arrêter le gluten en cas de SIBO ?",
                 "Pas nécessairement. Dans le SIBO, le vrai déclencheur est souvent les fructanes et "
                 "non le gluten. C'est pourquoi un pain au levain, dont les fructanes sont en partie "
                 "dégradés par la fermentation, est souvent bien toléré."),
            ],
        }
        blocs = [
            ("h2", "Le syndrome de l'intestin irritable : souvent un diagnostic « par défaut »"),
            ("p", "Le syndrome de l'intestin irritable (SII) se pose sur des critères cliniques, "
                  "les critères de Rome IV, lorsque la gastroscopie, la coloscopie et les analyses "
                  "ne révèlent rien d'anormal. C'est utile, mais frustrant : on décrit les "
                  "symptômes sans en nommer la cause. Or on sait aujourd'hui qu'une grande partie "
                  "des personnes étiquetées « intestin irritable » présentent en réalité un "
                  "déséquilibre de la flore intestinale."),
            ("h2", "SIBO, IMO, ISO : trois déséquilibres, pas un seul"),
            ("p", "Tous les déséquilibres ne se ressemblent pas, et le type oriente la prise en charge :"),
            ("ul", [
                "<strong>SIBO (hydrogène)</strong> : une prolifération de bactéries dans "
                "l'intestin grêle ; souvent une alternance constipation / diarrhée, avec "
                "ballonnements et gaz.",
                "<strong>IMO (méthane)</strong> : lié à des micro-organismes qui produisent trop "
                "de méthane ; plutôt de la constipation, avec une tendance à prendre du poids "
                "facilement et à avoir du mal à en perdre.",
                "<strong>ISO (sulfure d'hydrogène)</strong> : plutôt des crampes, des urgences et "
                "de la diarrhée.",
            ]),
            ("p", "Et il existe des <strong>dysbioses mixtes</strong>, où deux voire trois de ces "
                  "gaz coexistent. Ce n'est pas plus difficile à soigner : il faut simplement le "
                  "savoir pour adapter le traitement."),
            ("img", "sibo-legumes.jpg", "Une salade de légumes frais et colorés sur une table en bois"),
            ("h2", "Des signes qui vont au-delà du ventre"),
            ("p", "Un déséquilibre de la flore ne se limite pas au digestif. Il s'accompagne "
                  "souvent de fatigue, de brouillard mental, de coups de pompe après les repas, "
                  "de fringales de sucre, de troubles du sommeil, d'irritabilité, parfois d'une "
                  "peau plus sèche ou d'une chute de cheveux. Il peut aussi entretenir des "
                  "<strong>carences</strong> (fer et ferritine, vitamine B12, zinc) : les "
                  "micro-organismes en excès consomment ces nutriments et gênent leur absorption, "
                  "un cercle qui alimente la fatigue."),
            ("h2", "Comment on confirme : le test respiratoire"),
            ("p", "Le test respiratoire est simple et non invasif. On avale un sucre, puis on "
                  "souffle dans de petits tubes toutes les 20 minutes pendant environ deux heures ; "
                  "on mesure l'hydrogène et le méthane expirés. Cela permet de distinguer un SIBO "
                  "d'un IMO, et de repérer où se situe le déséquilibre. Il peut se faire à domicile "
                  "ou en centre ; une prescription de votre médecin traitant permet un "
                  "remboursement partiel."),
            ("callout", "Bon à savoir : une réaction en toute fin de test oriente plutôt vers une "
                        "<strong>fermentation colique</strong> (dans le côlon) que vers un SIBO de "
                        "l'intestin grêle, une nuance qui change la lecture du résultat."),
            ("h2", "Ce qu'on peut faire (et ce n'est pas un régime à vie)"),
            ("p", "La bonne nouvelle, c'est que ça se travaille, par étapes :"),
            ("ul", [
                "<strong>Un régime pauvre en FODMAP en 3 phases</strong> : une phase d'éviction "
                "(environ 4 semaines), puis une phase de réintroduction (4 à 6 semaines), puis la "
                "personnalisation. Important : le gluten n'est souvent pas le vrai coupable, ce "
                "sont les <em>fructanes</em>. C'est pourquoi un pain au levain passe souvent très bien.",
                "<strong>Un traitement pour assainir la flore</strong> : selon le type de "
                "déséquilibre et toujours en lien avec votre médecin, il peut s'agir de "
                "phytothérapie ou d'antibiotiques ciblés, suivis de probiotiques pour reconstituer "
                "une flore équilibrée.",
                "<strong>Un travail sur l'axe intestin-cerveau</strong> : stimuler le nerf vague, "
                "la respiration (cohérence cardiaque), une mastication plus lente, un jeûne "
                "nocturne d'environ 12 heures. Des gestes simples, mais qui changent beaucoup.",
            ]),
            ("img", "sibo-pain-levain.jpg", "Une tranche de pain au levain croustillant sur une planche en bois"),
            ("p", "L'objectif n'est jamais de restreindre à vie, mais d'identifier vos véritables "
                  "déclencheurs pour réélargir votre alimentation en confiance."),
            ("h2", "En résumé"),
            ("p", "Un « intestin irritable » n'est ni une fatalité ni une impasse. Derrière "
                  "l'étiquette se cache souvent un déséquilibre qu'on peut objectiver grâce au "
                  "test respiratoire, puis corriger par étapes."),
        ]
    else:
        meta = {
            "chemin": "/en/blog/sibo-or-ibs/",
            "jumelle": "/blog/sibo-ou-intestin-irritable/",
            "titre": "SIBO or IBS: how to tell them apart | V. Verdin",
            "desc": ("Bloating, a transit that swings, fatigue… What if your « irritable bowel » "
                     "were hiding a SIBO? How to tell the difference, and what to do about it."),
            "h1": "SIBO or irritable bowel syndrome: how to tell the difference?",
            "date_iso": "2026-11-16", "date_aff": "16 November 2026",
            "lede": ("Bloating that keeps coming back, a transit that swings from constipation to "
                     "diarrhoea, heaviness after meals, sometimes nausea. You may already have been "
                     "told « it's irritable bowel » or « it's stress », and had several tests that "
                     "« show nothing ». What if part of the explanation lay in your gut flora?"),
            "hero_alt": "A colourful, hearty bowl: tofu, roasted vegetables, beetroot and tomatoes",
            "cta_titre": "Does this sound like you?",
            "cta_texte": ("If these symptoms speak to you, structured support can help you see "
                          "clearly and regain lasting digestive comfort."),
            "cta_bouton": "Book an appointment",
            "disclaimer": "This article is informational and does not replace personalised medical advice.",
            "auteur_url": "/en/about/",
            "faq_titre": "Frequently asked questions",
            "faq": [
                ("What is the difference between SIBO and irritable bowel syndrome?",
                 "Irritable bowel syndrome (IBS) is diagnosed from symptoms when tests show nothing "
                 "abnormal. SIBO is a concrete, measurable cause: an overgrowth of bacteria in the "
                 "small intestine, confirmed with a breath test. A large share of people labelled "
                 "with « irritable bowel » in fact have a SIBO or a related imbalance of the flora."),
                ("How do I know if I have SIBO?",
                 "SIBO is confirmed with a breath test, simple and non-invasive: you swallow a sugar, "
                 "then breathe into small tubes every 20 minutes for about two hours, and the exhaled "
                 "hydrogen and methane are measured. The test also tells SIBO (hydrogen) apart from "
                 "IMO (methane)."),
                ("What are the symptoms of SIBO?",
                 "The most common symptoms are bloating, gas and alternating constipation and "
                 "diarrhoea. SIBO often comes with general signs too: fatigue, brain fog, sugar "
                 "cravings, disturbed sleep, and sometimes deficiencies in iron, vitamin B12 or zinc."),
                ("Can SIBO be treated?",
                 "Yes. Treatment is done step by step: a three-phase low-FODMAP diet, treatment to "
                 "rebalance the flora (herbal medicine or targeted antibiotics, depending on the case "
                 "and always with your doctor), then work on the gut-brain axis. The goal is never to "
                 "restrict for life."),
                ("Do I have to give up gluten with SIBO?",
                 "Not necessarily. In SIBO the real trigger is often the fructans rather than gluten. "
                 "That is why sourdough bread, whose fructans are partly broken down by fermentation, "
                 "is often well tolerated."),
            ],
        }
        blocs = [
            ("h2", "Irritable bowel syndrome: often a diagnosis « by default »"),
            ("p", "Irritable bowel syndrome (IBS) is diagnosed on clinical criteria, the Rome IV "
                  "criteria, when gastroscopy, colonoscopy and lab tests reveal nothing abnormal. "
                  "That is useful, but frustrating: it describes the symptoms without naming the "
                  "cause. Yet we now know that a large share of people labelled with « irritable "
                  "bowel » in fact have an imbalance of the gut flora."),
            ("h2", "SIBO, IMO, ISO: three imbalances, not one"),
            ("p", "Not all imbalances are alike, and the type guides the treatment:"),
            ("ul", [
                "<strong>SIBO (hydrogen)</strong>: an overgrowth of bacteria in the small "
                "intestine; often alternating constipation / diarrhoea, with bloating and gas.",
                "<strong>IMO (methane)</strong>: linked to micro-organisms that produce too much "
                "methane; rather constipation, with a tendency to gain weight easily and struggle "
                "to lose it.",
                "<strong>ISO (hydrogen sulphide)</strong>: rather cramps, urgency and diarrhoea.",
            ]),
            ("p", "And there are <strong>mixed dysbioses</strong>, where two or even three of "
                  "these gases coexist. It is no harder to treat: you simply need to know, so the "
                  "treatment can be adapted."),
            ("img", "sibo-legumes.jpg", "A fresh, colourful vegetable salad on a wooden table"),
            ("h2", "Signs that go beyond the gut"),
            ("p", "An imbalance of the flora is not limited to digestion. It often comes with "
                  "fatigue, brain fog, energy slumps after meals, sugar cravings, disturbed sleep, "
                  "irritability, sometimes drier skin or hair loss. It can also sustain "
                  "<strong>deficiencies</strong> (iron and ferritin, vitamin B12, zinc): the "
                  "micro-organisms in excess consume these nutrients and hinder their absorption, "
                  "a loop that feeds the fatigue."),
            ("h2", "How we confirm it: the breath test"),
            ("p", "The breath test is simple and non-invasive. You swallow a sugar, then breathe "
                  "into small tubes every 20 minutes for about two hours; the exhaled hydrogen and "
                  "methane are measured. This makes it possible to tell a SIBO from an IMO, and to "
                  "locate where the imbalance lies. It can be done at home or in a centre; a "
                  "prescription from your GP allows partial reimbursement."),
            ("callout", "Good to know: a reaction right at the end of the test points rather to "
                        "<strong>colonic fermentation</strong> (in the colon) than to a SIBO of "
                        "the small intestine, a nuance that changes how the result is read."),
            ("h2", "What can be done (and it is not a diet for life)"),
            ("p", "The good news is that it can be worked on, step by step:"),
            ("ul", [
                "<strong>A three-phase low-FODMAP diet</strong>: an elimination phase (about 4 "
                "weeks), then a reintroduction phase (4 to 6 weeks), then personalisation. "
                "Important: gluten is often not the real culprit, the <em>fructans</em> are. That "
                "is why sourdough bread is often well tolerated.",
                "<strong>Treatment to rebalance the flora</strong>: depending on the type of "
                "imbalance and always in liaison with your doctor, this may be herbal medicine or "
                "targeted antibiotics, followed by probiotics to rebuild a balanced flora.",
                "<strong>Work on the gut-brain axis</strong>: stimulating the vagus nerve, "
                "breathing (heart coherence), slower chewing, an overnight fast of about 12 hours. "
                "Simple steps, but ones that make a big difference.",
            ]),
            ("img", "sibo-pain-levain.jpg", "A slice of crusty sourdough bread on a wooden board"),
            ("p", "The goal is never to restrict for life, but to identify your true triggers so "
                  "you can widen your diet again with confidence."),
            ("h2", "In short"),
            ("p", "An « irritable bowel » is neither a fate nor a dead end. Behind the label often "
                  "hides an imbalance that can be objectified with the breath test, then corrected "
                  "step by step."),
        ]
    meta["hero"] = "hero-sibo.jpg"
    return meta, blocs


def article_endometriose(lang):
    """Contenu de l'article Endométriose (Partie I), FR + EN. Texte de Valentine, adapté grand public."""
    if lang == "fr":
        meta = {
            "chemin": "/blog/endometriose-et-alimentation/",
            "jumelle": "/en/blog/endometriosis-and-diet/",
            "titre": "Endométriose et alimentation : par où commencer ?",
            "desc": ("Endométriose et alimentation : les bases d'une assiette méditerranéenne "
                     "anti-inflammatoire, les régimes d'exclusion à éviter et le rôle des compléments."),
            "h1": "Endométriose et alimentation : par où commencer ?",
            "date_iso": "2026-12-22", "date_aff": "22 décembre 2026",
            "lede": ("L'endométriose est une maladie gynécologique chronique, inflammatoire et "
                     "œstrogéno-dépendante, dont les symptômes varient beaucoup d'une femme à "
                     "l'autre. Et si l'alimentation pouvait aider à soutenir votre organisme au "
                     "quotidien ?"),
            "hero_alt": "Une femme sereine en extérieur, dans une lumière douce et naturelle",
            "cta_titre": "Vous vivez avec l'endométriose ?",
            "cta_texte": ("Un accompagnement personnalisé peut vous aider à adapter votre "
                          "alimentation à vos symptômes, sans restriction inutile, et à retrouver "
                          "du confort au quotidien."),
            "cta_bouton": "Prendre rendez‑vous",
            "disclaimer": "Cet article est informatif et ne remplace pas un avis médical personnalisé.",
            "auteur_url": "/a-propos/",
            "faq_titre": "Questions fréquentes",
            "faq": [
                ("L'alimentation peut-elle guérir l'endométriose ?",
                 "Non. Aucune alimentation ne guérit l'endométriose. Une alimentation adaptée, de "
                 "type méditerranéen anti-inflammatoire, peut toutefois participer au bien-être "
                 "général et aider à apaiser certains symptômes, dans une logique de confort et de "
                 "prévention."),
                ("Quelle alimentation privilégier en cas d'endométriose ?",
                 "Une base méditerranéenne : beaucoup de légumes et de fruits, de bonnes graisses "
                 "(huile d'olive, poissons gras, oléagineux), des féculents complets et des "
                 "légumineuses, en cuisinant maison et en limitant les produits ultra-transformés, "
                 "les sucres ajoutés et l'alcool."),
                ("Faut-il arrêter le gluten ou le lactose en cas d'endométriose ?",
                 "Pas sans diagnostic. En l'absence d'intolérance ou de maladie avérée, supprimer "
                 "le gluten ou le lactose n'a pas d'efficacité démontrée et peut appauvrir "
                 "l'alimentation. Mieux vaut en parler à un diététicien avant toute exclusion."),
                ("Les compléments alimentaires sont-ils utiles contre l'endométriose ?",
                 "À ce jour, aucun complément n'a prouvé de bénéfice constant sur la douleur. "
                 "Oméga-3, vitamine D, magnésium, curcumine ou probiotiques agissent surtout sur "
                 "des marqueurs de l'inflammation. Tout complément doit être décidé avec un "
                 "professionnel de santé."),
            ],
        }
        blocs = [
            ("p", "L'alimentation suscite aujourd'hui un intérêt croissant dans le cadre de "
                  "l'endométriose : plusieurs mécanismes impliqués (inflammation chronique, stress "
                  "oxydatif, métabolisme des œstrogènes, microbiote intestinal) pourraient être "
                  "influencés par nos habitudes alimentaires."),
            ("p", "Sans permettre de guérir la maladie, une alimentation adaptée peut participer "
                  "au bien-être général et aider à apaiser les symptômes digestifs parfois "
                  "associés. Les principes présentés ici ne relèvent donc pas d'une démarche "
                  "thérapeutique, mais de <strong>confort et de prévention</strong>."),
            ("h2", "Le socle : une alimentation méditerranéenne « anti-inflammatoire »"),
            ("p", "L'objectif n'est pas de suivre un régime strict, mais d'adopter une alimentation "
                  "équilibrée et protectrice, qui aide à réguler les mécanismes inflammatoires de "
                  "l'organisme."),
            ("img", "sibo-legumes.jpg", "Une salade de légumes frais et colorés sur une table en bois"),
            ("h3", "Un bon rythme alimentaire"),
            ("ul", [
                "3 repas principaux à heures régulières ; au besoin, 1 à 3 collations saines "
                "(fruits, laitages, fruits à coque non salés, non sucrés et non grillés).",
                "Planifiez vos repas à l'avance pour limiter les choix impulsifs et de moindre qualité.",
                "Mangez au calme, lentement, à table et sans écran, en prenant le temps de bien mâcher.",
            ]),
            ("h3", "Les bonnes graisses à privilégier"),
            ("ul", [
                "Pour la cuisson : huile d'olive, de tournesol « oléique » ou d'arachide.",
                "À froid : colza, cameline, noix, chanvre, lin, ou un mélange d'huiles.",
                "Noix, amandes, noisettes, pistaches, graines et purées d'oléagineux "
                "(non sucrées, non salées, non grillées).",
                "L'avocat.",
                "Poissons et fruits de mer : au moins 200 g par semaine, dont 1 fois du poisson "
                "gras (sardine, hareng, maquereau, saumon…).",
                "Volaille sans la peau (poulet, dinde) et lapin.",
            ]),
            ("h3", "Les graisses à réduire"),
            ("ul", [
                "Limitez les viandes rouges à environ 300 g par semaine, surtout les morceaux "
                "gras ; préférez poisson, volaille sans peau, lapin, et des alternatives végétales "
                "non transformées (tofu, tempeh, seitan, légumineuses).",
                "Choisissez des laitages demi-écrémés ou écrémés, et limitez les fromages à plus "
                "de 30 g de matière grasse pour 100 g.",
                "Évitez les huiles tropicales (coco, palme), le beurre cuit, le saindoux et les "
                "margarines solides.",
                "Limitez fortement les plats préparés, sauces industrielles, biscuits, "
                "viennoiseries, fritures et charcuteries transformées.",
                "Limitez les aliments riches en cholestérol (abats, jaunes d'œufs) : 7 œufs "
                "maximum par semaine, de préférence enrichis en oméga-3.",
            ]),
            ("h3", "Fibres et antioxydants, en quantité"),
            ("img", "orange-sanguine.jpg", "Une orange sanguine pelée et un jus frais sur une planche en bois"),
            ("ul", [
                "2 portions de fruits frais par jour (environ 250 g), de préférence locaux et de saison.",
                "Des légumes au moins 2 fois par jour (au minimum 300 g), locaux et de saison.",
                "Des légumineuses au moins 2 fois par semaine (lentilles, pois chiches, pois "
                "cassés, fèves, haricots secs).",
                "Des féculents complets (pain complet, avoine, riz complet, boulgour, quinoa, "
                "pâtes complètes…), au moins un produit complet par jour.",
                "Une poignée (20 à 30 g) de fruits à coque et/ou de graines chaque jour.",
            ]),
            ("h3", "Les bons réflexes au quotidien"),
            ("ul", [
                "Cuisinez le plus souvent maison, à base d'aliments bruts (frais ou surgelés non préparés).",
                "Hydratez-vous : 1 à 2 litres d'eau par jour.",
                "Évitez les boissons sucrées ou édulcorées (sodas, boissons énergisantes, jus, sirops).",
                "Limitez les sucres ajoutés et, pour votre santé, évitez l'alcool.",
            ]),
            ("h2", "Attention aux régimes d'exclusion inutiles"),
            ("p", "Sans gluten, sans lactose, exclusions sur base de prises de sang… ces régimes "
                  "sont souvent présentés comme bénéfiques pour l'endométriose. Pourtant, en "
                  "l'absence d'une intolérance ou d'une maladie diagnostiquée, leur efficacité "
                  "n'est pas démontrée. Ces restrictions compliquent inutilement l'alimentation, "
                  "réduisent sa diversité, augmentent le risque de carences, et peuvent générer "
                  "stress, frustration et une relation plus difficile avec la nourriture."),
            ("h2", "Compléments alimentaires : des promesses souvent exagérées"),
            ("p", "De nombreux compléments sont proposés aux femmes atteintes d'endométriose. À ce "
                  "jour, il n'existe pas de preuve scientifique solide de leurs bénéfices. "
                  "Oméga-3, vitamine D, magnésium, curcumine, probiotiques : les données montrent "
                  "surtout un effet sur les marqueurs de l'inflammation, pas de bénéfice constant "
                  "sur la douleur, et les dosages efficaces ne sont pas établis."),
            ("callout", "À retenir : un complément ne remplace ni un traitement ni une "
                        "alimentation adaptée. Forme, dose et durée se décident toujours avec un "
                        "professionnel de santé formé, en tenant compte de vos traitements et de "
                        "vos besoins réels."),
            ("h2", "En résumé"),
            ("p", "Pas de régime miracle ni d'interdits à vie. Une base méditerranéenne, riche en "
                  "végétaux, en bonnes graisses et en fibres, cuisinée maison, suffit à soutenir "
                  "votre organisme, dans une logique de confort et de prévention. Avant toute "
                  "exclusion ou complément, parlez-en à votre médecin ou à votre diététicien."),
        ]
    else:
        meta = {
            "chemin": "/en/blog/endometriosis-and-diet/",
            "jumelle": "/blog/endometriose-et-alimentation/",
            "titre": "Endometriosis and diet: where to start?",
            "desc": ("Endometriosis and diet: the basics of an anti-inflammatory Mediterranean "
                     "plate, the exclusion diets to avoid and the real role of supplements."),
            "h1": "Endometriosis and diet: where to start?",
            "date_iso": "2026-12-22", "date_aff": "22 December 2026",
            "lede": ("Endometriosis is a chronic, inflammatory and oestrogen-dependent "
                     "gynaecological condition, whose symptoms vary widely from one woman to "
                     "another. What if the way you eat could help support your body day to day?"),
            "hero_alt": "A calm woman outdoors in soft, natural light",
            "cta_titre": "Living with endometriosis?",
            "cta_texte": ("Personalised support can help you adapt your diet to your symptoms, "
                          "without needless restriction, and regain comfort day to day."),
            "cta_bouton": "Book an appointment",
            "disclaimer": "This article is informational and does not replace personalised medical advice.",
            "auteur_url": "/en/about/",
            "faq_titre": "Frequently asked questions",
            "faq": [
                ("Can diet cure endometriosis?",
                 "No. No diet cures endometriosis. An appropriate diet, of the anti-inflammatory "
                 "Mediterranean type, can however support your general wellbeing and help ease "
                 "some symptoms, within a logic of comfort and prevention."),
                ("What should I eat with endometriosis?",
                 "A Mediterranean base: plenty of vegetables and fruit, good fats (olive oil, oily "
                 "fish, nuts and seeds), wholegrain starches and legumes, cooking at home and "
                 "limiting ultra-processed foods, added sugars and alcohol."),
                ("Should I give up gluten or lactose with endometriosis?",
                 "Not without a diagnosis. Without a proven intolerance or condition, cutting out "
                 "gluten or lactose has no demonstrated benefit and can impoverish your diet. It "
                 "is better to speak to a dietitian before any exclusion."),
                ("Are food supplements useful for endometriosis?",
                 "To date, no supplement has shown a consistent benefit on pain. Omega-3, vitamin "
                 "D, magnesium, curcumin or probiotics mainly act on markers of inflammation. Any "
                 "supplement should be decided with a health professional."),
            ],
        }
        blocs = [
            ("p", "Diet is attracting growing interest in the context of endometriosis: several "
                  "mechanisms involved (chronic inflammation, oxidative stress, oestrogen "
                  "metabolism, the gut microbiome) could be influenced by our eating habits."),
            ("p", "Without curing the disease, a suitable diet can support general wellbeing and "
                  "help ease the digestive symptoms sometimes associated with it. The principles "
                  "presented here are therefore not a therapeutic approach, but one of "
                  "<strong>comfort and prevention</strong>."),
            ("h2", "The foundation: an anti-inflammatory Mediterranean diet"),
            ("p", "The goal is not to follow a strict diet, but to adopt a balanced, protective "
                  "way of eating that helps regulate the body's inflammatory mechanisms."),
            ("img", "sibo-legumes.jpg", "A fresh, colourful vegetable salad on a wooden table"),
            ("h3", "A good eating rhythm"),
            ("ul", [
                "3 main meals at regular times; if needed, 1 to 3 healthy snacks (fruit, dairy, "
                "nuts that are unsalted, unsweetened and unroasted).",
                "Plan your meals ahead to limit impulsive, lower-quality choices.",
                "Eat calmly, slowly, at the table and without screens, taking time to chew well.",
            ]),
            ("h3", "The good fats to favour"),
            ("ul", [
                "For cooking: olive oil, high-oleic sunflower oil or groundnut oil.",
                "Cold (dressings): rapeseed, camelina, walnut, hemp, flaxseed, or a blend of oils.",
                "Walnuts, almonds, hazelnuts, pistachios, seeds and nut butters (unsweetened, "
                "unsalted, unroasted).",
                "Avocado.",
                "Fish and seafood: at least 200 g a week, including oily fish once (sardine, "
                "herring, mackerel, salmon…).",
                "Poultry without the skin (chicken, turkey) and rabbit.",
            ]),
            ("h3", "The fats to cut back on"),
            ("ul", [
                "Limit red meat to about 300 g a week, especially fatty cuts; prefer fish, "
                "skinless poultry, rabbit, and unprocessed plant alternatives (tofu, tempeh, "
                "seitan, legumes).",
                "Choose semi-skimmed or skimmed dairy, and limit cheeses with more than 30 g of "
                "fat per 100 g.",
                "Avoid tropical oils (coconut, palm), cooked butter, lard and solid margarines.",
                "Strongly limit ready meals, industrial sauces, biscuits, pastries, fried foods "
                "and processed deli meats.",
                "Limit foods high in cholesterol (offal, egg yolks): 7 eggs a week at most, "
                "ideally enriched with omega-3.",
            ]),
            ("h3", "Fibre and antioxidants, in plenty"),
            ("img", "orange-sanguine.jpg", "A peeled blood orange and a fresh juice on a wooden board"),
            ("ul", [
                "2 portions of fresh fruit a day (about 250 g), ideally local and seasonal.",
                "Vegetables at least twice a day (at least 300 g), local and seasonal.",
                "Legumes at least twice a week (lentils, chickpeas, split peas, broad beans, "
                "dried beans).",
                "Wholegrain starches (wholemeal bread, oats, brown rice, bulgur, quinoa, "
                "wholewheat pasta…), at least one wholegrain food a day.",
                "A handful (20 to 30 g) of nuts and/or seeds each day.",
            ]),
            ("h3", "Everyday good habits"),
            ("ul", [
                "Cook at home as often as possible, from whole foods (fresh or plain frozen).",
                "Stay hydrated: 1 to 2 litres of water a day.",
                "Avoid sugary or sweetened drinks (sodas, energy drinks, juices, syrups).",
                "Limit added sugars and, for your health, avoid alcohol.",
            ]),
            ("h2", "Beware of needless exclusion diets"),
            ("p", "Gluten-free, lactose-free, exclusions based on blood tests… these diets are "
                  "often presented as beneficial for endometriosis. Yet, without a diagnosed "
                  "intolerance or condition, their effectiveness is not demonstrated. These "
                  "restrictions needlessly complicate eating, reduce its diversity, increase the "
                  "risk of deficiencies, and can create stress, frustration and a more difficult "
                  "relationship with food."),
            ("h2", "Food supplements: often overblown promises"),
            ("p", "Many supplements are offered to women with endometriosis. To date, there is no "
                  "solid scientific proof of their benefits. Omega-3, vitamin D, magnesium, "
                  "curcumin, probiotics: the data mainly show an effect on markers of "
                  "inflammation, no consistent benefit on pain, and effective doses are not "
                  "established."),
            ("callout", "Keep in mind: a supplement replaces neither treatment nor a suitable "
                        "diet. Form, dose and duration should always be decided with a trained "
                        "health professional, taking your treatments and real needs into account."),
            ("h2", "In short"),
            ("p", "No miracle diet and no lifelong bans. A Mediterranean base, rich in plants, "
                  "good fats and fibre, cooked at home, is enough to support your body, within a "
                  "logic of comfort and prevention. Before any exclusion or supplement, speak to "
                  "your doctor or dietitian."),
        ]
    meta["hero"] = "femme-nature.jpg"
    return meta, blocs


# Liste des articles (du plus récent au plus ancien), pour l'index du blog.
ARTICLES = [article_endometriose, article_sibo]


def rendre_blocs(blocs, haut):
    out = []
    for b in blocs:
        if b[0] == "h2":
            out.append(f'    <h2 style="margin:2.6rem 0 .8rem;font-size:clamp(1.5rem,2.6vw,1.9rem)">{b[1]}</h2>')
        elif b[0] == "h3":
            out.append(f'    <h3 style="margin:2rem 0 .6rem;font-size:clamp(1.2rem,2.1vw,1.45rem);color:#2F3A33">{b[1]}</h3>')
        elif b[0] == "p":
            out.append(f'    <p style="color:#39433C;line-height:1.8;margin:0 0 1.1rem">{b[1]}</p>')
        elif b[0] == "ul":
            items = "\n".join(
                f'      <li style="margin:.6rem 0;padding-left:.3rem;line-height:1.75;color:#39433C">{it}</li>'
                for it in b[1])
            out.append(f'    <ul style="margin:0 0 1.3rem;padding-left:1.2rem">\n{items}\n    </ul>')
        elif b[0] == "callout":
            out.append(f'    <p style="margin:1.6rem 0;padding:1.1rem 1.3rem;background:#E8EEE6;'
                       f'border-left:3px solid #8FA68E;border-radius:6px;line-height:1.7;'
                       f'color:#39433C">{b[1]}</p>')
        elif b[0] == "img":
            out.append(f'    <img src="{haut}assets/{b[1]}" alt="{b[2]}" loading="lazy" '
                       f'decoding="async" width="1600" height="1067" style="width:100%;'
                       f'height:clamp(220px,32vw,380px);object-fit:cover;object-position:center;'
                       f'border-radius:10px;display:block;margin:1.8rem 0;background:#E8EEE6">')
    return "\n".join(out)


def article_json(meta, lang):
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": meta["h1"],
        "description": meta["desc"],
        "image": f"{SITE}/assets/{meta['hero']}",
        "datePublished": meta["date_iso"],
        "dateModified": meta["date_iso"],
        "inLanguage": "fr-BE" if lang == "fr" else "en",
        "author": {"@type": "Person", "name": "Valentine Verdin",
                   "jobTitle": "Diététicienne-nutritionniste" if lang == "fr"
                   else "Dietitian-nutritionist",
                   "url": SITE + meta["auteur_url"]},
        "publisher": {"@type": "Organization", "name": IDENTITE["societe"]},
        "about": [
            {"@type": "MedicalCondition", "name": "SIBO"},
            {"@type": "MedicalCondition",
             "name": "Syndrome de l'intestin irritable" if lang == "fr"
             else "Irritable bowel syndrome"},
        ],
        "keywords": ("SIBO, IMO, SII, syndrome de l'intestin irritable, FODMAP, microbiote, "
                     "test respiratoire, ballonnements" if lang == "fr"
                     else "SIBO, IMO, IBS, irritable bowel syndrome, FODMAP, gut microbiome, "
                     "breath test, bloating"),
        "mainEntityOfPage": f"{SITE}{meta['chemin']}",
    }, ensure_ascii=False, indent=2)


def faq_json(meta, lang):
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": "fr-BE" if lang == "fr" else "en",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in meta["faq"]
        ],
    }, ensure_ascii=False, indent=2)


def page_article(fabrique, lang):
    meta, blocs = fabrique(lang)
    prof = 2 if lang == "fr" else 3
    haut = "../" * prof
    retour = "../"            # l'index du blog est le dossier parent
    retour_txt = "← Tous les articles" if lang == "fr" else "← All articles"
    par = "Par" if lang == "fr" else "By"
    faq_items = "\n".join(
        f'    <h3 style="margin:1.9rem 0 .5rem;font-size:1.15rem;color:#2F3A33">{q}</h3>\n'
        f'    <p style="color:#39433C;line-height:1.8;margin:0 0 .4rem">{a}</p>'
        for q, a in meta["faq"])
    extra = bloc_json(article_json(meta, lang)) + bloc_json(faq_json(meta, lang))
    html = tete(lang, meta["titre"], meta["desc"], meta["chemin"], meta["jumelle"], prof, extra)
    html += entete(lang, prof, meta["jumelle"])
    html += f"""<main>
<article>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct" style="max-width:800px">
    <p style="margin:0 0 1rem"><a href="{retour}" class="navlink" style="color:#B46A44;font-weight:600">{retour_txt}</a></p>
    <h1 style="margin:0;font-size:clamp(1.9rem,4vw,2.9rem);line-height:1.15">{meta['h1']}</h1>
    <p style="margin:1.1rem 0 0;color:#8A7E6B;font-size:.95rem">{par} Valentine Verdin · <time datetime="{meta['date_iso']}">{meta['date_aff']}</time></p>
    <p class="lede" style="margin-top:1.4rem">{meta['lede']}</p>
    <img src="{haut}assets/{meta['hero']}" alt="{meta['hero_alt']}" loading="eager"
         decoding="async" width="1600" height="1067" style="width:100%;
         height:clamp(240px,34vw,440px);object-fit:cover;object-position:center;
         border-radius:12px;display:block;margin:1.8rem 0 0;background:#E8EEE6">
  </div>
</section>

<section style="width:100%;background:#FBF8F1;border-top:1px solid #E6DECB">
  <div class="wrap sct" style="max-width:720px">
{rendre_blocs(blocs, haut)}
  </div>
</section>

<section style="width:100%;background:#F6F1E9;border-top:1px solid #E6DECB">
  <div class="wrap sct" style="max-width:720px">
    <h2 style="margin:0 0 .4rem;font-size:clamp(1.5rem,2.8vw,2rem)">{meta['faq_titre']}</h2>
{faq_items}
  </div>
</section>

<section style="width:100%;background:#2F3A33;color:#F2ECDF">
  <div class="wrap sct" style="max-width:720px">
    <h2 style="margin:0;font-size:clamp(1.6rem,3vw,2.2rem);color:#F6F1E9">{meta['cta_titre']}</h2>
    <p style="margin-top:1rem;line-height:1.7;color:#D8D2C4">{meta['cta_texte']}</p>
    <a href="{RDV}" class="btn btn-primary" rel="noopener" target="_blank" style="margin-top:1.8rem;background:#E0A684;color:#2F3A33">{meta['cta_bouton']}</a>
    <p style="margin-top:2rem;font-size:.85rem;color:#9FA79B;font-style:italic">{meta['disclaimer']}</p>
  </div>
</section>
</article>
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return meta["chemin"], html


def page_blog(lang):
    prof = 1 if lang == "fr" else 2
    haut = "../" * prof
    if lang == "fr":
        chemin, jumelle = "/blog/", "/en/blog/"
        titre = "Blog, Valentine Verdin, diététicienne à Bruxelles"
        desc = ("Articles de Valentine Verdin, diététicienne-nutritionniste à Bruxelles, sur les "
                "troubles digestifs, le SIBO, le SII, le microbiote et la santé de la femme.")
        h1 = "Le blog"
        intro = ("Des articles clairs et pratiques sur la digestion, le microbiote et la santé "
                 "de la femme, pour mieux comprendre votre corps et savoir quoi faire.")
        lire = "Lire l'article →"
    else:
        chemin, jumelle = "/en/blog/", "/blog/"
        titre = "Blog, Valentine Verdin, dietitian in Brussels"
        desc = ("Articles by Valentine Verdin, dietitian-nutritionist in Brussels, on digestive "
                "disorders, SIBO, IBS, the microbiome and women's health in everyday life.")
        h1 = "The blog"
        intro = ("Clear, practical articles on digestion, the gut microbiome and women's health, "
                 "to help you understand your body and know what to do.")
        lire = "Read the article →"

    cartes = []
    for fabrique in ARTICLES:
        meta, _ = fabrique(lang)
        cartes.append(f"""      <article class="card" style="flex:1 1 320px;min-width:0;max-width:420px;padding:0;overflow:hidden">
        <a href="{meta['chemin'].split('/')[-2]}/" style="display:block">
          <img src="{haut}assets/{meta['hero']}" alt="{meta['hero_alt']}" loading="lazy" decoding="async" width="1600" height="1067" style="width:100%;height:200px;object-fit:cover;display:block;background:#E8EEE6">
        </a>
        <div style="padding:1.3rem 1.4rem 1.5rem">
          <p style="margin:0 0 .5rem;color:#8A7E6B;font-size:.82rem"><time datetime="{meta['date_iso']}">{meta['date_aff']}</time></p>
          <h2 style="margin:0;font-size:1.2rem;line-height:1.3"><a href="{meta['chemin'].split('/')[-2]}/" style="color:#2F3A33;text-decoration:none">{meta['h1']}</a></h2>
          <p style="margin:.7rem 0 1.1rem;color:#4A544C;line-height:1.6;font-size:.95rem">{meta['desc']}</p>
          <a href="{meta['chemin'].split('/')[-2]}/" class="navlink" style="color:#B46A44;font-weight:600">{lire}</a>
        </div>
      </article>""")

    import json
    blog_json = json.dumps({
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Valentine Verdin",
        "url": f"{SITE}{chemin}",
        "inLanguage": "fr-BE" if lang == "fr" else "en",
        "blogPost": [{"@type": "BlogPosting", "headline": m["h1"],
                      "url": f"{SITE}{m['chemin']}", "datePublished": m["date_iso"]}
                     for m in (f(lang)[0] for f in ARTICLES)],
    }, ensure_ascii=False, indent=2)

    extra = bloc_json(blog_json)
    html = tete(lang, titre, desc, chemin, jumelle, prof, extra)
    html += entete(lang, prof, jumelle)
    html += f"""<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">{h1}</h1>
    <p class="lede" style="margin-top:1.2rem;max-width:62ch">{intro}</p>
    <div style="margin-top:2.6rem;display:flex;flex-wrap:wrap;gap:1.8rem">
{chr(10).join(cartes)}
    </div>
  </div>
</section>
</main>
{barre_mobile(lang, prof)}"""
    html += pied(lang, prof)
    return chemin, html


# Anciennes adresses (vestiges d'un ancien lien interne) redirigées vers la bonne page.
REDIRECTIONS = {
    "/book-an-appointment/": "/en/book-an-appointment/",
    "/how-it-works-fees/": "/en/how-it-works-fees/",
    "/about/": "/en/about/",
}


def page_redirection(cible):
    url = SITE + cible
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex">\n'
        "<title>Redirection</title>\n"
        f'<link rel="canonical" href="{url}">\n'
        f'<meta http-equiv="refresh" content="0; url={url}">\n'
        f'<script>location.replace("{url}");</script>\n'
        "</head>\n<body>\n"
        f'<p>This page has moved. <a href="{url}">Continue to this page</a>.</p>\n'
        "</body>\n</html>\n"
    )


def page_404():
    titre = "Page introuvable, Valentine Verdin"
    desc = ("Cette page n'existe pas, ou bien elle a été déplacée. Retournez à l'accueil du site de "
            "Valentine Verdin, diététicienne-nutritionniste à Bruxelles.")
    html = tete("fr", titre, desc, "/404.html", "/en/", 0,
                '<meta name="robots" content="noindex">\n')
    html += entete("fr", 0, "/en/")
    html += """<main>
<section style="width:100%;background:#F6F1E9">
  <div class="wrap sct">
    <h1 style="margin:0;font-size:clamp(2rem,4.2vw,3.2rem)">Cette page n'existe pas</h1>
    <p class="lede" style="margin-top:1.2rem;max-width:58ch">Le lien est peut-être erroné, ou la page a été déplacée.<br><span lang="en">This page does not exist. The link may be wrong, or the page has moved.</span></p>
    <div style="margin-top:2rem;display:flex;flex-wrap:wrap;gap:.9rem">
      <a href="/" class="btn btn-primary">Retour à l'accueil</a>
      <a href="/en/" class="btn btn-ghost" hreflang="en" lang="en">Back to the English home page</a>
      <a href="/rendez-vous/" class="btn btn-ghost">Prendre rendez‑vous</a>
    </div>
  </div>
</section>
</main>
"""
    html += pied("fr", 0)
    return "/404.html", html


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="12" fill="#2F3A33"/>
  <text x="32" y="44" font-family="Georgia, serif" font-size="34" fill="#F6F1E9"
        text-anchor="middle">V</text>
</svg>
"""

CSS_BARRE = """
/* Bouton de rendez-vous fixé en bas de l'écran, sur téléphone uniquement. */
.barre-rdv{display:none}
@media (max-width:640px){
  .barre-rdv{display:block;position:fixed;left:0;right:0;bottom:0;z-index:50;
    padding:.7rem 1rem calc(.7rem + env(safe-area-inset-bottom));
    background:rgba(246,241,233,.96);border-top:1px solid #E2DAC8}
  body{padding-bottom:5rem}
}
"""


def sitemap(chemins):
    urls = "\n".join(
        f"  <url><loc>{SITE}{c}</loc></url>" for c in chemins)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.w3.org/1999/xhtml/sitemap/0.9" '
            'xmlns:default="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{urls}\n</urlset>\n")


def ecrire(chemin, contenu):
    if chemin.endswith(".html") and not chemin.endswith("/404.html"):
        dest = os.path.join(RACINE, chemin.lstrip("/"))
    elif chemin.endswith("/"):
        dest = os.path.join(RACINE, chemin.strip("/"), "index.html")
    else:
        dest = os.path.join(RACINE, chemin.lstrip("/"))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(contenu)
    return dest


def main():
    produites = []
    for fabrique in (page_tarifs, page_rdv, page_contact, page_apropos, page_blog):
        for lang in ("fr", "en"):
            chemin, html = fabrique(lang)
            produites.append((chemin, ecrire(chemin, html)))
    for article in ARTICLES:
        for lang in ("fr", "en"):
            chemin, html = page_article(article, lang)
            produites.append((chemin, ecrire(chemin, html)))
    chemin, html = page_404()
    produites.append((chemin, ecrire(chemin, html)))

    for ancienne, cible in REDIRECTIONS.items():
        produites.append((ancienne, ecrire(ancienne, page_redirection(cible))))

    open(os.path.join(RACINE, "favicon.svg"), "w", encoding="utf-8").write(FAVICON)

    css = os.path.join(RACINE, "styles.css")
    contenu = open(css, encoding="utf-8").read()
    if ".barre-rdv" not in contenu:
        open(css, "a", encoding="utf-8").write(CSS_BARRE)

    for chemin, dest in produites:
        print(f"  {chemin:36s} -> {os.path.relpath(dest, RACINE)}")
    print(f"\n{len(produites)} pages écrites, plus favicon.svg et le bouton mobile.")


if __name__ == "__main__":
    main()
