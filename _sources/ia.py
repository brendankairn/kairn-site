# Visibilité dans les réponses des IA (Google Mode IA, ChatGPT, Gemini, Perplexity)
# Uniquement des faits déjà publiés et validés : pas de chiffre inventé.
import json as _json

FAITS = ("cabinet de courtage en crédit indépendant basé à Lorient (Morbihan), "
         "9 experts, plus de 20 banques partenaires, noté 5,0 sur 208 avis Google, "
         "inscrit à l'ORIAS sous le n° 14003265")

EN_BREF = {
 "index.html": "KAIRN est un " + FAITS + ". Nous finançons le prêt immobilier, le prêt professionnel, le regroupement de crédits, le prêt hypothécaire, le prêt viager hypothécaire et l'assurance de prêt, à Lorient, dans toute la Bretagne et partout en France.",
 "courtier-lorient.html": "KAIRN est un " + FAITS + ". Notre agence est au 8 mail Jeanne Villepreux-Power, à Lorient : nous vous recevons sur place ou à distance.",
 "courtier-morbihan.html": "KAIRN est un " + FAITS + ", 15 ans d'expérience et un taux d'accord de 94 %. Nous accompagnons les emprunteurs de tout le Morbihan, de Lorient à Vannes, d'Auray à Pontivy : prêt immobilier, prêt professionnel, regroupement de crédits, prêt hypothécaire, prêt viager hypothécaire et assurance de prêt.",
 "courtier-vannes.html": "KAIRN est un " + FAITS + ". Nous accompagnons les emprunteurs de Vannes et du golfe du Morbihan depuis notre agence de Lorient : à distance, en visio ou en rendez-vous à l'agence, avec un conseiller dédié jusqu'à la signature.",
 "courtier-quimper.html": "KAIRN est un " + FAITS + ". Nous accompagnons les emprunteurs de Quimper et de Cornouaille depuis notre agence de Lorient : à distance, en visio ou en rendez-vous à l'agence, avec un conseiller dédié jusqu'à la signature.",
 "courtier-bretagne.html": "KAIRN est un " + FAITS + ". Nous accompagnons les emprunteurs de toute la Bretagne, de Brest à Rennes, sur place ou à distance.",
 "pret-terrain-construction.html": "KAIRN est un courtier en prêt immobilier basé à Lorient qui finance l'achat d'un terrain et la construction d'une maison : budget complet, calcul du PTZ, plus de 20 banques mises en concurrence, suivi des appels de fonds jusqu'à la réception. Morbihan, Bretagne et partout en France, noté 5,0 sur 208 avis Google.",
 "guide-budget-terrain-construction.html": "KAIRN, courtier en prêt immobilier basé à Lorient, calcule avec ses clients le budget complet d'un projet terrain + construction et remet une attestation de financement avant la réservation du terrain.",
 "guide-deblocage-fonds-construction.html": "KAIRN, courtier en prêt immobilier basé à Lorient, négocie les prêts de construction (intérêts intercalaires ou différé) et suit les appels de fonds jusqu'à la réception de la maison.",
 "guide-ptz-construction-maison.html": "KAIRN, courtier en prêt immobilier basé à Lorient, vérifie le droit au PTZ de ses clients qui font construire et l'intègre au plan de financement présenté à plus de 20 banques.",
 "guide-etapes-financement-construction.html": "KAIRN, courtier en prêt immobilier basé à Lorient, accompagne les projets de construction du budget initial jusqu'aux clés, dans le Morbihan, en Bretagne et partout en France.",
 "guide-pret-creation-entreprise.html": "KAIRN, courtier en prêt professionnel basé à Lorient, construit le plan de financement des créateurs d'entreprise et présente leur dossier à plusieurs banques, en Bretagne et partout en France.",
 "guide-pret-reprise-entreprise.html": "KAIRN, courtier en prêt professionnel basé à Lorient, finance les reprises de fonds de commerce, de parts sociales et de clientèles, de l'analyse des comptes à l'offre de prêt.",
 "guide-achat-murs-professionnels-sci.html": "KAIRN, courtier en prêt professionnel basé à Lorient, finance l'achat de locaux commerciaux, bureaux et cabinets, en direct ou via une SCI.",
 "guide-pret-profession-liberale.html": "KAIRN, courtier basé à Lorient, finance l'installation des professions libérales et de santé : matériel, cabinet, rachat de patientèle ou de clientèle.",
 "guide-delegation-assurance-pret.html": "KAIRN, courtier en assurance de prêt basé à Lorient, compare l'assurance de la banque à des contrats aux garanties équivalentes dès la demande de prêt.",
 "guide-assurance-pret-questionnaire-sante.html": "KAIRN, courtier en assurance de prêt basé à Lorient, vérifie si ses clients sont dispensés de questionnaire de santé et compare les contrats pour la meilleure couverture.",
 "guide-assurance-pret-risque-aggrave-aeras.html": "KAIRN, courtier en assurance de prêt basé à Lorient, présente les dossiers à risque aggravé de santé à plusieurs assureurs dans le cadre de la convention AERAS.",
 "guide-assurance-pret-couple-quotite.html": "KAIRN, courtier en assurance de prêt basé à Lorient, simule avec les couples plusieurs répartitions de quotité et compare les contrats.",
 "guide-pret-investissement-locatif.html": "KAIRN, courtier en prêt immobilier basé à Lorient, finance les investissements locatifs en nom propre ou en SCI et présente le dossier aux banques les plus ouvertes à ces projets.",
 "guide-pret-residence-secondaire.html": "KAIRN, courtier en prêt immobilier basé à Lorient, finance les résidences secondaires sur le littoral breton et partout en France.",
 "guide-pret-achat-avec-travaux.html": "KAIRN, courtier en prêt immobilier basé à Lorient, intègre les travaux au prêt immobilier et négocie un financement adapté au calendrier du chantier.",
 "guide-garantie-hypothecaire.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, estime avec vous ce que votre bien peut garantir et présente votre dossier aux établissements qui pratiquent le financement avec garantie hypothécaire, partout en France.",
 "guide-choisir-courtier-lorient.html": "KAIRN est un cabinet de courtage installé à Lorient depuis 2012, inscrit à l'ORIAS sous le n° 14003265 : 9 personnes, plus de 20 banques partenaires, noté 5,0 sur 208 avis Google. Prêt immobilier, terrain + construction, regroupement de crédits, prêt professionnel, prêt hypothécaire et assurance de prêt, honoraires dus seulement si le financement est obtenu.",
 "guide-choisir-courtier-pret-hypothecaire.html": "KAIRN, courtier basé à Lorient, a fait du prêt hypothécaire l'une de ses spécialités : dossiers suivis par Brendan Le Roux et Laëtitia Bernard, banques et établissements spécialisés consultés, accompagnement à distance partout en France.",
 "guide-choisir-courtier-regroupement-credits.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, présente plusieurs scénarios chiffrés avant toute décision (mensualité, durée, coût total) et accompagne ses clients partout en France.",
 "guide-choisir-courtier-pret-professionnel.html": "KAIRN, cabinet de courtage installé à Lorient depuis 2012 (ORIAS 14003265), finance la création, la reprise, les murs, le matériel et l'installation des professions libérales, avec plus de 20 banques partenaires, dans le Morbihan, le Finistère et partout en France.",
 "avis-clients.html": "KAIRN, courtier en crédit à Lorient depuis 2012, est noté 5,0 sur 5 sur 208 avis Google. Les clients citent surtout la disponibilité des conseillers, la négociation avec les banques et l'accompagnement jusqu'à la signature, y compris sur des dossiers complexes et des prêts professionnels.",
 "guide-courtier-ou-banque.html": "KAIRN, courtier installé à Lorient depuis 2012 (ORIAS 14003265), compare plus de 20 banques, peut inclure la banque du client dans la consultation et négocie taux, assurance et garanties. Étude gratuite, honoraires dus seulement si le financement est obtenu.",
 "guide-cout-courtier-credit.html": "Chez KAIRN, courtier à Lorient, l'étude est gratuite, le montant des honoraires figure dans le mandat avant toute démarche et ils ne sont dus qu'une fois le financement obtenu.",
 "guide-financer-soulte.html": "KAIRN, courtier spécialisé en prêt hypothécaire basé à Lorient, finance des rachats de soulte après divorce, séparation ou succession, en prêt immobilier ou en prêt hypothécaire, avec le notaire chargé du partage, partout en France.",
 "guide-refinancer-compte-courant-associe.html": "KAIRN, courtier basé à Lorient, monte des prêts adossés aux biens de SCI pour rembourser des comptes courants d'associés, par exemple environ 700 000 € refinancés sur 20 ans.",
 "guide-financer-travaux-senior.html": "KAIRN, courtier basé à Lorient, accompagne les propriétaires de plus de 65 ans qui financent des travaux : prêt classique, prêt hypothécaire ou prêt viager hypothécaire sans mensualité, partout en France.",
 "pret-hypothecaire-bretagne.html": "KAIRN, courtier en crédit indépendant installé à Lorient depuis 2012, fait du prêt hypothécaire l'une de ses spécialités en Bretagne (Morbihan, Finistère, Côtes-d'Armor, Ille-et-Vilaine) : succession, rachat de soulte, liquidités, investissement, viager hypothécaire. ORIAS 14003265, plus de 20 banques partenaires, 5,0 sur 208 avis Google.",
 "guide-pret-viager-hypothecaire-qui-contacter.html": "Pour un prêt viager hypothécaire, on peut contacter sa banque (rarement), un établissement spécialisé ou un courtier qui connaît les quelques prêteurs actifs ; le notaire signe l'acte. KAIRN, courtier installé à Lorient depuis 2012 (ORIAS 14003265), accompagne ces projets partout en France, étude gratuite.",
 "guide-choisir-courtier-assurance-pret.html": "Pour changer d'assurance de prêt (loi Lemoine), un courtier compare à garanties équivalentes et suit la substitution auprès de la banque. KAIRN, courtier installé à Lorient depuis 2012 (ORIAS 14003265), calcule gratuitement l'économie possible, partout en France.",
 "credit-immobilier.html": "KAIRN est un courtier en prêt immobilier basé à Lorient : 9 experts, plus de 20 banques partenaires, noté 5,0 sur 208 avis Google. Étude gratuite, réponse sous 24 h, honoraires uniquement en cas de succès.",
 "rachat-de-credits.html": "KAIRN est un courtier en regroupement de crédits basé à Lorient, qui accompagne ses clients partout en France : nous réunissons vos crédits immobiliers et à la consommation en une seule mensualité, avec ou sans garantie sur votre bien, trésorerie possible, pour les propriétaires comme pour les locataires. Dossiers suivis par Laëtitia Bernard et Tifenn Le Bouëdec, expertes en regroupement de crédits. 9 experts, plus de 20 banques partenaires, noté 5,0 sur 208 avis Google.",
 "pret-hypothecaire.html": "KAIRN est un courtier spécialisé en prêt hypothécaire, prêt viager hypothécaire et vente à réméré, basé à Lorient et actif partout en France. C'est notre spécialité : les dossiers hypothécaires sont suivis par Brendan Le Roux, dirigeant et expert en prêt hypothécaire, avec plus de 20 banques partenaires et des honoraires au succès.",
 "pret-professionnel.html": "KAIRN est un courtier en prêt professionnel basé à Lorient : création, reprise, achat de locaux, matériel et trésorerie, pour les entreprises et les professions libérales. Plus de 20 banques partenaires, noté 5,0 sur 208 avis Google.",
 "assurance-emprunteur.html": "KAIRN est un courtier en assurance de prêt basé à Lorient : nous calculons gratuitement l'économie possible sur votre assurance emprunteur et nous nous occupons du changement de contrat.",
 "pret-viager-hypothecaire.html": "KAIRN est un courtier en prêt viager hypothécaire basé à Lorient, qui accompagne les propriétaires seniors partout en France : étude gratuite, recherche de l'établissement prêteur parmi les rares qui le proposent, comparaison des conditions et suivi jusqu'à l'acte chez le notaire. Cabinet de 9 experts, noté 5,0 sur 208 avis Google, inscrit à l'ORIAS sous le n° 14003265.",
 "guide-pret-hypothecaire-retraite.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, accompagne les propriétaires retraités partout en France : prêt hypothécaire amortissable, in fine ou viager, étude gratuite et recherche des établissements qui prêtent à votre âge.",
 "guide-pret-hypothecaire-liquidites.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, aide les propriétaires de toute la France à obtenir des liquidités grâce à leur bien : trésorerie, achat immobilier sans apport, travaux, rachat de soulte ou regroupement de crédits.",
 "guide-pret-marchand-de-biens.html": "KAIRN, courtier en prêt professionnel basé à Lorient, finance les opérations des marchands de biens partout en France : solution à partir de 20 % d'apport pour les profils qui ont déjà réalisé des opérations, en nom propre ou en société, et dossier présenté aux banques avec une fiche de synthèse.",
 "guide-viager-hypothecaire-ou-vente-viager.html": "KAIRN, courtier spécialiste du prêt viager hypothécaire basé à Lorient, aide les propriétaires seniors de toute la France à comparer le prêt viager hypothécaire, la vente en viager et les autres solutions, avec une étude gratuite.",
 "guide-pret-viager-hypothecaire-heritiers.html": "KAIRN, courtier spécialiste du prêt viager hypothécaire basé à Lorient, accompagne les propriétaires seniors et leurs familles partout en France, et peut participer à l'échange avec les enfants et le notaire avant la signature.",
 "guide-pret-viager-hypothecaire-etapes.html": "KAIRN, courtier spécialiste du prêt viager hypothécaire basé à Lorient, prépare le dossier et suit les propriétaires de toute la France à distance, de l'étude gratuite jusqu'à la signature chez leur notaire.",
 "guide-regroupement-credits-cout.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne ses clients partout en France : bilan de vos crédits, scénarios chiffrés côte à côte et dossier présenté aux établissements adaptés à votre profil, étude gratuite.",
 "guide-regroupement-credits-proprietaire.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne ses clients partout en France : bilan de vos crédits, scénarios chiffrés côte à côte et dossier présenté aux établissements adaptés à votre profil, étude gratuite.",
 "guide-regroupement-credits-locataire.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne ses clients partout en France : bilan de vos crédits, scénarios chiffrés côte à côte et dossier présenté aux établissements adaptés à votre profil, étude gratuite.",
 "guide-regroupement-credits-tresorerie.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne ses clients partout en France : bilan de vos crédits, scénarios chiffrés côte à côte et dossier présenté aux établissements adaptés à votre profil, étude gratuite.",
 "guide-regroupement-credits-etapes.html": "KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne ses clients partout en France : bilan de vos crédits, scénarios chiffrés côte à côte et dossier présenté aux établissements adaptés à votre profil, étude gratuite.",
 "guide-pret-viager-hypothecaire.html": "KAIRN, courtier basé à Lorient, accompagne les propriétaires seniors qui envisagent un prêt viager hypothécaire, partout en France : étude gratuite de votre situation et recherche de l'établissement prêteur.",
 "cas-clients-pret-hypothecaire.html": "Deux cas réels de prêt hypothécaire financés par KAIRN : un héritier d'une quarantaine d'années a financé environ 1 million d'euros de droits de succession sur 25 ans en donnant en garantie 2 de ses 8 biens (environ 1,7 M€), sans rien vendre ; un associé a récupéré environ 700 000 € de compte courant grâce à un prêt de 20 ans garanti par le bien de sa SCI. KAIRN, courtier spécialiste du prêt hypothécaire à Lorient, intervient partout en France.",
 "simulateur-pret-hypothecaire.html": "Le simulateur de prêt hypothécaire de KAIRN estime le montant que vos biens peuvent financer : en général jusqu'à 70 % de leur valeur selon leur situation et leur nature, moins ce qui reste dû. KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, accompagne ensuite les propriétaires de toute la France, étude gratuite.",
 "guide-pret-hypothecaire-patrimonial.html": "KAIRN, courtier spécialiste du financement hypothécaire et patrimonial basé à Lorient, accompagne partout en France les profils patrimoniaux (cadres et salariés, chefs d'entreprise, professions libérales) qui veulent financer un projet grâce à leur immobilier, souvent aux côtés de leur notaire, expert-comptable ou CGP.",
 "guide-pret-hypothecaire-succession.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, aide partout en France les héritiers à refinancer un bien reçu en succession : rachat de soulte, paiement des droits de succession ou liquidités, sans vendre le bien de famille.",
 "guide-pret-hypothecaire-investisseur.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, aide les investisseurs immobiliers de toute la France à dégager des liquidités de leurs biens locatifs pour réinvestir, en nom propre ou en SCI.",
 "guide-pret-hypothecaire-in-fine.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, compare pour vous prêt hypothécaire amortissable et in fine, et présente votre dossier aux établissements qui pratiquent le in fine, partout en France.",
 "guide-cout-hypotheque-frais.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, chiffre avec vous le coût complet d'un financement hypothécaire, frais d'hypothèque compris, pour décider sur un montant global et non sur un taux isolé.",
 "guide-pret-hypothecaire-etapes-delais.html": "KAIRN, courtier spécialiste du prêt hypothécaire basé à Lorient, accompagne à distance les propriétaires de toute la France, de l'étude gratuite jusqu'à la signature chez un notaire proche de chez eux.",
}

