# ---------- ACCUEIL ----------
cards = "".join(f'''<a class="card{' card-feature' if k=='immo' else ''}" href="{f}"><div class="ico">{I[i]}</div><span class="tag">{tag}</span><h3>{t}</h3><p>{d}</p><span class="more">Découvrir {I["arrow"]}</span></a>''' for f,i,t,tag,d,k in EXPERTISES)
cards += f'''<a class="card" href="contact.html"><div class="ico">{I["plus"]}</div><span class="tag">Sur mesure</span><h3>Un dossier atypique ?</h3><p>Succession, liquidités, viager hypothécaire, montage patrimonial : chaque situation a sa solution. Parlons-en.</p><span class="more">Nous contacter {I["arrow"]}</span></a>'''

home = f'''
<section class="dark hero">{HEXWM}<div class="wrap hero-grid">
<div><span class="eyebrow">Courtier en financement · Lorient</span>
<h1 style="margin-top:16px">Votre financement,<br><em>une pierre à la fois.</em></h1>
<p class="lead">Prêt immobilier, prêt professionnel, regroupement de crédits, prêt hypothécaire et assurance de prêt. Un seul cabinet, 15 ans de négociation face aux banques, et un expert qui suit votre dossier du premier appel à la signature.</p>
<div class="hero-actions"><a class="btn btn-light" href="#simulateurs">Simuler mon projet {I["arrow"]}</a><a class="btn btn-ghost num" href="tel:{TEL}">{PHONE}</a></div>
{trust_row()}</div>
<div>{lead_wizard()}</div>
</div></section>

<section class="section white" style="padding-block:40px"><div class="wrap">{stats()}</div></section>

<section class="section" id="exp"><div class="wrap">
<div class="section-head"><span class="eyebrow">Nos expertises</span><h2>Un seul expert, <span class="u">tous vos financements</span></h2><p class="lead">Particulier ou chef d'entreprise, nous construisons le montage adapté à votre situation, puis nous le présentons aux banques qui vont l'accepter.</p></div>
<div class="cards">{cards}</div></div></section>

<section class="section white" id="simulateurs"><div class="wrap">
<div class="section-head"><span class="eyebrow">Simulateurs</span><h2>Faites vos calculs en 30 secondes</h2><p class="lead">Un premier ordre de grandeur immédiat. Votre expert l'affine ensuite avec vos vrais chiffres.</p></div>
<div class="sim-tabs" role="tablist" data-tabs>
<button class="sim-tab" role="tab" aria-selected="true" aria-controls="t-cap">Capacité d'emprunt</button>
<button class="sim-tab" role="tab" aria-selected="false" aria-controls="t-rac">Regroupement de crédits</button>
<button class="sim-tab" role="tab" aria-selected="false" aria-controls="t-ass">Assurance de prêt</button>
<button class="sim-tab" role="tab" aria-selected="false" aria-controls="t-hyp">Prêt hypothécaire</button></div>
<div id="t-cap" role="tabpanel">{sim_capacite("hcap")}</div>
<div id="t-rac" role="tabpanel" hidden>{sim_rachat("hrac")}</div>
<div id="t-ass" role="tabpanel" hidden>{sim_assurance("hass")}</div>
<div id="t-hyp" role="tabpanel" hidden>{sim_hypo("hhyp")}</div>
</div></section>

<section class="section dark">{HEXWM}<div class="wrap">
<div class="section-head"><span class="eyebrow">La différence KAIRN</span><h2>Un algorithme calcule.<br>Un expert comprend.</h2><p class="lead">Les plateformes en ligne traitent des formulaires. Nous traitons des dossiers, y compris ceux qui sortent des cases.</p></div>
<div class="versus">
<div class="vs-col vs-them"><h3>Plateforme en ligne</h3><ul>
<li>{I["x"]}Formulaire standard, profil noté automatiquement</li><li>{I["x"]}Un conseiller différent à chaque appel</li><li>{I["x"]}Le taux est comparé, le reste est survolé</li><li>{I["x"]}Indépendants, SCI, profils atypiques souvent écartés</li></ul></div>
<div class="vs-col vs-us"><h3>Expert KAIRN</h3><ul>
<li>{I["check"]}Dossier construit sur mesure et argumenté pour la banque</li><li>{I["check"]}Un conseiller dédié, de l'étude à la signature</li><li>{I["check"]}Taux, assurance, frais et garanties négociés ensemble</li><li>{I["check"]}Profils complexes bienvenus : c'est notre spécialité</li></ul></div>
</div></div></section>

<section class="section" id="methode"><div class="wrap">
<div class="section-head"><span class="eyebrow">Notre méthode</span><h2>Quatre étapes, un conseiller dédié</h2></div>
<div class="steps">
<div class="step-card"><div class="n">1</div><h3>Étude gratuite</h3><ul><li>Analyse de votre situation globale</li><li>Faisabilité et budget réel</li><li>Attestation de financement si besoin</li></ul></div>
<div class="step-card"><div class="n">2</div><h3>Dossier solide</h3><ul><li>Espace client sécurisé</li><li>Pièces vérifiées une par une</li><li>Montage financier optimisé</li></ul></div>
<div class="step-card"><div class="n">3</div><h3>Mise en concurrence</h3><ul><li>Plusieurs banques sollicitées en parallèle</li><li>Négociation taux, assurance, frais</li><li>Comparatif clair des offres</li></ul></div>
<div class="step-card"><div class="n">4</div><h3>Signature et suivi</h3><ul><li>Vérification des offres de prêt</li><li>Lien avec notaire et banque</li><li>Suivi jusqu'au déblocage des fonds</li></ul></div>
</div></div></section>

<section class="section white"><div class="wrap">
<div class="section-head" style="max-width:none;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px"><div style="display:grid;gap:14px"><span class="eyebrow">Avis clients</span><h2>Ils nous ont confié leur projet</h2></div>
<a class="rating" href="https://www.google.com/maps/search/?api=1&query=KAIRN+8+mail+Jeanne+Villepreux+Lorient" rel="noopener" style="text-decoration:none"><b>5,0</b><div><div class="stars">★★★★★</div><span style="color:var(--muted);font-size:.85rem">208 avis Google · voir tous les avis</span></div></a></div>
{REVIEWS}</div></section>

<section class="section dark">{HEXWM}<div class="wrap split" style="align-items:center">
<div class="section-head"><span class="eyebrow">Nos secteurs</span><h2>Ancrés à Lorient, présents dans toute la Bretagne</h2><p class="lead">Neuf experts installés au 8 mail Jeanne Villepreux-Power, et des clients du pays de Lorient au golfe du Morbihan, jusqu'au Finistère et partout en France.</p></div>
<div class="chips"><a class="chip" href="courtier-lorient.html">Courtier à Lorient</a><a class="chip" href="courtier-pays-de-lorient.html">Pays de Lorient</a><a class="chip" href="courtier-lanester.html">Lanester</a><a class="chip" href="courtier-hennebont.html">Hennebont</a><a class="chip" href="courtier-ploemeur.html">Ploemeur</a><a class="chip" href="courtier-vannes.html">Vannes et le golfe</a><a class="chip" href="courtier-auray-carnac-quiberon.html">Auray · Carnac · Quiberon</a><a class="chip" href="courtier-quimperle.html">Quimperlé</a><a class="chip" href="courtier-quimper.html">Quimper</a><a class="chip" href="courtier-concarneau.html">Concarneau</a><a class="chip" href="courtier-brest.html">Brest</a><a class="chip" href="courtier-rennes.html">Rennes</a><a class="chip" href="courtier-saint-malo.html">Saint-Malo</a><a class="chip" href="courtier-saint-brieuc.html">Saint-Brieuc</a><a class="chip" href="courtier-lannion.html">Lannion</a><a class="chip" href="courtier-pontivy.html">Pontivy</a><a class="chip" href="courtier-languidic.html">Languidic</a><a class="chip" href="courtier-ploermel.html">Ploërmel</a><a class="chip" href="courtier-morbihan.html">Morbihan</a><a class="chip" href="courtier-bretagne.html">Bretagne</a></div></div></section>

<section class="section"><div class="wrap split">
<div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Ce que l'on nous demande le plus</h2><p class="lead">Une autre question ? Appelez-nous, la réponse prend rarement plus de cinq minutes.</p><div><a class="btn btn-primary" href="contact.html">Poser ma question {I["arrow"]}</a></div></div>
{faq([
 ("Quand paie-t-on un courtier ?","Jamais avant le prêt : la loi interdit de demander le moindre versement avant l'obtention du financement. L'étude de votre dossier est gratuite, nos honoraires ne sont dus qu'en cas de succès, à la signature."),
 ("Pourquoi passer par un courtier plutôt que par sa banque ?","Nous présentons votre dossier à plusieurs banques en même temps et négocions l'ensemble des conditions : taux, assurance, frais de dossier, garanties, modularité. Votre banque, elle, ne vous propose que ses propres offres."),
 ("Combien de temps faut-il pour obtenir un accord ?","Un accord de principe arrive en général en quelques jours, une offre de prêt définitive sous 2 à 4 semaines. Un dossier complet dès le départ fait gagner beaucoup de temps."),
 ("Faut-il un apport ?","Souvent oui, mais pas toujours autant qu'on le croit. Des revenus stables, une épargne régulière et des comptes bien tenus peuvent compenser un apport réduit."),
 ("Intervenez-vous en dehors de la Bretagne ?","Oui. Le cabinet est à Lorient et nos clients sont partout en France. Rendez-vous en agence, en visio ou par téléphone, avec un parcours entièrement digitalisé."),
])}</div></section>
{cta_band()}
'''
page("index.html","KAIRN · Courtier en financement à Lorient","KAIRN, courtier en financement à Lorient : prêt immobilier, prêt professionnel, regroupement de crédits, prêt hypothécaire, assurance de prêt. Étude gratuite, réponse sous 24 h.",home)