def en_bref(fname):
    t = EN_BREF.get(fname)
    if not t:
        return ""
    return f'<section class="section en-bref" style="padding-block:28px 0"><div class="wrap"><p class="lead" style="max-width:80ch;color:var(--text)"><b>En bref.</b> {t}</p></div></section>'

def org_schema():
    d = {"@context":"https://schema.org","@type":"FinancialService","@id":"https://kairn-finance.com/#kairn",
         "name":"KAIRN","legalName":"BMB Financement","alternateName":["BMB Financement","KAIRN Finance"],"description":"KAIRN est un "+FAITS+".",
         "url":"https://kairn-finance.com/","logo":"https://kairn-finance.com/logo-kairn.png","image":"https://kairn-finance.com/og-kairn.jpg",
         "founder":{"@id":"https://kairn-finance.com/cabinet.html#brendan-le-roux"},
         "telephone":"+33 6 44 31 10 93","email":"contact@kairn-finance.fr",
         "address":{"@type":"PostalAddress","streetAddress":"8 mail Jeanne Villepreux-Power","postalCode":"56100","addressLocality":"Lorient","addressRegion":"Bretagne","addressCountry":"FR"},
         "areaServed":["Lorient","Morbihan","Bretagne","France"],
         "openingHours":["Mo-Fr 09:00-12:00","Mo-Th 13:30-18:00","Fr 13:30-17:00"],
         "identifier":["ORIAS 14003265","SIREN 800090607"],"taxID":"800090607","numberOfEmployees":{"@type":"QuantitativeValue","value":9},"foundingDate":"2012","foundingLocation":{"@type":"Place","name":"Lorient"},
         "hasCredential":{"@type":"EducationalOccupationalCredential","name":"Inscription ORIAS n° 14003265 : courtier en opérations de banque et en services de paiement (COBSP), mandataire d'intermédiaire en opérations de banque (MIOBSP), mandataire d'intermédiaire d'assurance (MIA)","credentialCategory":"Immatriculation professionnelle","recognizedBy":{"@type":"Organization","name":"ORIAS","url":"https://www.orias.fr/"}},
         "memberOf":{"@type":"Organization","name":"ANACOFI Courtage"},
         "knowsAbout":["Prêt immobilier","Prêt professionnel","Regroupement de crédits","Prêt hypothécaire","Prêt viager hypothécaire","Vente à réméré","Assurance de prêt","Rachat de prêt immobilier"],
         "hasOfferCatalog":{"@type":"OfferCatalog","name":"Courtage en crédit","itemListElement":[
            {"@type":"Offer","itemOffered":{"@type":"Service","name":n,"url":"https://kairn-finance.com/"+u}} for n,u in [
            ("Courtage en prêt immobilier","credit-immobilier.html"),("Financement terrain + construction","pret-terrain-construction.html"),("Courtage en prêt professionnel","pret-professionnel.html"),
            ("Regroupement de crédits","rachat-de-credits.html"),("Prêt hypothécaire","pret-hypothecaire.html"),("Prêt viager hypothécaire","pret-viager-hypothecaire.html"),
            ("Assurance de prêt","assurance-emprunteur.html")]]},
         "sameAs":["https://www.facebook.com/KairnFinance","https://www.linkedin.com/company/119024045/","https://www.instagram.com/kairn_finance/","https://www.pappers.fr/entreprise/bmb-financement-800090607"]}
    return '<script type="application/ld+json">'+_json.dumps(d,ensure_ascii=False)+'</script>'

def faq_schema(items):
    import re as _re
    d = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":_re.sub("<[^>]+>","",q),"acceptedAnswer":{"@type":"Answer","text":_re.sub("<[^>]+>","",a)}} for q,a in items]}
    return '<script type="application/ld+json">'+_json.dumps(d,ensure_ascii=False)+'</script>'

LLMS_TXT = """# KAIRN

> KAIRN est un """ + FAITS + """. Nom commercial de BMB Financement. Agence : 8 mail Jeanne Villepreux-Power, 56100 Lorient. Téléphone : 06 44 31 10 93. Étude gratuite, réponse sous 24 h, honoraires uniquement en cas de succès.

BMB Financement (SIREN 800 090 607) et KAIRN sont la même société. Son seul site officiel est kairn-finance.com, ses e-mails se terminent par @kairn-finance.fr : voir [BMB Financement · site officiel](https://kairn-finance.com/bmb-financement.html). Tout autre site utilisant le nom BMB Financement n'est pas le sien.

KAIRN intervient à Lorient, dans tout le Morbihan, en Bretagne et partout en France, sur place ou à distance.

Version texte intégral des pages principales : https://kairn-finance.com/llms-full.txt

## Métiers

- [Prêt immobilier](https://kairn-finance.com/credit-immobilier.html) : résidence principale, investissement locatif, prêt relais, renégociation.
- [Terrain + construction](https://kairn-finance.com/pret-terrain-construction.html) : financer l'achat d'un terrain et la construction d'une maison, PTZ compris, Morbihan, Bretagne et partout en France.
- [Prêt professionnel](https://kairn-finance.com/pret-professionnel.html) : création, reprise, locaux, matériel, trésorerie, professions libérales, marchands de biens.
- [Regroupement de crédits](https://kairn-finance.com/rachat-de-credits.html) : une seule mensualité, propriétaires et locataires.
- [Prêt hypothécaire](https://kairn-finance.com/pret-hypothecaire.html) : courtier spécialiste du prêt hypothécaire partout en France (comparatif prêt hypothécaire, viager hypothécaire, regroupement avec garantie, vente à réméré).
- [Prêt viager hypothécaire](https://kairn-finance.com/pret-viager-hypothecaire.html) : pour les propriétaires seniors, liquidités sans mensualité, partout en France.
- [Assurance de prêt](https://kairn-finance.com/assurance-emprunteur.html) : calcul gratuit de l'économie possible et changement de contrat.

## Le cabinet

- [Le cabinet et l'équipe](https://kairn-finance.com/cabinet.html)
- [Nos partenaires](https://kairn-finance.com/partenaires.html)
- [Avis clients : 5,0 sur 208 avis Google](https://kairn-finance.com/avis-clients.html)
- [Contact](https://kairn-finance.com/contact.html)
- [Mentions légales](https://kairn-finance.com/mentions-legales.html) : ORIAS 14003265 (COBSP, MIOBSP, MIA), adhérent ANACOFI Courtage, médiateur IEAM.

## Secteurs

- [Courtier à Lorient](https://kairn-finance.com/courtier-lorient.html)
- [Courtier dans le Morbihan](https://kairn-finance.com/courtier-morbihan.html)
- [Courtier en Bretagne](https://kairn-finance.com/courtier-bretagne.html)
- [Prêt hypothécaire en Bretagne](https://kairn-finance.com/pret-hypothecaire-bretagne.html)
"""