# ---------- MÉTIERS ----------
# Guides liés à chaque page métier (maillage interne)
GUIDES_METIER = {
 "credit-immobilier.html":[("guide-choisir-courtier-lorient.html","Quel courtier choisir à Lorient et dans le Morbihan ?"),("guide-courtier-ou-banque.html","Courtier ou banque : que choisir pour votre prêt ?"),("guide-cout-courtier-credit.html","Combien coûte un courtier en crédit ?"),("guide-vendre-racheter-pret-relais.html","Vendre pour racheter : financer votre prochain achat sereinement"),("guide-etapes-financement-construction.html","Faire construire : les étapes du financement, du terrain aux clés"),("guide-budget-terrain-construction.html","Terrain + construction : comment calculer votre budget total"),("guide-premier-achat.html","Premier achat immobilier : les étapes du financement"),("guide-pret-investissement-locatif.html","Investissement locatif : comment la banque finance votre projet"),("guide-pret-residence-secondaire.html","Résidence secondaire : comment la financer"),("guide-pret-achat-avec-travaux.html","Achat avec travaux : un seul prêt pour le bien et la rénovation"),("guide-capacite-emprunt-35.html","Capacité d'emprunt : comment la banque fait le calcul"),("guide-garantie-pret-hypotheque-caution.html","Hypothèque ou caution : quelle garantie pour votre prêt ?"),("guide-rachat-pret-immobilier.html","Rachat de prêt immobilier : comment savoir si ça vaut le coup")],
 "pret-professionnel.html":[("guide-pret-professionnel-ce-que-regarde-la-banque.html","Prêt professionnel : ce que la banque regarde vraiment"),("guide-pret-professionnel-sans-caution-personnelle.html","Prêt professionnel sans caution personnelle : est-ce possible ?"),("guide-choisir-courtier-pret-professionnel.html","Quel courtier pour un prêt professionnel à Lorient ?"),("guide-pret-professionnel.html","Prêt professionnel : comment convaincre sa banque"),("guide-pret-creation-entreprise.html","Création d'entreprise : comment financer le démarrage"),("guide-pret-reprise-entreprise.html","Reprise d'entreprise ou de fonds de commerce : le financement"),("guide-achat-murs-professionnels-sci.html","Acheter ses murs professionnels : en direct ou via une SCI"),("guide-pret-profession-liberale.html","Professions libérales et santé : financer votre installation"),("guide-pret-marchand-de-biens.html","Marchand de biens : financer vos opérations immobilières")],
 "rachat-de-credits.html":[("guide-regroupement-credits.html","Regroupement de crédits : quand est-ce une bonne idée ?"),("guide-choisir-courtier-regroupement-credits.html","Regroupement de crédits : comment choisir son courtier"),("guide-regroupement-credits-cout.html","Regroupement de crédits : comment calculer le vrai coût"),("guide-regroupement-credits-proprietaire.html","Regroupement de crédits pour propriétaire : avec ou sans hypothèque ?"),("guide-regroupement-credits-locataire.html","Regroupement de crédits pour locataire : est-ce possible ?"),("guide-regroupement-credits-tresorerie.html","Regroupement de crédits avec trésorerie : financer un nouveau projet"),("guide-regroupement-credits-etapes.html","Regroupement de crédits : les étapes et les documents"),("guide-pret-hypothecaire.html","Prêt hypothécaire : emprunter grâce à votre patrimoine"),("guide-rachat-pret-immobilier.html","Rachat de prêt immobilier : comment savoir si ça vaut le coup")],
 "pret-hypothecaire.html":[("guide-choisir-courtier-pret-hypothecaire.html","Comment choisir un courtier spécialisé en prêt hypothécaire"),("guide-financer-soulte.html","Financer une soulte pour garder le bien"),("guide-refinancer-compte-courant-associe.html","Récupérer un compte courant d'associé grâce à un prêt"),("guide-garantie-hypothecaire.html","Garantie hypothécaire : comment elle fonctionne"),("guide-pret-hypothecaire.html","Prêt hypothécaire : emprunter grâce à votre patrimoine"),("guide-pret-hypothecaire-etapes-delais.html","Prêt hypothécaire : les étapes, de l'étude aux fonds"),("guide-pret-hypothecaire-in-fine.html","Prêt hypothécaire in fine : ne rembourser le capital qu'à la fin"),("guide-cout-hypotheque-frais.html","Combien coûte une hypothèque ? Frais, taxes et mainlevée"),("guide-pret-hypothecaire-liquidites.html","Prêt hypothécaire : transformer votre patrimoine en liquidités"),("guide-pret-hypothecaire-retraite.html","Prêt hypothécaire à la retraite : emprunter grâce à votre bien"),("guide-pret-viager-hypothecaire.html","Prêt viager hypothécaire : emprunter sans mensualité grâce à son logement"),("guide-garantie-pret-hypotheque-caution.html","Hypothèque ou caution : quelle garantie pour votre prêt ?")],
 "assurance-emprunteur.html":[("guide-assurance-pret-loi-lemoine.html","Changer d'assurance de prêt : ce que la loi Lemoine permet"),("guide-choisir-courtier-assurance-pret.html","Assurance de prêt : comment choisir son courtier"),("guide-delegation-assurance-pret.html","Délégation d'assurance : choisir votre assurance de prêt dès le départ"),("guide-assurance-pret-questionnaire-sante.html","Questionnaire de santé et droit à l'oubli : ce qui a changé"),("guide-assurance-pret-risque-aggrave-aeras.html","Risque aggravé de santé : comment obtenir votre assurance de prêt"),("guide-assurance-pret-couple-quotite.html","Assurance de prêt en couple : bien choisir la quotité"),("guide-rachat-pret-immobilier.html","Rachat de prêt immobilier : comment savoir si ça vaut le coup")],
}
AVIS = {
 "alexandre-l": ("Disponible, réactif et toujours de très bon conseil, il a parfaitement analysé notre dossier et nous a trouvé la meilleure offre pour l'achat de notre résidence principale.","Alexandre L.","Résidence principale · 2026"),
 "manon-t": ("Un gain de temps, le stress et toute la partie négociation avec les banquiers en moins […] alors faites appel à Kairn sans hésiter.","Manon T.","Projet immobilier · 2026"),
 "edwin-l": ("Merci infiniment à Valérie qui nous a sorti plusieurs offres avec un dossier compliqué […] nous avons enfin notre maison.","Edwin L.","Dossier complexe · 2026"),
 "mathieu-c": ("C'est notre 3ème projet avec eux, en perso et en pro, et c'est une réussite à chaque fois. Grâce au talent de Valérie Le Barber, notre entreprise va pouvoir s'installer dans un local sur mesure en 2027 !","Mathieu C.","Prêt professionnel · 2026"),
 "mathilde-f": ("A su négocier le meilleur taux possible avec les banques pour l'achat de mon cabinet d'orthophonie.","Mathilde F.","Prêt professionnel · 2026"),
 "lea": ("Un grand merci à toute l'équipe, et particulièrement à Valérie Le Barber et Aurélie Thouvard […] Notre projet était complexe.","Léa","Projet pro et perso · 2026"),
 "alexandre-n": ("Il a tout de suite compris notre situation et notre projet, surtout après les mauvais conseils que nous avions reçus de notre banque.","Alexandre N.","Projet immobilier · 2026"),
 "samuel-r": ("Merci pour le suivi de notre dossier de A à Z, de votre écoute à chaque moment (même lors de nos doutes).","Samuel R.","Projet immobilier · 2026"),
 "ludo-b": ("Deuxième financement obtenu avec de très bons taux. […] Ils vous accompagnent jusqu'à la signature du bien en s'assurant du bon déblocage des fonds pour l'acte de vente.","Ludo B.","Deuxième financement"),
 "kilian-l": ("Grâce à son professionnalisme, sa disponibilité et son écoute, notre projet a pu se concrétiser dans les meilleures conditions.","Kilian L.","Projet immobilier · 2026"),
 "nathan-l": ("Brendan a répondu à toutes mes questions, a su se montrer patient et à l'écoute.","Nathan L.","Achat d'un appartement"),
 "jade-p": ("Son professionnalisme, sa rapidité et son suivi tout au long de mon dossier mais aussi sa bienveillance à toute épreuve !","Jade P.","Projet immobilier · 2026"),
}
AVIS_METIER = {
 "credit-immobilier.html": ["alexandre-l","edwin-l","manon-t"],
 "pret-professionnel.html": ["mathieu-c","mathilde-f","lea"],
 "rachat-de-credits.html": ["alexandre-n","samuel-r","ludo-b"],
 "pret-hypothecaire.html": ["nathan-l","kilian-l","edwin-l"],
 "assurance-emprunteur.html": ["manon-t","jade-p","alexandre-n"],
}

def avis_metier(fname):
    keys = AVIS_METIER.get(fname)
    if not keys: return ""
    arts = "".join(f'<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>« {AVIS[k][0]} »</p><footer><b>{AVIS[k][1]}</b>{AVIS[k][2]} · Avis Google</footer></article>' for k in keys)
    return f'''<section class="section"><div class="wrap">
<div class="section-head" style="max-width:none;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px"><div style="display:grid;gap:14px"><span class="eyebrow">Avis clients</span><h2>Ils nous ont fait confiance</h2></div>
<a class="rating" href="https://www.google.com/maps/search/?api=1&query=KAIRN+8+mail+Jeanne+Villepreux+Lorient" rel="noopener" style="text-decoration:none"><b>5,0</b><div><div class="stars">★★★★★</div><span style="color:var(--muted);font-size:.85rem">208 avis Google · voir tous les avis</span></div></a></div>
<div class="reviews">{arts}</div></div></section>'''

def guides_metier(fname):
    g = GUIDES_METIER.get(fname)
    if not g: return ""
    cards = "".join(f'<a class="card" href="{h}"><span class="tag">Guide</span><h3>{t}</h3><span class="more">Lire le guide {I["arrow"]}</span></a>' for h,t in g)
    return f'''<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Pour aller plus loin</span><h2>Nos guides</h2></div><div class="cards">{cards}</div></div></section>'''

def metier(fname, crumb, eyebrow, title, lead, seo, intro_h, intro_p, situations, sim_title, sim_html, faqs, extra=""):
    body = page_hero(crumb, eyebrow, title, lead) + f'''
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">{eyebrow}</span><h2 style="color:var(--text)">{intro_h}</h2>{intro_p}</div>
<div class="panel">{ticks(situations)}</div></div></section>
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Simulateur</span><h2>{sim_title}</h2></div>{sim_html}</div></section>
{extra}{villes_section(fname)}{avis_metier(fname)}{guides_metier(fname)}
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions</h2></div>{faq(faqs)}</div></section>
{cta_band()}'''
    page(fname, seo[0], seo[1], body, extra_head=faq_schema(faqs))

metier("credit-immobilier.html","Crédit immobilier","Crédit immobilier",
 "Achetez au <span class='u'>bon prix</span>, empruntez aux bonnes conditions",
 "Résidence principale, investissement locatif, prêt relais, renégociation. Nous négocions l'ensemble de votre financement, pas seulement le taux.",
 ("Crédit immobilier à Lorient · Courtier KAIRN","Courtier en crédit immobilier à Lorient, en Bretagne et partout en France : résidence principale, investissement locatif, prêt relais, renégociation. Étude gratuite sous 24 h."),
 "De l'idée à la remise des clés",
 "<p>Avant même de visiter, nous calculons votre budget réel et vous remettons une <strong>attestation de financement</strong> qui rassure vendeurs et agences. Une fois le compromis signé, nous mettons plusieurs banques en concurrence et négocions le <strong>taux, l'assurance, les frais de dossier et les garanties</strong>.</p><p>Primo-accédant, investisseur, indépendant, achat en SCI : nous savons présenter chaque profil sous son meilleur jour.</p>",
 [("Résidence principale ou secondaire","Achat dans l'ancien, le neuf, VEFA ou <a href=\"pret-terrain-construction.html\">terrain + construction</a>."),("Investissement locatif","Nom propre ou SCI, LMNP, colocation, immeuble de rapport."),("Prêt relais","Acheter avant d'avoir vendu, sans tension sur votre budget."),("Renégociation et rachat de prêt","Faire baisser le coût d'un crédit en cours.")],
 "Combien pouvez-vous emprunter ?", sim_capacite("ci"),
 [("Quels documents préparer ?","Pièce d'identité, justificatif de domicile, trois derniers bulletins de salaire, deux derniers avis d'imposition, trois derniers relevés de chaque compte, justificatifs d'épargne et tableaux d'amortissement des crédits en cours. Indépendants : deux ou trois derniers bilans."),
  ("Qu'est-ce que la règle des 35 % ?","Les banques limitent vos mensualités de crédit, assurance comprise, à 35 % de vos revenus nets, sur une durée de 25 ans maximum (27 ans dans certains cas de construction). Des dérogations existent pour les dossiers solides."),
  ("Le taux est-il le seul critère ?","Non. L'assurance, les frais de dossier, la garantie, les pénalités de remboursement anticipé et la modularité des échéances pèsent souvent autant que le taux sur le coût réel.")])


# ---------- TERRAIN + CONSTRUCTION (17/12/2026) ----------
CONSTRUCTION_FAQS = [
 ("Peut-on financer le terrain et la maison avec un seul prêt ?","Oui. Un seul financement couvre en général le terrain, la construction et les frais. Le terrain est payé à l'acte chez le notaire, puis la construction au fil des étapes du chantier."),
 ("Que paie-t-on pendant la construction ?","En général les intérêts sur les sommes déjà versées, plus l'assurance de prêt : ce sont les intérêts intercalaires. Certaines banques proposent un différé total, plus confortable mais plus cher."),
 ("Le PTZ est-il possible pour faire construire ?","Oui. Depuis avril 2025, le prêt à taux zéro finance la construction d'une maison neuve partout en France, terrain compris s'il est acheté avec la construction, sous conditions de revenus et de première propriété."),
 ("Faut-il passer par un constructeur ?","Non, mais le contrat de construction de maison individuelle, avec son prix ferme et sa garantie de livraison, est le cadre le plus simple à financer. Avec un architecte ou des artisans, les banques demandent des devis détaillés et une marge de sécurité."),
 ("Quand faut-il contacter un courtier ?","Avant de réserver le terrain. Nous calculons votre budget complet et vous remettons une attestation de financement, puis nous négocions le prêt une fois le compromis et le contrat de construction signés."),
 ("Intervenez-vous en dehors du Morbihan ?","Oui. Notre cabinet est à Lorient et nous accompagnons les projets de construction dans toute la Bretagne et partout en France, à distance."),
]
construction_body = page_hero('<a href="credit-immobilier.html">Crédit immobilier</a> / Terrain + construction', "Terrain + construction",
 "Votre terrain, votre maison : <span class='u'>un seul financement</span>, bien calculé",
 "Vous achetez un terrain pour faire construire ? Nous chiffrons le budget complet, intégrons le PTZ si vous y avez droit et négocions un prêt adapté aux étapes du chantier. À Lorient, dans le Morbihan et partout en France.") + f'''
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">Faire construire</span><h2 style="color:var(--text)">Un projet de construction ne se finance pas comme un achat</h2>
<p>Le terrain est payé chez le notaire, puis la maison <strong>au fil du chantier</strong>, à chaque appel de fonds du constructeur. Entre les deux, il faut prévoir les raccordements, la taxe d'aménagement, les extérieurs et les intérêts pendant les travaux. Un budget incomplet se paie cher au moment des clés.</p>
<p>Nous construisons avec vous un <strong>plan de financement complet</strong>, puis nous mettons <strong>plus de 20 banques</strong> en concurrence sur le taux, l'assurance, le différé pendant le chantier et les garanties.</p></div>
<div class="panel">{ticks([("Terrain + maison","Un seul financement, terrain en lotissement ou en diffus."),("PTZ construction","Calcul de vos droits et intégration au plan de financement. <a href=\"guide-ptz-construction-maison.html\">Le guide</a>"),("Déblocage par étapes","Appels de fonds, intérêts intercalaires ou différé. <a href=\"guide-deblocage-fonds-construction.html\">Le guide</a>"),("Constructeur ou artisans","CCMI, architecte, maître d'œuvre : nous adaptons le dossier.")])}</div></div></section>
<section class="section white"><div class="wrap">
<div class="section-head"><span class="eyebrow">Notre accompagnement</span><h2>Du terrain aux clés, quatre étapes</h2></div>
<div class="steps">
<div class="step-card"><div class="n">1</div><h3>Budget complet</h3><ul><li>Terrain, maison, frais, extérieurs</li><li>Droit au PTZ</li><li>Attestation de financement</li></ul></div>
<div class="step-card"><div class="n">2</div><h3>Compromis et contrat</h3><ul><li>Conditions suspensives de prêt et de permis</li><li>Relecture du plan de financement</li></ul></div>
<div class="step-card"><div class="n">3</div><h3>Banques en concurrence</h3><ul><li>Taux, assurance, différé, garanties</li><li>Offre écrite, 10 jours de réflexion</li></ul></div>
<div class="step-card"><div class="n">4</div><h3>Acte et chantier</h3><ul><li>Versement du terrain chez le notaire</li><li>Suivi des appels de fonds jusqu'à la réception</li></ul></div>
</div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">Simulateur</span><h2>Combien pouvez-vous emprunter pour faire construire ?</h2></div>{sim_capacite("tc")}</div></section>
{villes_section("pret-terrain-construction.html")}{avis_metier("credit-immobilier.html")}
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Pour aller plus loin</span><h2>Nos guides pour faire construire</h2></div><div class="cards">
<a class="card" href="guide-budget-terrain-construction.html"><span class="tag">Guide</span><h3>Terrain + construction : comment calculer votre budget total</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-deblocage-fonds-construction.html"><span class="tag">Guide</span><h3>Prêt construction : comment les fonds sont débloqués pendant le chantier</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-ptz-construction-maison.html"><span class="tag">Guide</span><h3>PTZ pour faire construire : conditions et montant</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-etapes-financement-construction.html"><span class="tag">Guide</span><h3>Faire construire : les étapes du financement, du terrain aux clés</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-capacite-emprunt-35.html"><span class="tag">Guide</span><h3>Capacité d'emprunt : comment la banque fait le calcul</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-assurance-pret-loi-lemoine.html"><span class="tag">Guide</span><h3>Changer d'assurance de prêt : ce que la loi Lemoine permet</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
</div></div></section>
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions sur le financement d'une construction</h2></div>{faq(CONSTRUCTION_FAQS)}</div></section>
{cta_band("Un terrain en vue ? Parlons budget","Un expert calcule gratuitement votre budget complet et vous rappelle sous 24 h. Vous ne payez nos honoraires qu'une fois votre financement obtenu.")}'''
page("pret-terrain-construction.html","Prêt terrain + construction à Lorient et en Bretagne | KAIRN",
 "Acheter un terrain et faire construire : KAIRN, courtier à Lorient, chiffre votre budget complet, intègre le PTZ et négocie un prêt adapté au chantier. Morbihan, Bretagne, partout en France.",
 construction_body, active="credit-immobilier.html", extra_head=faq_schema(CONSTRUCTION_FAQS))

metier("pret-professionnel.html","Prêt professionnel","Prêt professionnel",
 "Créer, reprendre, investir : <span class='u'>votre banque n'est pas la seule porte</span>",
 "Création, reprise de fonds ou de parts, locaux, matériel, trésorerie. Un dossier argumenté, présenté aux interlocuteurs qui financent votre secteur.",
 ("Prêt professionnel à Lorient · Courtier KAIRN","Financement professionnel à Lorient et partout en France : création, reprise d'entreprise, achat de locaux, matériel, trésorerie. Dossier préparé et présenté à plusieurs banques."),
 "Ce que la banque regarde dans votre dossier",
 "<p>Un banquier finance d'abord une personne et un projet cohérent. Nous vous aidons à préparer un <strong>prévisionnel réaliste et défendable</strong>, à valoriser votre parcours et à proposer les bonnes garanties : caution, nantissement, organismes de garantie.</p><p>Nous présentons ensuite le dossier à <strong>plusieurs établissements</strong>, y compris ceux que vous n'auriez pas sollicités.</p>",
 [("Création d'entreprise","Financement du démarrage, avec ou sans apport important."),("Reprise","Fonds de commerce, parts sociales, clientèle."),("Locaux professionnels","Achat des murs en direct ou via une SCI."),("Matériel et travaux","Équiper, agrandir, rénover votre outil de travail.")],
 "Estimez votre mensualité", sim_pro(),
 [("Intervenez-vous dans le Finistère ?","Oui. Depuis Lorient, nous accompagnons les créateurs, repreneurs et professions libérales du Morbihan et du Finistère, de Quimper à Brest, et partout en France à distance."),("Faut-il un apport pour un prêt professionnel ?","Les banques attendent souvent 20 à 30 % d'apport sur une création ou une reprise. Des prêts d'honneur ou des dispositifs de garantie peuvent compléter un apport limité."),
  ("Combien de temps pour obtenir un accord ?","Comptez généralement 3 à 6 semaines selon la taille du projet et la qualité du prévisionnel. Un dossier complet dès le départ réduit nettement ce délai."),
  ("Financez-vous aussi les professions libérales ?","Oui : installation, rachat de patientèle ou de clientèle, achat de cabinet, matériel médical ou paramédical.")], extra='<section class="section white" id="bretagne"><div class="wrap split"><div class="prose"><span class="eyebrow">Bretagne</span><h2 style="color:var(--text)">Prêt professionnel dans le Finistère et le Morbihan</h2><p>Notre cabinet est à Lorient, entre Morbihan et Finistère. Nous connaissons les banques et les réseaux d\'accompagnement des deux départements, et nous présentons chaque dossier aux établissements qui financent votre secteur.</p><p>Nous accompagnons les projets de <a href="courtier-lorient.html">Lorient</a>, <a href="courtier-vannes.html">Vannes</a>, <a href="courtier-quimper.html">Quimper</a>, <a href="courtier-brest.html">Brest</a>, <a href="courtier-concarneau.html">Concarneau</a> et <a href="courtier-quimperle.html">Quimperlé</a>, et partout en France à distance.</p></div><div class="panel">'+ticks([("Morbihan","Lorient, Vannes, Auray, Pontivy."),("Finistère","Quimper, Brest, Concarneau, Quimperlé."),("Toute la France","Échanges à distance, du prévisionnel à l\'offre.")])+'</div></div></section>')

metier("rachat-de-credits.html","Regroupement de crédits","Regroupement de crédits",
 "Trop de mensualités ? <span class='u'>Retrouvez de l'air</span> chaque mois",
 "Réunissez vos crédits immobiliers et à la consommation en une seule mensualité adaptée à votre budget, avec ou sans garantie sur votre bien.",
 ("Regroupement de crédits partout en France · Courtier à Lorient | KAIRN","Regroupement et rachat de crédits partout en France avec KAIRN, courtier basé à Lorient : une seule mensualité, avec ou sans garantie, trésorerie possible. Propriétaires et locataires, étude gratuite."),
 "C'est pour qui, au juste ?",
 "<p>Le regroupement de crédits s'adresse à ceux dont les mensualités pèsent trop lourd : plusieurs crédits en cours, une baisse de revenus, un projet à financer en plus. Nous rassemblons vos prêts en <strong>un seul crédit</strong>, avec <strong>une seule mensualité</strong>, et nous pouvons y intégrer une trésorerie pour un nouveau projet.</p><p>Propriétaire ou locataire, les solutions existent. Notre rôle est aussi de vous dire honnêtement quand ce n'est pas la bonne option.</p>",
 [("Plusieurs crédits en cours","Auto, consommation, renouvelable, immobilier."),("Revenus en baisse","Retraite, séparation, changement d'activité."),("Un projet à financer","Travaux, achat, imprévu, à intégrer au regroupement."),("Besoin de souffler","Un budget lisible et une seule date de prélèvement.")],
 "Votre mensualité avant et après", sim_rachat(),
 [("Le regroupement de crédits coûte-t-il plus cher ?","Il baisse la mensualité en allongeant en général la durée, ce qui peut augmenter le coût total. Nous vous présentons les deux chiffres pour décider en connaissance de cause."),
  ("Peut-on regrouper ses crédits en étant locataire ?","Oui, avec un regroupement sans garantie immobilière. Les montants sont plus limités et les taux un peu plus élevés que pour un propriétaire."),
  ("Faut-il changer de banque ?","Non, vous gardez votre compte courant. Seuls les crédits sont remboursés et remplacés par le nouveau prêt."),
  ("Propriétaire : faut-il une hypothèque ?","Ce n'est pas obligatoire. Mais si un crédit immobilier est en cours ou si le montant est important, une garantie sur votre bien permet en général une durée plus longue et de meilleures conditions. Nous chiffrons les deux formules."),
  ("Peut-on ajouter une trésorerie pour un projet ?","Oui. Une somme peut être ajoutée au regroupement pour des travaux, un achat ou un projet familial, remboursée avec la même mensualité."),
  ("Intervenez-vous partout en France ?","Oui. Notre cabinet est à Lorient et nous accompagnons des clients dans toute la France, à distance. La signature se fait en ligne ou chez un notaire proche de chez vous.")],
 extra='<section class="section" id="specialistes"><div class="wrap split"><div class="prose"><span class="eyebrow">Vos interlocutrices</span><h2 style="color:var(--text)">Des spécialistes du regroupement de crédits</h2><p>Les dossiers de regroupement sont suivis par <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a>, experte en regroupement de crédits et prêt hypothécaire, et par <a href="conseiller-tifenn-le-bouedec.html">Tifenn Le Bouëdec</a>, experte en regroupement de crédits.</p><p>Notre méthode : un bilan complet de vos crédits, plusieurs scénarios chiffrés côte à côte (mensualité, durée, coût total, frais), puis le dossier présenté aux établissements qui correspondent à votre profil. Et un avis franc quand l\'opération ne vaut pas le coup.</p></div><div class="panel">'+ticks([("Propriétaires","Avec ou sans garantie sur le bien. <a href=\"guide-regroupement-credits-proprietaire.html\">Le guide</a>"),("Locataires","Regroupement sans garantie. <a href=\"guide-regroupement-credits-locataire.html\">Le guide</a>"),("Avec un projet","Trésorerie ajoutée au regroupement. <a href=\"guide-regroupement-credits-tresorerie.html\">Le guide</a>"),("Partout en France","À distance, du bilan à la signature.")])+'</div></div></section><section class="section" style="padding-block:0 8px"><div class="wrap"><p class="warning">Un crédit vous engage et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager.</p></div></section>')

metier("pret-hypothecaire.html","Prêt hypothécaire","Prêt hypothécaire",
 "Votre bien peut financer vos projets <span class='u'>sans avoir à le vendre</span>",
 "Propriétaire d'une résidence principale, secondaire ou locative ? Mobilisez la valeur de votre patrimoine pour obtenir des liquidités.",
 ("Courtier en prêt hypothécaire partout en France · KAIRN","Courtier spécialiste du prêt hypothécaire partout en France, depuis Lorient : prêt hypothécaire, viager hypothécaire, vente à réméré. Plus de 20 banques, étude gratuite."),
 "Le prêt hypothécaire en trois points",
 "<p>Le principe est simple : <strong>vous êtes propriétaire</strong>, votre bien sert de <strong>garantie</strong> à la banque, et elle vous prête en s'appuyant sur sa valeur, en général jusqu'à <strong>70 %</strong>. Vous conservez la propriété et l'usage de votre bien.</p><p>C'est notre spécialité, et nous l'exerçons <strong>partout en France</strong> : particuliers, chefs d'entreprise, investisseurs et seniors nous confient des dossiers patrimoniaux que les circuits classiques traitent mal.</p>",
 [("Travaux et projets","Rénovation, agrandissement, achat d'un autre bien."),("Trésorerie","Pour un besoin personnel ou professionnel, sans justification d'usage dans certains cas."),("Rachat de soulte","Garder le logement après une séparation ou une succession."),("Regroupement avec garantie","Des conditions plus favorables grâce au bien.")],
 "Combien pouvez-vous mobiliser ?", sim_hypo(),
 [("Faut-il justifier l'utilisation des fonds ?","Pas toujours : certains prêts hypothécaires sont « sans affectation ». Dans d'autres cas, la banque demande des devis ou des justificatifs."),
  ("Que se passe-t-il si je ne rembourse pas ?","Comme pour tout crédit, des incidents de paiement exposent à des poursuites, et la banque peut faire valoir l'hypothèque. C'est pourquoi nous vérifions avec vous la soutenabilité de chaque mensualité."),
  ("Combien coûtent les frais d'hypothèque ?","Les frais de notaire liés à l'hypothèque représentent en général 1,5 à 2 % du montant emprunté. Nous les intégrons dans la simulation détaillée."),
  ("Qui peut obtenir un prêt hypothécaire ?","Tout propriétaire d'un bien immobilier en France : résidence principale, secondaire ou locative, en nom propre ou via une SCI. Le bien peut déjà être en partie financé : la banque tient compte du capital restant dû."),
  ("Pouvez-vous m'accompagner si j'habite loin de Lorient ?","Oui, nous accompagnons des propriétaires de toute la France. Tout se fait à distance, par téléphone et en visio, jusqu'à la signature chez votre notaire, près de chez vous."),
  ("Quelle différence entre prêt hypothécaire et prêt viager hypothécaire ?","Le prêt hypothécaire se rembourse par mensualités, comme un crédit classique. Le prêt viager hypothécaire, réservé aux propriétaires seniors, ne se rembourse qu'au décès ou à la vente du bien : aucune mensualité de votre vivant.")],
 extra=f'''<section class="section white" id="pour-qui"><div class="wrap"><div class="section-head"><span class="eyebrow">Pour qui ?</span><h2>Quatre profils que nous accompagnons chaque semaine</h2><p class="lead">Le prêt hypothécaire n'est pas un dernier recours : c'est l'outil des propriétaires qui veulent faire travailler leur patrimoine. Estimez d'abord ce que vos biens peuvent financer avec notre <a href="simulateur-pret-hypothecaire.html">simulateur de prêt hypothécaire</a>, ou découvrez nos <a href="cas-clients-pret-hypothecaire.html">cas clients</a>.</p></div>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
<a class="card" href="guide-pret-hypothecaire-patrimonial.html"><div class="ico">{I["key"]}</div><h3>Profils patrimoniaux</h3><p>Cadres, salariés, chefs d'entreprise : financer un projet grâce à votre patrimoine, sans vendre.</p><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-succession.html"><div class="ico">{I["home"]}</div><h3>Héritiers</h3><p>Garder un bien reçu en succession, racheter la part des autres héritiers, payer les droits.</p><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-investisseur.html"><div class="ico">{I["merge"]}</div><h3>Investisseurs</h3><p>Dégager des liquidités de biens locatifs remboursés pour réinvestir, en nom propre ou en SCI.</p><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-retraite.html"><div class="ico">{I["shield"]}</div><h3>Retraités</h3><p>Aider un enfant, faire des travaux, acheter un autre bien : avec ou sans mensualités.</p><span class="more">Lire le guide {I["arrow"]}</span></a>
</div></div></section>
<section class="section white" id="comparatif"><div class="wrap"><div class="section-head"><span class="eyebrow">Comparatif</span><h2>Quelle solution pour mobiliser votre patrimoine ?</h2><p class="lead">Quatre solutions s'appuient sur la valeur de votre bien. Elles ne s'adressent pas aux mêmes situations.</p></div>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Solution</th><th scope="col">Pour qui</th><th scope="col">Remboursement</th><th scope="col">Vous restez propriétaire ?</th></tr></thead>
<tbody>
<tr><th scope="row">Prêt hypothécaire</th><td data-label="Pour qui">Propriétaires avec des revenus réguliers</td><td data-label="Remboursement">Mensualités, comme un crédit classique</td><td data-label="Vous restez propriétaire ?">Oui</td></tr>
<tr><th scope="row"><a href="pret-viager-hypothecaire.html">Prêt viager hypothécaire</a></th><td data-label="Pour qui">Propriétaires seniors</td><td data-label="Remboursement">Aucune mensualité : remboursé au décès ou à la vente</td><td data-label="Vous restez propriétaire ?">Oui</td></tr>
<tr><th scope="row"><a href="rachat-de-credits.html">Regroupement avec garantie</a></th><td data-label="Pour qui">Propriétaires avec plusieurs crédits en cours</td><td data-label="Remboursement">Une seule mensualité, souvent plus basse</td><td data-label="Vous restez propriétaire ?">Oui</td></tr>
<tr><th scope="row">Vente à réméré</th><td data-label="Pour qui">Situations d'urgence, après refus des banques</td><td data-label="Remboursement">Rachat du bien dans le délai prévu, en général jusqu'à 5 ans</td><td data-label="Vous restez propriétaire ?">Non, le temps du réméré</td></tr>
</tbody></table></div></div></section>
<section class="section" id="specialistes"><div class="wrap split"><div class="prose"><span class="eyebrow">Vos interlocuteurs</span><h2 style="color:var(--text)">Des spécialistes, pas des généralistes</h2><p>Les dossiers hypothécaires sont suivis par <a href="conseiller-brendan-le-roux.html">Brendan Le Roux</a>, dirigeant et expert en prêt hypothécaire, et par <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a>, experte en regroupement de crédits et prêt hypothécaire.</p><p>Peu de banques proposent ces prêts et leurs critères diffèrent beaucoup. Notre travail : savoir qui finance quoi, présenter votre patrimoine sous son meilleur jour, et vous dire franchement quand une autre solution vous convient mieux.</p></div>
<div class="panel">{ticks([("15 ans d'expérience","Du montage à la signature chez le notaire."),("Plus de 20 banques partenaires","Votre dossier présenté là où il a le plus de chances."),("Partout en France","Accompagnement à distance, signature près de chez vous."),("Honoraires au succès","Rien à payer si votre financement n'aboutit pas.")])}</div></div></section>
<section class="section" id="seniors"><div class="wrap"><div class="section-head"><span class="eyebrow">Solutions patrimoniales</span><h2>Pour les seniors et les situations délicates</h2></div>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
<div class="card"><div class="ico">{I["home"]}</div><h3>Prêt viager hypothécaire</h3><p>Pour les propriétaires seniors : obtenir des liquidités sans vendre et sans mensualités, le prêt étant remboursé au moment de la vente ou de la succession.</p><a class="more" href="pret-viager-hypothecaire.html">Découvrir le prêt viager hypothécaire {I["arrow"]}</a></div>
<div class="card"><div class="ico">{I["key"]}</div><h3>Vente à réméré</h3><p>Vendre temporairement son bien pour se refinancer, tout en conservant le droit de le racheter dans un délai fixé, en général jusqu'à 5 ans. Une solution encadrée, à étudier avec soin.</p></div>
</div></div></section>
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Partout en France</span><h2>Le prêt hypothécaire dans votre ville</h2><p class="lead">Nous accompagnons les propriétaires de toute la France, à distance, jusqu'à la signature chez leur notaire.</p></div><div class="chips"><a class="chip" href="pret-hypothecaire-paris.html">Paris</a><a class="chip" href="pret-hypothecaire-lyon.html">Lyon</a><a class="chip" href="pret-hypothecaire-marseille.html">Marseille</a><a class="chip" href="pret-hypothecaire-toulouse.html">Toulouse</a><a class="chip" href="pret-hypothecaire-nice.html">Nice</a><a class="chip" href="pret-hypothecaire-nantes.html">Nantes</a><a class="chip" href="pret-hypothecaire-bordeaux.html">Bordeaux</a><a class="chip" href="pret-hypothecaire-lille.html">Lille</a><a class="chip" href="pret-hypothecaire-montpellier.html">Montpellier</a><a class="chip" href="pret-hypothecaire-strasbourg.html">Strasbourg</a></div></div></section>''')

# ---------- PRÊT VIAGER HYPOTHÉCAIRE (page service, partout en France) ----------
VIAGER_FAQS = [
 ("Qu'est-ce qu'un prêt viager hypothécaire ?","C'est un prêt prévu par le Code de la consommation, réservé aux propriétaires, garanti par une hypothèque sur un logement. Vous ne remboursez rien de votre vivant, ni capital ni intérêts : le prêt est remboursé au décès, ou plus tôt si vous vendez le bien. Vous restez propriétaire et vous continuez à y vivre."),
 ("À partir de quel âge peut-on l'obtenir ?","Il s'adresse aux propriétaires seniors. L'âge minimum dépend de l'établissement prêteur, en général entre 60 et 70 ans. Plus vous êtes âgé, plus la part de la valeur du bien qui peut être prêtée est importante."),
 ("Combien peut-on emprunter ?","Le montant dépend de la valeur du bien, de votre âge et de l'établissement. Il reste nettement inférieur à la valeur du bien, car les intérêts s'ajoutent à la dette pendant toute la durée du prêt. Nous interrogeons les prêteurs pour connaître le montant réellement accessible dans votre cas."),
 ("Mes héritiers risquent-ils de devoir payer ?","Non. La loi plafonne la dette à la valeur du bien au moment du remboursement. Si le bien vaut moins que la somme due, les héritiers ne paient pas la différence. Ils peuvent rembourser et garder le bien, ou le vendre et conserver ce qui reste après remboursement."),
 ("Faut-il justifier de revenus ou remplir un questionnaire de santé ?","Il n'y a pas de questionnaire de santé, puisque le prêt est justement remboursé au décès. Comme aucune mensualité n'est due, vos revenus ne sont pas le critère principal : c'est le bien et votre âge qui comptent."),
 ("Pourquoi passer par un courtier ?","Peu d'établissements proposent le prêt viager hypothécaire et leurs conditions diffèrent. Notre rôle est de savoir qui le fait, de comparer les propositions, de préparer le dossier jusqu'à l'acte chez le notaire, et de vous dire honnêtement si une autre solution vous convient mieux."),
 ("Intervenez-vous partout en France ?","Oui. Notre cabinet est à Lorient et nous accompagnons des propriétaires dans toute la France, à distance, par téléphone ou en visio. La signature a lieu chez votre notaire, près de chez vous."),
]
viager_body = page_hero('<a href="pret-hypothecaire.html">Prêt hypothécaire</a> / Prêt viager hypothécaire', "Prêt viager hypothécaire",
 "Des liquidités grâce à votre logement, <span class='u'>sans mensualité</span>",
 "Propriétaire et senior ? Le prêt viager hypothécaire vous permet d'obtenir une somme tout en restant chez vous, sans rien rembourser de votre vivant. Nous vous accompagnons partout en France.") + f'''
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">Le principe</span><h2 style="color:var(--text)">Vous restez propriétaire, et vous restez chez vous</h2>
<p>Un établissement vous prête une somme, versée en une fois ou en plusieurs, garantie par une <strong>hypothèque</strong> sur votre logement. Vous ne payez <strong>aucune mensualité</strong> : ni capital ni intérêts. Le prêt est remboursé au décès, ou plus tôt si vous vendez le bien.</p>
<p>La loi protège vos proches : la dette ne peut jamais dépasser la valeur du bien. C'est une solution utile mais engageante, car les intérêts s'ajoutent chaque année à la somme due. Nous prenons le temps de vous l'expliquer, ainsi qu'à votre famille si vous le souhaitez.</p></div>
<div class="panel">{ticks([("Compléter une retraite","Disposer d'un capital sans alourdir votre budget mensuel."),("Adapter le logement","Travaux d'accessibilité, rénovation, confort."),("Aider un proche","Donner un coup de pouce à un enfant ou un petit-enfant."),("Faire face à une dépense","Une dépense importante, sans vendre votre bien.")])}</div></div></section>
<section class="section white"><div class="wrap">
<div class="section-head"><span class="eyebrow">Notre accompagnement</span><h2>Quatre étapes, un conseiller dédié</h2></div>
<div class="steps">
<div class="step-card"><div class="n">1</div><h3>Étude gratuite</h3><ul><li>Votre besoin et votre situation</li><li>La valeur de votre bien</li><li>Les alternatives possibles</li></ul></div>
<div class="step-card"><div class="n">2</div><h3>Recherche du prêteur</h3><ul><li>Les rares établissements qui le proposent</li><li>Comparaison des montants et des conditions</li></ul></div>
<div class="step-card"><div class="n">3</div><h3>Dossier et offre</h3><ul><li>Expertise du bien</li><li>Offre écrite, délai de réflexion de 10 jours</li></ul></div>
<div class="step-card"><div class="n">4</div><h3>Signature chez le notaire</h3><ul><li>Acte notarié et hypothèque</li><li>Versement des fonds</li></ul></div>
</div></div></section>
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">À comparer</span><h2 style="color:var(--text)">Les alternatives que nous étudions avec vous</h2>
<ul class="guide-list">
<li><b>Le <a href="pret-hypothecaire.html">prêt hypothécaire classique</a></b>, avec des mensualités, si vos revenus le permettent. Il coûte souvent moins cher.</li>
<li><b>Le prêt avance mutation</b>, qui permet de ne payer que les intérêts, ou rien, jusqu'à la vente du bien.</li>
<li><b>La vente en viager</b> ou la vente de la nue-propriété : vous n'êtes plus propriétaire, mais vous percevez un capital et gardez l'usage du logement.</li>
</ul></div>
<div class="panel"><h3 style="font-size:1rem;letter-spacing:.06em">Partout en France</h3><p style="margin-top:10px;color:var(--muted)">Nous accompagnons les propriétaires de toute la France, à distance, jusqu'à la signature chez leur notaire.</p><div class="chips" style="margin-top:14px"><a class="chip" href="pret-hypothecaire-paris.html">Paris</a><a class="chip" href="pret-hypothecaire-lyon.html">Lyon</a><a class="chip" href="pret-hypothecaire-marseille.html">Marseille</a><a class="chip" href="pret-hypothecaire-toulouse.html">Toulouse</a><a class="chip" href="pret-hypothecaire-nice.html">Nice</a><a class="chip" href="pret-hypothecaire-nantes.html">Nantes</a><a class="chip" href="pret-hypothecaire-bordeaux.html">Bordeaux</a><a class="chip" href="pret-hypothecaire-lille.html">Lille</a><a class="chip" href="pret-hypothecaire-montpellier.html">Montpellier</a><a class="chip" href="pret-hypothecaire-strasbourg.html">Strasbourg</a><a class="chip" href="courtier-bretagne.html">Bretagne</a></div></div>
</div></section>
{avis_metier("pret-hypothecaire.html")}
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Pour aller plus loin</span><h2>Nos guides</h2></div><div class="cards">
<a class="card" href="guide-pret-viager-hypothecaire.html"><span class="tag">Guide</span><h3>Comment fonctionne le prêt viager hypothécaire ?</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-viager-hypothecaire-ou-vente-viager.html"><span class="tag">Guide</span><h3>Prêt viager hypothécaire ou vente en viager : que choisir ?</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-viager-hypothecaire-heritiers.html"><span class="tag">Guide</span><h3>Prêt viager hypothécaire : ce que deviennent les héritiers</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-viager-hypothecaire-etapes.html"><span class="tag">Guide</span><h3>Prêt viager hypothécaire : les étapes, de l'étude au versement</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-viager-hypothecaire-qui-contacter.html"><span class="tag">Guide</span><h3>Prêt viager hypothécaire : qui contacter, et dans quel ordre</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-retraite.html"><span class="tag">Guide</span><h3>Prêt hypothécaire à la retraite : emprunter grâce à votre bien</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire.html"><span class="tag">Guide</span><h3>Prêt hypothécaire : emprunter grâce à votre patrimoine</h3><span class="more">Lire le guide {I["arrow"]}</span></a></div></div></section>
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions sur le prêt viager hypothécaire</h2></div>{faq(VIAGER_FAQS)}</div></section>
{cta_band("Parlons de votre projet, sans engagement","Un expert étudie votre situation gratuitement et vous rappelle sous 24 h. Vous ne payez nos honoraires qu'une fois votre financement obtenu.")}'''
page("pret-viager-hypothecaire.html","Prêt viager hypothécaire : courtier spécialiste en France | KAIRN",
 "Prêt viager hypothécaire : KAIRN, courtier spécialiste, trouve l'établissement prêteur et vous accompagne partout en France. Sans mensualité, héritiers protégés, étude gratuite.",
 viager_body, active="pret-hypothecaire.html", extra_head=faq_schema(VIAGER_FAQS))

metier("assurance-emprunteur.html","Assurance de prêt","Assurance de prêt",
 "Payez-vous trop pour <span class='u'>votre assurance de prêt</span> ?",
 "Mêmes garanties, souvent beaucoup moins cher. Depuis la loi Lemoine, vous pouvez changer d'assurance à tout moment, sans frais.",
 ("Assurance de prêt à Lorient · Calcul d'économie gratuit · KAIRN","Changez d'assurance emprunteur à tout moment grâce à la loi Lemoine. Calcul gratuit de votre économie, garanties équivalentes, démarches prises en charge."),
 "Changer d'assurance, c'est simple et c'est votre droit",
 "<p>L'assurance représente souvent <strong>un tiers du coût total</strong> d'un crédit immobilier. Le contrat groupe proposé par la banque est rarement le moins cher, surtout si vous êtes jeune, non-fumeur ou en bonne santé.</p><p>Depuis la loi Lemoine, vous pouvez <strong>changer d'assurance à tout moment</strong>, sans frais, dès lors que les garanties du nouveau contrat sont équivalentes. Nous comparons, nous montons le dossier et nous gérons les échanges avec votre banque.</p>",
 [("Calcul gratuit de votre économie","À partir de votre offre de prêt et de votre contrat actuel."),("Garanties équivalentes","Nous vérifions la fiche d'information standardisée exigée par la banque."),("Démarches prises en charge","Résiliation, substitution et suivi de l'avenant."),("Pour tous vos prêts","Nouveau crédit ou prêt en cours, quelle que soit la date de signature.")],
 "Estimez votre économie", sim_assurance(),
 [("Ma banque peut-elle refuser le changement ?","Uniquement si les garanties du nouveau contrat ne sont pas équivalentes à celles exigées. Elle doit motiver son refus par écrit sous 10 jours ouvrés."),
  ("Dois-je remplir un questionnaire de santé ?","Pas pour les prêts dont la part assurée est inférieure à 200 000 € par personne et qui se terminent avant vos 60 ans. Au-delà, un questionnaire reste nécessaire."),
  ("Combien de temps prend le changement ?","En général 3 à 6 semaines entre la demande et la prise d'effet du nouveau contrat.")])

# ---------- SIMULATEURS ----------
sims = page_hero("Simulateurs","Simulateurs","Faites vos calculs <span class='u'>en 30 secondes</span>","Cinq outils pour un premier ordre de grandeur. Votre expert affine ensuite chaque chiffre avec votre situation réelle.") + "".join(f'''<section class="section {'white' if n%2 else ''}" id="{sid}"><div class="wrap"><div class="section-head"><span class="eyebrow">{e}</span><h2>{t}</h2></div>{h}</div></section>''' for n,(sid,e,t,h) in enumerate([
 ("capacite","Crédit immobilier","Capacité d'emprunt",sim_capacite("s1")),
 ("regroupement","Regroupement de crédits","Mensualité avant et après",sim_rachat("s2")),
 ("assurance","Assurance de prêt","Économie sur votre assurance",sim_assurance("s3")),
 ("hypothecaire","Prêt hypothécaire","Montant mobilisable",sim_hypo("s4")+'<p style="margin-top:18px"><a href="simulateur-pret-hypothecaire.html">Comprendre le calcul et simuler avec plusieurs biens</a></p>'),
 ("professionnel","Prêt professionnel","Mensualité d'un prêt pro",sim_pro("s5"))])) + cta_band("Un chiffre ne remplace pas une étude","Ces simulateurs donnent un ordre de grandeur. Pour un montant fiable, un expert étudie votre dossier gratuitement et vous rappelle sous 24 h.")
page("simulateurs.html","Simulateurs de crédit · KAIRN","Simulateurs gratuits : capacité d'emprunt, regroupement de crédits, économie d'assurance de prêt, prêt hypothécaire et prêt professionnel.",sims)

# ---------- SIMULATEUR PRÊT HYPOTHÉCAIRE (page dédiée, 07/12/2026) ----------
# Quotité : jusqu'à 70 % de la valeur, selon la situation et la nature du bien (Brendan, 07/12/2026).
_simh_faqs = [
 ("Combien puis-je emprunter avec un prêt hypothécaire ?","En général jusqu'à 70 % de la valeur du ou des biens donnés en garantie, moins ce qui reste dû sur ces biens. La quotité dépend de la situation et de la nature du bien, et vos revenus doivent permettre de rembourser les mensualités, sauf formule in fine ou viager."),
 ("Pourquoi pas 100 % de la valeur ?","Le prêteur garde une marge de sécurité : la valeur d'un bien peut baisser, et une vente prend du temps et a un coût. Un bien en centre-ville très demandé obtiendra en général une quotité plus élevée qu'un bien atypique ou isolé."),
 ("Peut-on mettre plusieurs biens en garantie ?","Oui. Indiquez dans le simulateur la valeur totale des biens que vous êtes prêt à donner en garantie, et ce qui reste dû sur ces biens. Nous cherchons ensuite le montage qui en engage le moins possible."),
 ("Le taux du simulateur est-il celui que j'obtiendrai ?","Non. Le taux est un paramètre que vous pouvez faire varier pour voir son effet sur la mensualité. Le taux réel dépend du prêteur, de la durée, du bien et de votre dossier, et figure dans l'offre de prêt."),
 ("Mes biens sont-ils estimés par le simulateur ?","Non. Vous indiquez la valeur que vous estimez. Le prêteur fera estimer le bien lui-même, sur pièces ou par un expert : c'est cette valeur qui compte pour le montant final.")]
_simh = page_hero('<a href="simulateurs.html">Simulateurs</a> / Prêt hypothécaire',"Simulateur","Simulateur de <span class='u'>prêt hypothécaire</span>","Combien vos biens peuvent-ils financer ? Indiquez la valeur de vos biens et ce qui reste à rembourser : vous obtenez en 30 secondes le montant que vous pourriez mobiliser et la mensualité correspondante.") + f'''
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Simulateur</span><h2>Votre montant mobilisable</h2></div>{sim_hypo("sh")}</div></section>
<section class="section"><div class="wrap split"><div class="prose"><span class="eyebrow">Le calcul</span><h2 style="color:var(--text)">Comment est calculé le montant ?</h2>
<p>Le prêteur part de la <strong>valeur du ou des biens</strong> donnés en garantie et en retient une partie, <strong>jusqu'à 70 % environ</strong> selon leur situation et leur nature. Il retire ensuite ce qui reste dû sur ces biens. Le résultat est le montant que vous pouvez mobiliser.</p>
<p>Exemple : un bien estimé 400 000 €, sur lequel il reste 60 000 € à rembourser. À 70 %, le prêteur retient 280 000 €, moins 60 000 € : environ <strong>220 000 €</strong> mobilisables, si vos revenus permettent d'en assumer les mensualités.</p>
<p>Pour un dossier réel, trois éléments affinent ce chiffre : l'<strong>estimation du prêteur</strong>, vos <strong>revenus</strong> et la <strong>formule</strong> choisie, amortissable, <a href="guide-pret-hypothecaire-in-fine.html">in fine</a> ou <a href="pret-viager-hypothecaire.html">viager hypothécaire</a>.</p></div>
<div class="panel">{ticks([("Jusqu'à 70 % de la valeur","Selon la situation et la nature du bien."),("Un ou plusieurs biens","Résidence principale, secondaire, locative, en nom propre ou en SCI."),("Partout en France","Accompagnement à distance, signature chez votre notaire."),("Étude gratuite","Un expert reprend votre simulation sous 24 h ouvrées.")])}</div></div></section>
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Pour aller plus loin</span><h2>Votre situation</h2></div><div class="cards">
<a class="card" href="guide-pret-hypothecaire-patrimonial.html"><span class="tag">Guide</span><h3>Profils patrimoniaux</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-succession.html"><span class="tag">Guide</span><h3>Refinancer un bien reçu en succession</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-investisseur.html"><span class="tag">Guide</span><h3>Investisseurs : dégager des liquidités</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
<a class="card" href="guide-pret-hypothecaire-retraite.html"><span class="tag">Guide</span><h3>Prêt hypothécaire à la retraite</h3><span class="more">Lire le guide {I["arrow"]}</span></a>
</div></div></section>
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions</h2></div>{faq(_simh_faqs)}</div></section>
{cta_band("Un chiffre ne remplace pas une étude","Ce simulateur donne un ordre de grandeur. Pour un montant fiable, un expert en prêt hypothécaire étudie votre dossier gratuitement et vous rappelle sous 24 h.")}'''
page("simulateur-pret-hypothecaire.html","Simulateur de prêt hypothécaire : combien pouvez-vous obtenir ? | KAIRN","Simulateur gratuit de prêt hypothécaire : estimez en 30 secondes le montant que vos biens peuvent financer, jusqu'à 70 % de leur valeur, et la mensualité correspondante.",_simh,active="simulateurs.html",extra_head=faq_schema(_simh_faqs))


# ---------- CAS CLIENTS PRÊT HYPOTHÉCAIRE ----------
_cas_faqs=[("Ces cas sont-ils réels ?","Oui. Ce sont des dossiers financés par KAIRN, présentés de façon anonyme, sans aucun élément qui permette de reconnaître nos clients."),
 ("Faut-il donner tous ses biens en garantie ?","Non. Le prêteur ne prend en garantie que les biens nécessaires pour couvrir le montant emprunté. Dans notre premier cas, 2 biens sur 8 ont suffi à financer environ 1 million d'euros."),
 ("Une SCI peut-elle emprunter avec son bien en garantie ?","Oui. Le bien détenu par la SCI peut servir de garantie, par exemple pour rembourser le compte courant d'un associé et lui rendre ses liquidités."),
 ("Combien de temps faut-il pour obtenir un prêt hypothécaire ?","Comptez en général plusieurs semaines entre l'étude du dossier et la signature chez le notaire, selon l'estimation des biens et le prêteur. Le détail est dans notre guide sur les étapes du prêt hypothécaire.")]
def _cas(num,tag,titre,situation,besoin,solution,resultat,chiffres,lien,lien_txt):
    return f'''<section class="section{' white' if num%2 else ''}"><div class="wrap split"><div class="prose"><span class="eyebrow">Cas n° {num} · {tag}</span><h2 style="color:var(--text)">{titre}</h2>
<p><strong>La situation.</strong> {situation}</p>
<p><strong>Le besoin.</strong> {besoin}</p>
<p><strong>Notre solution.</strong> {solution}</p>
<p><strong>Le résultat.</strong> {resultat}</p>
<p><a href="{lien}">{lien_txt}</a></p></div>
<div class="panel">{ticks(chiffres)}</div></div></section>'''
_casp = page_hero('<a href="pret-hypothecaire.html">Prêt hypothécaire</a> / Cas clients',"Cas clients","Prêt hypothécaire : <span class='u'>cas clients</span> financés par KAIRN","Deux dossiers récents, présentés de façon anonyme, pour comprendre concrètement comment un patrimoine immobilier permet de financer un projet sans rien vendre.") + _cas(1,"Succession","Payer 1 million d'euros de droits de succession sans vendre",
 "Un client d'une quarantaine d'années hérite d'un patrimoine immobilier d'environ 5 millions d'euros : 8 biens, reçus en totalité.",
 "Les droits de succession s'élèvent à environ 1 million d'euros. Le patrimoine est en pierre, les droits sont à payer en euros, et notre client ne veut pas vendre.",
 "Un prêt hypothécaire amortissable sur 25 ans, garanti par 2 des 8 biens, d'une valeur totale d'environ 1,7 million d'euros. Les 6 autres biens restent libres de toute garantie.",
 "La totalité des droits de succession est financée. Notre client garde l'ensemble du patrimoine reçu.",
 [("Environ 1 M€ financés","La totalité des droits de succession."),("2 biens sur 8 en garantie","D'une valeur totale d'environ 1,7 M€ : le prêt représente moins de 60 % de cette valeur."),("25 ans","Prêt amortissable."),("0 bien vendu","Le patrimoine reste dans la famille.")],
 "guide-pret-hypothecaire-succession.html","Lire notre guide : refinancer un bien reçu en succession") + _cas(2,"SCI","Récupérer 700 000 € de compte courant d'associé",
 "Un client a apporté environ 700 000 € en compte courant d'associé à sa SCI, qui détient un bien immobilier.",
 "Cet argent est immobilisé dans la SCI. Notre client veut retrouver sa liquidité sans vendre le bien.",
 "La SCI emprunte environ 700 000 € sur 20 ans, avec le bien qu'elle détient en garantie, et rembourse le compte courant de l'associé.",
 "Notre client retrouve environ 700 000 € de liquidités. La SCI garde son bien et rembourse le prêt sur 20 ans.",
 [("Environ 700 000 € refinancés","Le compte courant d'associé est remboursé."),("Garantie : le bien de la SCI","Aucun bien personnel engagé."),("20 ans","Durée du refinancement."),("Liquidités retrouvées","Pour un nouveau projet ou un investissement.")],
 "guide-pret-hypothecaire-investisseur.html","Lire notre guide : investisseurs, dégager des liquidités") + f'''
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions</h2></div>{faq(_cas_faqs)}</div></section>
{cta_band("Votre situation ressemble à l'un de ces cas ?","Estimez d'abord ce que vos biens peuvent financer avec notre simulateur, puis un expert en prêt hypothécaire étudie votre dossier gratuitement et vous rappelle sous 24 h.")}'''
page("cas-clients-pret-hypothecaire.html","Prêt hypothécaire : cas clients (succession, SCI) | KAIRN","Deux cas réels de prêt hypothécaire : environ 1 M€ de droits de succession financés avec 2 biens sur 8 en garantie, environ 700 000 € de compte courant d'associé de SCI refinancés.",_casp,active="pret-hypothecaire.html",extra_head=faq_schema(_cas_faqs))


# ---------- CABINET ----------
team = [("Brendan Le Roux","Dirigeant, expert en prêt hypothécaire","brendan-le-roux"),("Aurélie Thouvard","Coordinatrice de financement","aurelie-thouvard"),("Valérie Le Barber","Experte en prêt immobilier et professionnel","valerie-le-barber"),("Laëtitia Leven","Experte en prêt immobilier et professionnel","laetitia-leven"),("Solen Rojouant","Experte en prêt immobilier","solen-rojouant"),("Anaïs Dietrich","Experte en prêt immobilier","anais-dietrich"),("Maxime Hellec-Duval","Expert en prêt immobilier","maxime-hellec-duval"),("Laëtitia Bernard","Experte en regroupement de crédits et prêt hypothécaire","laetitia-bernard"),("Tifenn Le Bouëdec","Experte en regroupement de crédits","tifenn-le-bouedec")]
def ini(n):
    p=n.replace("-"," ").split(); return (p[0][0]+p[-1][0]).upper()
tm = "".join(f'<a class="member" href="conseiller-{ph}.html"><img class="avatar" src="equipe/{ph}.jpg" alt="{n}" width="72" height="72" loading="lazy"><div><b>{n}</b><span>{r}</span></div></a>' for n,r,ph in team)
cab = page_hero("Le cabinet","Le cabinet","La confiance, <span class='u'>première pierre</span> de tout financement","Un cairn est un empilement de pierres qui guide le marcheur. C'est ce que nous voulons être pour vous : un repère fiable, posé pierre après pierre.") + f'''
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">Notre histoire</span><h2 style="color:var(--text)">Un cabinet indépendant, exigeant et sur mesure</h2>
<p>Après <strong>15 années dans le courtage</strong>, Brendan Le Roux a créé KAIRN pour bâtir le cabinet qu'il aurait voulu trouver comme client : indépendant, rigoureux, et capable de traiter les dossiers que d'autres laissent de côté.</p>
<p>Aujourd'hui, <strong>9 experts</strong> accompagnent nos clients depuis Lorient, en Bretagne et partout en France. Chaque dossier est étudié avec précision, chaque solution choisie avec rigueur, dans un seul objectif : servir vos intérêts.</p></div>
<div class="panel">{ticks([("Indépendance totale","Aucune banque ne nous dicte ses produits."),("Honoraires au succès","Rien à payer avant l'obtention de votre financement."),("Un interlocuteur dédié","En agence, en visio ou par téléphone."),("Un parcours sécurisé","Espace client et signature électronique.")])}</div>
</div></section>
<section class="section white" style="padding-block:40px"><div class="wrap">{stats()}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">L'équipe</span><h2>9 experts à votre service</h2></div><div class="team">{tm}</div></div></section>
<section class="section white" id="methode"><div class="wrap"><div class="section-head"><span class="eyebrow">Notre méthode</span><h2>Quatre étapes, un conseiller dédié</h2></div>
<div class="steps">
<div class="step-card"><div class="n">1</div><h3>Mise en place du dossier</h3><ul><li>Ouverture de votre espace client sécurisé</li><li>Collecte des pièces justificatives</li><li>Vérification de chaque document</li></ul></div>
<div class="step-card"><div class="n">2</div><h3>Étude du projet</h3><ul><li>Analyse complète de faisabilité</li><li>Rendez-vous avec votre courtier dédié</li><li>Optimisation du montage financier</li><li>Attestation de financement si nécessaire</li></ul></div>
<div class="step-card"><div class="n">3</div><h3>Recherche de financement</h3><ul><li>Signature du mandat de recherche</li><li>Sollicitation simultanée de nos partenaires</li><li>Analyse comparative des propositions</li><li>Choix de l'établissement le plus adapté</li></ul></div>
<div class="step-card"><div class="n">4</div><h3>Finalisation et suivi</h3><ul><li>Vérification des offres de prêt</li><li>Coordination avec banque et notaire</li><li>Suivi jusqu'au déblocage des fonds</li></ul></div>
</div></div></section>
<section class="section dark" id="recrutement">{HEXWM}<div class="wrap split">
<div><span class="eyebrow">Recrutement</span><h2 style="margin-top:14px">Rejoignez KAIRN</h2><p class="lead" style="margin-top:16px">Courtier confirmé, conseiller bancaire, mandataire ou en reconversion : nous recrutons partout en France pour accompagner notre croissance.</p>
<div style="margin-top:24px">{ticks([("Liberté et structure","Votre autonomie, avec des outils performants et un cadre clair."),("Rémunération à la performance","Un commissionnement attractif, transparent et évolutif."),("Équipe et formation","Un vrai collectif et un accompagnement continu.")]).replace('<b>','<b style="color:#fff">').replace('<span>','<span style="color:#c3d3dc">').replace('class="ticks"','class="ticks" style="--x:0"')}</div></div>
<form class="lead-card" data-form="Candidature" novalidate><div class="form-body"><h2>Candidater</h2><p class="sub-title">Nous étudions chaque candidature avec attention.</p><div style="height:16px"></div>
<div class="row2"><div class="field"><label for="r-nom">Nom et prénom</label><input id="r-nom" name="nom" autocomplete="name" required></div><div class="field"><label for="r-tel">Téléphone</label><input id="r-tel" name="telephone" type="tel" required></div></div>
<div class="row2"><div class="field"><label for="r-mail">E-mail</label><input id="r-mail" name="email" type="email" required></div><div class="field"><label for="r-profil">Votre profil</label><select id="r-profil" name="profil"><option>Courtier expérimenté</option><option>Conseiller bancaire</option><option>Mandataire</option><option>Reconversion</option><option>Autre</option></select></div></div>
<div class="field"><label for="r-msg">Quelques mots sur vous</label><textarea id="r-msg" name="message"></textarea></div>
<input class="hp" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="check"><input type="checkbox" id="r-rgpd" required> J'accepte que KAIRN conserve ma candidature pour la durée du recrutement.</label>
<div style="margin-top:16px"><button class="btn btn-primary" type="submit">Envoyer ma candidature {I["arrow"]}</button></div></div>
<div class="done" hidden>{I["done"]}<h3>Candidature reçue</h3><p class="fine">Nous revenons vers vous rapidement.</p></div><div class="fail done" hidden><h3>L'envoi n'a pas abouti</h3><p class="fine">Écrivez-nous à {MAIL}.</p></div></form>
</div></section>
{cta_band()}'''
def team_schema():
    import json as _j
    org={"@id":"https://kairn-finance.com/#kairn"}
    d={"@context":"https://schema.org","@graph":[
      {"@type":"AboutPage","@id":"https://kairn-finance.com/cabinet.html","name":"Le cabinet KAIRN","about":org,"mainEntity":org},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":"https://kairn-finance.com/"},{"@type":"ListItem","position":2,"name":"Le cabinet","item":"https://kairn-finance.com/cabinet.html"}]}]+[
      {"@type":"Person","@id":f"https://kairn-finance.com/cabinet.html#{ph}","name":n,"jobTitle":r,"url":f"https://kairn-finance.com/conseiller-{ph}.html","image":f"https://kairn-finance.com/equipe/portrait/{ph}.jpg","worksFor":org,"workLocation":{"@type":"Place","name":"Lorient"}} for n,r,ph in team]}
    return '<script type="application/ld+json">'+_j.dumps(d,ensure_ascii=False)+'</script>'
page("cabinet.html","Le cabinet KAIRN · Courtiers à Lorient","KAIRN, cabinet de courtage en financement fondé par Brendan Le Roux à Lorient : 9 experts, 15 ans d'expérience, une méthode en 4 étapes. Recrutement ouvert.",cab, extra_head=team_schema())

# ---------- PARTENAIRES ----------
def logos(items):
    out=[]
    for nom,f in items:
        inner = f'<img src="partenaires/{f}.png" alt="{nom}" loading="lazy">' if f else f'<span class="logo-txt">{nom}</span>'
        out.append(f'<figure class="logo-tile">{inner}<figcaption>{nom}</figcaption></figure>')
    return '<div class="logos">'+"".join(out)+'</div>'
banques=[("La Banque Postale","lbp"),("Caisse d'Épargne Bretagne Pays de Loire","cebpl"),("Crédit Coopératif","ccoop"),("CCF","ccf"),("Société Générale","sg"),("BNP Paribas","bnp"),("CIC","cic"),("Crédit Agricole du Morbihan","ca"),("Banque Populaire Grand Ouest","bpgo"),("Crédit Mutuel de Bretagne","cmb"),("LCL","lcl")]
part = page_hero("Nos partenaires","Nos partenaires","Un réseau solide <span class='u'>à votre service</span>","Banques, notaires, spécialistes de l'assurance de prêt : nous travaillons main dans la main avec les acteurs qui comptent dans votre projet.") + f'''
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">Banques</span><h2>Les banques avec lesquelles nous travaillons</h2><p class="lead">Pour chaque dossier, nous consultons plusieurs établissements en même temps et vous présentons l'offre la plus adaptée, pas celle d'une seule banque.</p></div>{logos(banques)}</div></section>
<section class="section white"><div class="wrap split">
<div><div class="section-head"><span class="eyebrow">Notaires</span><h2>Les notaires, à chaque étape</h2><p class="lead">De la promesse de vente à la signature de l'acte, nous coordonnons votre financement avec votre notaire pour que les fonds soient prêts le jour J.</p></div>{logos([("Notaires de France","notaires"),("Notaire &amp; Breton","notaire-breton")])}</div>
<div><div class="section-head"><span class="eyebrow">Assurance de prêt</span><h2>Assurance emprunteur</h2><p class="lead">Pour trouver la meilleure couverture au meilleur prix, nous passons par des intermédiaires spécialisés de l'assurance de prêt.</p></div>{logos([("Assurea","assurea"),("Digital Insure","digital-insure")])}</div>
</div></section>
<section class="section"><div class="wrap split">
<div><div class="section-head"><span class="eyebrow">Vente immobilière</span><h2>Choizimmo, pour choisir son agence</h2><p class="lead">Choizimmo est un comparateur gratuit et sans engagement qui aide les vendeurs à choisir l'agence immobilière la plus adaptée à leur bien, à partir des ventes enregistrées par l'État (DVF). Le vendeur estime son bien en ligne, puis un conseiller le visite, affine le prix et lui présente les agences qui vendent le mieux les biens comme le sien.</p><p style="margin-top:14px"><a class="btn btn-outline" href="https://choizimmo.fr">Découvrir Choizimmo {I["arrow"]}</a></p></div></div>
<div><a href="https://choizimmo.fr" style="display:inline-block;text-decoration:none">{logos([("Choizimmo","choizimmo")])}</a></div>
</div></section>
<section class="section white"><div class="wrap split">
<div><div class="section-head"><span class="eyebrow">Marchands de biens</span><h2>LeBonFlip, la communauté des marchands de biens</h2><p class="lead">LeBonFlip réunit des marchands de biens de toute la France autour d'une communauté d'entraide, d'outils gratuits comme un simulateur de marge, d'une newsletter et d'un club privé pour sécuriser ses opérations. De notre côté, nous accompagnons les marchands de biens dans le financement de leurs opérations d'achat-revente, en nom propre comme en société.</p><p style="margin-top:14px"><a class="btn btn-outline" href="https://lebonflip.com">Découvrir LeBonFlip {I["arrow"]}</a> <a class="btn btn-outline" href="guide-pret-marchand-de-biens.html">Financer une opération de marchand de biens {I["arrow"]}</a></p></div></div>
<div><a href="https://lebonflip.com" style="display:inline-block;text-decoration:none">{logos([("LeBonFlip","lebonflip")])}</a></div>
</div></section>
<section class="section" style="padding-block:28px 0"><div class="wrap"><p class="fine">Liste non exhaustive. Les marques et logos cités appartiennent à leurs propriétaires respectifs. KAIRN est un courtier indépendant : aucun de ces établissements ne détient de participation dans le cabinet.</p></div></section>
{cta_band()}'''
page("partenaires.html","Nos partenaires · Banques, notaires et assureurs · KAIRN","Les banques, notaires, spécialistes de l'assurance de prêt et partenaires immobiliers (Choizimmo, LeBonFlip) avec lesquels KAIRN, courtier à Lorient, travaille pour financer votre projet.",part)

def _rv(txt, nom, ctx):
    return f'<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>« {txt} »</p><footer><b>{nom}</b>{ctx} · Avis Google</footer></article>'
_AV_IMMO = [
 ("Pour un premier achat immobilier, je suis vraiment contente d'avoir pu compter sur lui. Il a été présent du début à la fin, toujours joignable quand j'avais une question ou un doute, et surtout très investi dans mon dossier.","Chloé L.","Premier achat · Maxime"),
 ("Toujours disponible, réactive et à l'écoute, elle a su me guider et me conseiller à chaque étape avec professionnalisme et bienveillance. Je recommande les yeux fermés !","Loann C.","Premier achat · Solen"),
 ("Disponible, réactif et toujours de très bon conseil, il a parfaitement analysé notre dossier et nous a trouvé la meilleure offre pour l'achat de notre résidence principale.","Alexandre L.","Résidence principale · Brendan"),
 ("J'ai refait appel au cabinet 9 ans après pour un autre achat immobilier ! J'ai pu retrouver une seconde fois Valérie Le Barber.","Emmanuelle J.","Deuxième achat · Valérie"),
 ("Un véritable pilier du début à la fin. […] Présent à chaque étape, rassurant et toujours disponible, il nous a permis de traverser ce projet en toute sérénité.","Sylvie C.","Projet immobilier · Maxime"),
 ("Valérie et Aurélie, duo de choc. […] l'acquisition de mon appartement sur Lorient malgré le contexte actuel du marché !","Vincent G.","Appartement à Lorient · Valérie et Aurélie"),
 ("Grâce à son professionnalisme, sa disponibilité et son écoute, notre projet a pu se concrétiser dans les meilleures conditions.","Kilian L.","Projet immobilier · Solen"),
 ("Un gain de temps, le stress et toute la partie négociation avec les banquiers en moins […] alors faites appel à Kairn sans hésiter.","Manon T.","Projet immobilier"),
 ("Deuxième financement obtenu avec de très bons taux. […] Ils vous accompagnent jusqu'à la signature du bien en s'assurant du bon déblocage des fonds pour l'acte de vente.","Ludo B.","Deuxième financement · Brendan"),
]
_AV_PRO = [
 ("C'est notre 3ème projet avec eux, en perso et en pro, et c'est une réussite à chaque fois. Grâce au talent de Valérie Le Barber, notre entreprise va pouvoir s'installer dans un local sur mesure en 2027 !","Mathieu C.","Prêt professionnel · Valérie"),
 ("A su négocier le meilleur taux possible avec les banques pour l'achat de mon cabinet d'orthophonie.","Mathilde F.","Profession libérale · Laëtitia"),
 ("Un grand merci à toute l'équipe, et particulièrement à Valérie Le Barber et Aurélie Thouvard […] Notre projet était complexe.","Léa","Projet pro et perso"),
]
_AV_COMPLEXE = [
 ("Merci infiniment à Valérie qui nous a sorti plusieurs offres avec un dossier compliqué […] nous avons enfin notre maison.","Edwin L.","Dossier complexe · Valérie"),
 ("Il a tout de suite compris notre situation et notre projet, surtout après les mauvais conseils que nous avions reçus de notre banque.","Alexandre N.","Jeune couple · Maxime"),
 ("Accompagnés dans notre acquisition malgré un dossier difficile. Très professionnel et à l'écoute.","Charlotte G.","Acquisition · Maxime"),
]
def _rvs(l): return '<div class="reviews">'+"".join(_rv(*x) for x in l)+'</div>'
avis_body = page_hero("Avis clients","Avis clients","5,0 sur 208 avis <span class='u'>Google</span>","Ce que nos clients disent de KAIRN, courtier à Lorient depuis 2012 : prêt immobilier, prêt professionnel, dossiers complexes. Des avis réels, publiés sur notre fiche Google.") + f'''
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">La note</span><h2>5,0 sur 5, sur 208 avis</h2><p class="lead">Tous les avis sont publiés par nos clients sur Google, où chacun peut les lire. Nous répondons à chacun d'eux. Les extraits ci-dessous sont fidèles ; « […] » signale une coupure.</p></div>
<p><a class="btn btn-primary" href="https://www.google.com/maps/search/?api=1&query=KAIRN+8+mail+Jeanne+Villepreux+Lorient" rel="noopener">Voir tous les avis sur Google {I["arrow"]}</a></p></div></section>
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Prêt immobilier</span><h2>Premier achat, résidence principale, nouveau projet</h2></div>{_rvs(_AV_IMMO)}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">Prêt professionnel</span><h2>Entreprises et professions libérales</h2></div>{_rvs(_AV_PRO)}</div></section>
<section class="section white"><div class="wrap"><div class="section-head"><span class="eyebrow">Dossiers complexes</span><h2>Quand la banque avait dit non, ou presque</h2></div>{_rvs(_AV_COMPLEXE)}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">Vous êtes client ?</span><h2>Donnez votre avis</h2><p class="lead">Votre retour aide d'autres familles et entreprises à choisir leur courtier.</p></div><p><a class="btn btn-primary" href="https://g.page/r/CaiETe6vnS8LEBM/review" rel="noopener">Laisser un avis sur Google {I["arrow"]}</a></p></div></section>
{cta_band()}'''
page("avis-clients.html","Avis clients KAIRN : 5,0 sur 208 avis Google · Courtier à Lorient","Les avis de nos clients sur KAIRN, courtier en crédit à Lorient depuis 2012 : 5,0 sur 208 avis Google, en prêt immobilier, prêt professionnel et dossiers complexes.",avis_body)

# ---------- CONTACT ----------
opts = [("immo","Crédit immobilier"),("pro","Prêt professionnel"),("rachat","Regroupement de crédits"),("hypo","Prêt hypothécaire"),("assurance","Assurance de prêt"),("seniors","Viager hypothécaire ou réméré"),("autre","Autre demande")]
oh = "".join(f'<option data-key="{k}" value="{l}">{l}</option>' for k,l in opts)
contact = page_hero("Contact","Contact","Parlons de <span class='u'>votre projet</span>","Laissez-nous vos coordonnées : un expert vous rappelle sous 24 h ouvrées pour une première analyse gratuite et sans engagement.") + f'''
<section class="section"><div class="wrap split">
<form class="panel" data-form="Contact" novalidate style="box-shadow:var(--shadow)"><div class="form-body"><h2 style="font-size:1.2rem;letter-spacing:.06em">Demande d'étude gratuite</h2><div style="height:18px"></div>
<div class="field"><label for="c-besoin">Votre projet</label><select id="c-besoin" name="besoin">{oh}</select></div>
<div class="row2"><div class="field"><label for="c-nom">Nom et prénom</label><input id="c-nom" name="nom" autocomplete="name" required></div><div class="field"><label for="c-ville">Ville</label><input id="c-ville" name="ville" autocomplete="address-level2"></div></div>
<div class="row2"><div class="field"><label for="c-tel">Téléphone</label><input id="c-tel" name="telephone" type="tel" autocomplete="tel" required></div><div class="field"><label for="c-mail">E-mail</label><input id="c-mail" name="email" type="email" autocomplete="email"></div></div>
<div class="field"><label for="c-creneau">Quand vous rappeler ?</label><select id="c-creneau" name="creneau"><option>Dès que possible</option><option>Le matin (9h–12h)</option><option>L'après-midi (13h30–18h)</option><option>Le samedi</option></select></div>
<div class="field"><label for="c-msg">Votre projet en quelques mots (facultatif)</label><textarea id="c-msg" name="message" placeholder="Montant, type de bien, situation…"></textarea></div>
<input class="hp" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="check"><input type="checkbox" id="c-rgpd" required> J'accepte d'être recontacté par KAIRN au sujet de mon projet. <a href="mentions-legales.html#confidentialite">Données personnelles</a></label>
<div style="margin-top:18px"><button class="btn btn-primary" type="submit">Être rappelé sous 24 h {I["arrow"]}</button></div>
<p class="fine">Gratuit et sans engagement. Aucun versement ne peut vous être demandé avant l'obtention de votre prêt.</p></div>
<div class="done" hidden>{I["done"]}<h3>Demande bien reçue</h3><p class="fine">Un expert KAIRN vous rappelle sous 24 h ouvrées.</p></div><div class="fail done" hidden><h3>L'envoi n'a pas abouti</h3><p class="fine">Appelez-nous au <span class="num">{PHONE}</span>.</p></div></form>
<div style="display:grid;gap:18px">
<div class="panel">{ticks([("Par téléphone", PHONE + ""),("Par e-mail", MAIL),("À l'agence", ADDR),("Horaires","Lundi au jeudi 9h–12h / 13h30–18h, vendredi jusqu'à 17h · samedi sur rendez-vous")])}</div>
<div class="panel" style="background:var(--ink);color:#fff;border-color:var(--ink)"><span class="eyebrow" style="color:#a9c1cf">Nos engagements</span><ul class="ticks" style="margin-top:14px">
<li>{I["clock"]}<div><b style="color:#fff">Réponse sous 24 h ouvrées</b></div></li><li>{I["gift"]}<div><b style="color:#fff">Étude de financement gratuite</b></div></li><li>{I["shield"]}<div><b style="color:#fff">Calcul gratuit de votre économie d'assurance</b></div></li><li>{I["euro"]}<div><b style="color:#fff">Honoraires uniquement en cas de succès</b></div></li></ul></div>
<div class="panel"><b>Attention aux faux sites.</b> Notre seul site est kairn-finance.com et nos e-mails se terminent par @kairn-finance.fr. Nous ne demandons jamais d'argent avant le déblocage de votre prêt. <a href="bmb-financement.html#usurpation">En savoir plus</a></div>
<a class="btn btn-outline" href="https://www.google.com/maps/search/?api=1&query=8+mail+Jeanne+Villepreux-Power+56100+Lorient" rel="noopener">Voir l'agence sur la carte {I["arrow"]}</a>
</div></div></section>'''
page("contact.html","Contact · KAIRN, courtier à Lorient","Contactez KAIRN, courtier en financement à Lorient : étude gratuite, rappel sous 24 h ouvrées. 06 44 31 10 93, 8 mail Jeanne Villepreux-Power.",contact)

# ---------- MENTIONS ----------
T = lambda s: f'<span class="todo">{s}</span>'
ml = page_hero("Mentions légales","Informations légales","Mentions légales","Informations réglementaires sur KAIRN, nom commercial de BMB Financement.") .replace('<div class="hero-actions">','<div class="hero-actions" hidden>') + f'''
<section class="section"><div class="wrap legal-doc">
<section><h2>Éditeur du site</h2><p>BMB Financement, exerçant sous le nom commercial KAIRN. Siège social : {ADDR}. RCS Lorient 800 090 607. Téléphone : {PHONE}. E-mail : {MAIL}. Directeur de la publication : Brendan Le Roux.</p></section>
<section><h2>Statut réglementaire</h2><p>BMB Financement est immatriculée au registre unique des intermédiaires en assurance, banque et finance (ORIAS) sous le n° 14003265, en qualité de :</p><ul><li>courtier en opérations de banque et en services de paiement (COBSP) ;</li><li>mandataire d'intermédiaire en opérations de banque et en services de paiement (MIOBSP) ;</li><li>mandataire d'intermédiaire d'assurance (MIA).</li></ul><p>Cette immatriculation est vérifiable sur <a href="https://www.orias.fr" rel="noopener">www.orias.fr</a>. Le cabinet est membre de l'ANACOFI Courtage (anciennement COURTENSIA), association professionnelle d'intermédiaires en opérations de banque et d'assurance agréée par l'ACPR.</p>
<p>Activité placée sous le contrôle de l'Autorité de contrôle prudentiel et de résolution (ACPR), 4 place de Budapest, CS 92459, 75436 Paris Cedex 09.</p>
<p>Responsabilité civile professionnelle : contrat n° BZIOB0001461 souscrit auprès de Lloyd's Insurance Company SA, par l'intermédiaire de +Simple (2 rue Grignan, 13001 Marseille), couvrant les activités d'intermédiaire en opérations de banque et en services de paiement et d'intermédiaire d'assurance.</p>
<p>Partenaires bancaires : la liste des établissements avec lesquels le cabinet travaille est communiquée sur simple demande.</p>
<p><strong>Aucun versement, de quelque nature que ce soit, ne peut être exigé d'un particulier avant l'obtention d'un ou plusieurs prêts d'argent.</strong></p></section>
<section><h2>Réclamations et médiation</h2><p>Pour toute réclamation, écrivez à {MAIL} ou à l'adresse du siège. Nous accusons réception sous 10 jours ouvrables et répondons sous 2 mois au plus. En cas de désaccord, vous pouvez saisir gratuitement le médiateur choisi par le cabinet : l'IEAM (Institut d'Expertise, d'Arbitrage et de Médiation), <a href="https://www.ieam.eu" rel="noopener">www.ieam.eu</a>.</p></section>
<section><h2>Hébergement</h2><p>OVH SAS, 2 rue Kellermann, 59100 Roubaix, France.</p></section>
<section id="confidentialite"><h2>Données personnelles</h2><p>Les informations transmises via nos formulaires (nom, coordonnées, projet) sont utilisées uniquement pour étudier votre demande et vous recontacter. Elles sont destinées aux équipes de KAIRN et, avec votre accord, aux établissements sollicités pour votre financement. Elles sont conservées 3 ans après le dernier contact, puis supprimées.</p>
<p>Conformément au RGPD, vous disposez d'un droit d'accès, de rectification, d'effacement, d'opposition et de portabilité. Pour l'exercer : {MAIL}. Vous pouvez aussi saisir la CNIL (www.cnil.fr).</p>
<p>Ce site n'utilise pas de cookies publicitaires.</p><h3>Mesure d'audience</h3><p>Pour connaître la fréquentation du site, nous utilisons Plausible Analytics, un outil hébergé dans l'Union européenne qui ne dépose aucun cookie et ne collecte aucune donnée personnelle : les statistiques sont anonymes et agrégées (pages vues, provenance, type d'appareil). Aucune donnée n'est revendue ni utilisée à des fins publicitaires.</p></section>
<section><h2>Propriété intellectuelle</h2><p>Le nom KAIRN, le logo et l'ensemble des contenus de ce site sont la propriété de BMB Financement. Toute reproduction sans autorisation est interdite.</p></section>
<section><h2>Simulateurs</h2><p>Les résultats des simulateurs sont indicatifs et ne constituent ni une offre de prêt ni un engagement. Seule l'étude de votre dossier par un établissement prêteur permet de déterminer les conditions définitives.</p></section>
</div></section>'''
page("mentions-legales.html","Mentions légales · KAIRN","Mentions légales, statut ORIAS, médiation et politique de données personnelles de KAIRN (BMB Financement).",ml)

# ---------- BMB FINANCEMENT (identité officielle, anti-usurpation) ----------
BMB_FAQS = [
 ("Quel est le lien entre BMB Financement et KAIRN ?","KAIRN est le nom commercial de BMB Financement. C'est la même société : BMB Financement, RCS Lorient 800 090 607, immatriculée à l'ORIAS sous le n° 14003265, dirigée par Brendan Le Roux."),
 ("Quel est le site officiel de BMB Financement ?","Le seul site officiel de BMB Financement est kairn-finance.com. Nos adresses e-mail se terminent toutes par @kairn-finance.fr et notre numéro est le 06 44 31 10 93. Tout autre site qui utilise notre nom n'est pas le nôtre."),
 ("BMB Financement est-il un courtier agréé ?","Oui. BMB Financement est immatriculée à l'ORIAS sous le n° 14003265 en qualité de courtier en opérations de banque et en services de paiement (COBSP), de mandataire d'intermédiaire en opérations de banque (MIOBSP) et de mandataire d'intermédiaire d'assurance (MIA). Le cabinet est adhérent de l'ANACOFI Courtage."),
 ("Un courtier peut-il me demander de l'argent avant mon prêt ?","Non. La loi interdit à un intermédiaire en crédit de percevoir la moindre somme avant le versement effectif des fonds prêtés. Si l'on vous demande des frais, une caution ou un dépôt avant le déblocage de votre prêt, c'est une arnaque."),
 ("Comment vérifier que je parle bien à KAIRN ?","Appelez-nous au 06 44 31 10 93, le numéro affiché sur ce site, ou passez à l'agence au 8 mail Jeanne Villepreux-Power à Lorient. Vous pouvez aussi vérifier notre immatriculation n° 14003265 sur orias.fr."),
]
bmb_body = page_hero("BMB Financement","Site officiel","BMB Financement, <span class='u'>c'est KAIRN</span>","BMB Financement exerce sous le nom commercial KAIRN : courtier en crédit à Lorient, immatriculé à l'ORIAS sous le n° 14003265. Voici nos seules coordonnées officielles.") + f'''
<section class="section"><div class="wrap split">
<div class="section-head"><span class="eyebrow">Identité</span><h2>Qui est BMB Financement ?</h2><p class="lead">Une seule société, un seul nom commercial, un seul site.</p></div>
<div class="panel">{ticks([
 ("Raison sociale","BMB Financement, RCS Lorient 800 090 607"),
 ("Nom commercial","KAIRN"),
 ("Statut","Immatriculée à l'ORIAS sous le n° 14003265 : COBSP, MIOBSP, MIA. Adhérent de l'ANACOFI Courtage."),
 ("Dirigeant","Brendan Le Roux"),
 ("Agence", ADDR),
 ("Site officiel","kairn-finance.com, et aucun autre"),
 ("Téléphone", PHONE),
 ("E-mail","Toutes nos adresses se terminent par @kairn-finance.fr")])}</div>
</div></section>
<section class="section white" id="usurpation"><div class="wrap split">
<div class="section-head"><span class="eyebrow">Sécurité</span><h2>Attention aux faux sites</h2><p class="lead">Des escrocs copient parfois le nom, le numéro ORIAS ou le logo de vrais courtiers pour obtenir de l'argent ou des documents personnels.</p></div>
<div class="panel"><p><b>Nous ne vous demanderons jamais :</b></p>
<ul class="ticks" style="margin-top:10px">
<li>{I["shield"]}<div><b>De l'argent avant le déblocage de votre prêt</b><span>Frais de dossier, caution, assurance à payer d'avance : c'est interdit par la loi.</span></div></li>
<li>{I["shield"]}<div><b>Un virement vers un compte de particulier ou à l'étranger</b><span>Ni paiement en cryptomonnaie, en coupon ou en carte prépayée.</span></div></li>
<li>{I["shield"]}<div><b>Vos codes bancaires</b><span>Ni mot de passe, ni code reçu par SMS.</span></div></li></ul>
<p style="margin-top:16px"><b>Un doute ?</b> Appelez-nous au <a class="num" href="tel:{TEL}">{PHONE}</a> avant tout envoi d'argent ou de documents. Si vous pensez avoir été victime d'un faux site, déposez plainte et signalez-le sur <a href="https://www.internet-signalement.gouv.fr" rel="noopener">internet-signalement.gouv.fr</a> et sur <a href="https://signal.conso.gouv.fr" rel="noopener">signal.conso.gouv.fr</a>.</p></div>
</div></section>
<section class="section"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions sur BMB Financement</h2></div>{faq(BMB_FAQS)}</div></section>
{cta_band()}'''
page("bmb-financement.html","BMB Financement · Site officiel de KAIRN, courtier à Lorient",
 "BMB Financement exerce sous le nom KAIRN, courtier en crédit à Lorient (ORIAS 14003265). Site officiel, coordonnées vérifiées et conseils contre les faux sites.",
 bmb_body, active="cabinet.html", extra_head=faq_schema(BMB_FAQS))
