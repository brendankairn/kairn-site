# Guides prêt professionnel et assurance de prêt ajoutés le 19 décembre 2026 (référencement sur tous les métiers, demande de Brendan).
# Faits vérifiables seulement : loi Lemoine (questionnaire de santé, droit à l'oubli de 5 ans), convention AERAS (3 niveaux),
# délai de réponse de 10 jours ouvrés. Aucun taux, aucun barème d'assurance, aucune banque nommée.
# Organismes publics ou associatifs cités car connus de tous : Bpifrance, Initiative France, Réseau Entreprendre.

GUIDES_PRO_ASSUR = [
dict(
  f="guide-pret-creation-entreprise.html",
  date="2026-12-19",
  court="Financer une création d'entreprise",
  tag="Prêt professionnel",
  seo=("Création d'entreprise : comment financer le démarrage | KAIRN",
       "Apport, prêt bancaire, prêt d'honneur, garantie Bpifrance, prévisionnel : comment se finance une création d'entreprise et ce que la banque regarde dans votre dossier."),
  h1="Création d'entreprise : comment financer le démarrage",
  chapo="Une création d'entreprise se finance rarement avec un seul prêt. Apport, prêt bancaire, prêt d'honneur et garanties se combinent. Voici comment les assembler, et ce que la banque attend de votre dossier.",
  minutes=6,
  points=[("Un apport","Souvent complété par un prêt d'honneur."),
          ("Un prêt bancaire","Pour les investissements de départ."),
          ("Un prévisionnel","C'est lui qui convainc le banquier.")],
  body='''
<h2 id="plan">Le plan de financement d'une création</h2>
<p>Le plan de financement met face à face vos <strong>besoins</strong> (matériel, travaux, stock, frais d'installation, trésorerie de départ) et vos <strong>ressources</strong> (apport, prêts, aides). Il doit s'équilibrer, et prévoir une marge pour les premiers mois, qui coûtent souvent plus que prévu.</p>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Ressource</th><th scope="col">Ce qu'elle finance</th><th scope="col">À savoir</th></tr></thead>
<tbody>
<tr><th scope="row">L'apport personnel</th><td>La part que la banque ne prête pas</td><td>Les banques attendent souvent 20 à 30 % du projet</td></tr>
<tr><th scope="row">Le prêt d'honneur</th><td>Renforce l'apport</td><td>Prêt personnel sans intérêts ni garantie, accordé par des réseaux comme Initiative France ou Réseau Entreprendre</td></tr>
<tr><th scope="row">Le prêt bancaire</th><td>Les investissements : matériel, travaux, fonds</td><td>Durée calée sur celle des biens financés</td></tr>
<tr><th scope="row">La garantie</th><td>Rassure la banque</td><td>Caution personnelle, nantissement, ou garantie d'un organisme comme Bpifrance</td></tr>
<tr><th scope="row">Le crédit-bail</th><td>Véhicules et matériel</td><td>Vous louez le bien avec une option d'achat, sans mobiliser d'apport</td></tr>
</tbody></table></div>

<h2 id="banque">Ce que la banque regarde</h2>
<ul class="guide-list">
<li><b>Vous.</b> Votre parcours, votre expérience du métier, votre implication personnelle et financière.</li>
<li><b>Le marché.</b> La clientèle visée, la concurrence locale, l'emplacement pour un commerce.</li>
<li><b>Le prévisionnel.</b> Un chiffre d'affaires réaliste, des charges complètes, et un résultat qui permet de rembourser le prêt et de vous rémunérer.</li>
<li><b>La cohérence.</b> Un projet où les montants, les durées et les garanties se tiennent.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Nous relisons votre prévisionnel avec un regard de banquier, nous construisons le plan de financement et nous présentons le dossier à plusieurs établissements, y compris ceux qui financent le plus votre secteur. Notre cabinet est à Lorient, et nous accompagnons les créateurs en Bretagne et partout en France.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Peut-on créer une entreprise sans apport ?","C'est difficile avec un prêt bancaire seul. Un prêt d'honneur ou une aide à la création peut constituer tout ou partie de l'apport attendu par la banque."),
        ("Faut-il une caution personnelle ?","Souvent, au moins en partie. Une garantie d'un organisme spécialisé peut réduire la part couverte par votre caution. Nous négocions ce point avec la banque."),
        ("Combien de temps pour obtenir un prêt de création ?","Comptez en général quelques semaines une fois le dossier complet. Un prévisionnel solide dès le départ évite les allers-retours.")]
),
dict(
  f="guide-pret-reprise-entreprise.html",
  date="2026-12-19",
  court="Financer une reprise d'entreprise",
  tag="Prêt professionnel",
  seo=("Reprise d'entreprise ou de fonds de commerce : le financement | KAIRN",
       "Rachat d'un fonds de commerce, de parts sociales ou d'une clientèle : montage, apport, garanties, crédit vendeur et ce que la banque analyse avant de financer une reprise."),
  h1="Reprise d'entreprise ou de fonds de commerce : le financement",
  chapo="Reprendre une entreprise qui tourne rassure les banques : il y a un historique, des clients, des comptes. Encore faut-il que le prix soit cohérent avec ce que l'activité peut rembourser. Voici comment se monte le financement d'une reprise.",
  minutes=6,
  points=[("Fonds ou parts","Deux montages, deux logiques."),
          ("Le prix","Doit être remboursable par l'activité."),
          ("Les garanties","Nantissement, caution, organismes.")],
  body='''
<h2 id="fonds-parts">Racheter un fonds ou des parts sociales</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col"></th><th scope="col">Rachat du fonds de commerce</th><th scope="col">Rachat des parts sociales</th></tr></thead>
<tbody>
<tr><th scope="row">Ce que vous achetez</th><td>La clientèle, le nom, le droit au bail, le matériel</td><td>La société entière, avec son actif et son passif</td></tr>
<tr><th scope="row">Qui emprunte</th><td>Vous ou votre nouvelle société</td><td>Souvent une société holding créée pour l'occasion</td></tr>
<tr><th scope="row">Remboursement</th><td>Par le résultat de l'activité</td><td>Par les dividendes remontés à la holding</td></tr>
<tr><th scope="row">Points de vigilance</th><td>Durée restante du bail, état du matériel</td><td>Dettes, litiges, garantie d'actif et de passif</td></tr>
</tbody></table></div>

<h2 id="prix">Le prix doit être remboursable</h2>
<p>La banque part des comptes des dernières années pour vérifier que l'activité dégage assez de résultat pour rembourser le prêt, vous rémunérer et garder une marge. Un prix trop élevé se voit tout de suite : c'est souvent là que se joue la négociation avec le cédant.</p>

<h2 id="montage">Les briques du montage</h2>
<ul class="guide-list">
<li><b>L'apport</b>, que la banque attend en général autour de 20 à 30 % du projet, et que peut compléter un prêt d'honneur.</li>
<li><b>Le prêt bancaire</b>, souvent sur 5 à 7 ans pour un fonds de commerce.</li>
<li><b>Le crédit vendeur</b> : le cédant accepte qu'une partie du prix soit payée plus tard. C'est un signal de confiance très apprécié des banques.</li>
<li><b>Les garanties</b> : nantissement du fonds ou des parts, caution personnelle limitée, garantie d'un organisme comme Bpifrance.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Nous analysons les comptes avec vous, nous vérifions que le prix et le montage tiennent, puis nous présentons le dossier à plusieurs banques. Nous accompagnons les repreneurs à Lorient, en Bretagne et partout en France.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Quels documents fournir pour une reprise ?","Les trois derniers bilans de l'entreprise, le projet de compromis ou de protocole, votre prévisionnel, votre parcours et, pour un fonds, le bail commercial."),
        ("Le cédant peut-il m'aider à financer ?","Oui, avec un crédit vendeur ou un accompagnement après la vente. Les banques y voient un gage de sérieux."),
        ("Faut-il créer une holding ?","Ce n'est pas obligatoire, mais c'est fréquent pour un rachat de parts sociales. Le choix se fait avec votre expert-comptable.")]
),
dict(
  f="guide-achat-murs-professionnels-sci.html",
  date="2026-12-19",
  court="Acheter ses murs professionnels",
  tag="Prêt professionnel",
  seo=("Acheter ses murs professionnels : en direct ou via une SCI | KAIRN",
       "Local commercial, bureau, cabinet, atelier : acheter en nom propre, par votre société ou par une SCI, avec un bail à votre entreprise. Avantages, financement et points de vigilance."),
  h1="Acheter ses murs professionnels : en direct ou via une SCI",
  chapo="Arrêter de payer un loyer et se constituer un patrimoine : c'est l'idée de l'achat des murs. Le montage le plus courant passe par une SCI qui loue le local à votre entreprise. Voici les options et comment elles se financent.",
  minutes=5,
  points=[("Trois montages","En nom propre, par la société, par une SCI."),
          ("La SCI","Loue le local à votre entreprise."),
          ("Le loyer","Rembourse le prêt de la SCI.")],
  body='''
<h2 id="montages">Les trois façons d'acheter</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Montage</th><th scope="col">Principe</th><th scope="col">À savoir</th></tr></thead>
<tbody>
<tr><th scope="row">Par une SCI</th><td>Une société civile achète le local et le loue à votre entreprise</td><td>Le plus courant : le patrimoine est séparé de l'activité</td></tr>
<tr><th scope="row">Par votre société</th><td>L'entreprise achète et inscrit le local à son bilan</td><td>Le bien suit le sort de l'entreprise, y compris en cas de cession</td></tr>
<tr><th scope="row">En nom propre</th><td>Vous achetez personnellement et louez à votre entreprise</td><td>Simple, mais moins souple pour la transmission</td></tr>
</tbody></table></div>
<p>Le choix dépend de votre situation fiscale et patrimoniale : il se fait avec votre expert-comptable et, souvent, votre notaire.</p>

<h2 id="financement">Comment la banque finance une SCI</h2>
<p>Pour une SCI, la banque regarde surtout le <strong>loyer</strong> que votre entreprise versera, qui doit couvrir la mensualité du prêt, et la <strong>santé de l'entreprise locataire</strong>. Elle demande en général un bail commercial ou professionnel signé entre la SCI et l'entreprise, et la caution des associés.</p>
<ul class="guide-list">
<li><b>Durée</b> : plus longue qu'un prêt d'activité, comme pour un bien immobilier.</li>
<li><b>Garantie</b> : hypothèque sur le local ou caution d'un organisme.</li>
<li><b>Apport</b> : souvent demandé, au moins pour couvrir les frais.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Nous finançons les locaux commerciaux, bureaux, cabinets et ateliers, en direct ou via une SCI. Nous présentons le dossier de l'entreprise et celui de la SCI ensemble, aux banques qui connaissent ce montage. Pour les biens que vous détenez déjà, un <a href="pret-hypothecaire.html">prêt hypothécaire</a> peut aussi dégager des liquidités.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Une SCI peut-elle emprunter sans apport ?","Certaines banques financent la totalité du prix quand le loyer couvre largement la mensualité et que l'entreprise locataire est solide. Les frais restent en général à apporter."),
        ("Qui se porte caution pour la SCI ?","Le plus souvent, les associés de la SCI. La banque peut aussi demander une hypothèque sur le local."),
        ("Peut-on financer des travaux dans le local ?","Oui, s'ils sont chiffrés par des devis au moment de la demande. Ils s'intègrent au même prêt.")]
),
dict(
  f="guide-pret-profession-liberale.html",
  date="2026-12-19",
  court="Prêt pour professions libérales",
  tag="Prêt professionnel",
  seo=("Prêt profession libérale et santé : installation, cabinet, patientèle | KAIRN",
       "Médecins, kinés, orthophonistes, infirmiers, avocats, experts-comptables : financer une installation, un rachat de patientèle ou de clientèle, un cabinet ou du matériel."),
  h1="Professions libérales et santé : financer votre installation",
  chapo="Les professions libérales, et en particulier les professions de santé, sont parmi les profils que les banques financent le plus volontiers. Encore faut-il présenter le bon dossier au bon interlocuteur. Voici les projets que nous finançons et ce qu'ils demandent.",
  minutes=5,
  points=[("Installation","Matériel, travaux, trésorerie de départ."),
          ("Rachat","Patientèle, clientèle, parts de société."),
          ("Les murs","Cabinet en direct ou via une SCI.")],
  body='''
<h2 id="projets">Les projets que nous finançons</h2>
<ul class="guide-list">
<li><b>L'installation</b> : aménagement du cabinet, matériel médical ou professionnel, informatique, trésorerie des premiers mois.</li>
<li><b>Le rachat de patientèle ou de clientèle</b>, ou de parts dans une société d'exercice.</li>
<li><b>L'achat du cabinet</b>, en nom propre ou via une SCI. Voir notre guide sur <a href="guide-achat-murs-professionnels-sci.html">l'achat des murs professionnels</a>.</li>
<li><b>Le matériel</b>, en prêt classique ou en crédit-bail.</li>
</ul>

<h2 id="dossier">Ce que la banque regarde</h2>
<p>Pour une installation, la banque s'appuie sur votre diplôme, votre expérience (remplacements, collaboration) et le potentiel du lieu d'exercice. Pour un rachat, elle analyse les revenus du cédant sur les dernières années et le prix demandé. Dans les deux cas, un prévisionnel clair et réaliste fait la différence.</p>

<h2 id="perso">Et votre projet personnel ?</h2>
<p>Beaucoup de jeunes libéraux veulent aussi acheter leur résidence principale. Les banques regardent alors vos revenus professionnels, souvent sur plusieurs années. Nous coordonnons les deux projets pour qu'ils ne se gênent pas, et nous les présentons dans le bon ordre.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Depuis Lorient, nous accompagnons des cabinets d'orthophonie, de kinésithérapie, des médecins, des infirmiers et d'autres professions libérales, en Bretagne et partout en France. Nous mettons plusieurs banques en concurrence sur le taux, l'assurance et les garanties.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Faut-il un apport pour une installation en libéral ?","Pas toujours. Les professions de santé peuvent obtenir des financements avec peu d'apport, selon le projet et le profil. Nous identifions les banques les plus ouvertes."),
        ("Peut-on financer un rachat de patientèle ?","Oui. La banque s'appuie sur les revenus du cédant et sur votre projet d'exercice. Le prix doit rester cohérent avec ce que l'activité permet de rembourser."),
        ("Pouvez-vous aussi financer ma résidence principale ?","Oui. Nous coordonnons le prêt professionnel et le prêt immobilier pour présenter les deux projets dans le bon ordre.")]
),
dict(
  f="guide-delegation-assurance-pret.html",
  date="2026-12-19",
  court="Délégation d'assurance de prêt",
  tag="Assurance de prêt",
  seo=("Délégation d'assurance de prêt : choisir son assureur dès le départ | KAIRN",
       "Vous pouvez refuser l'assurance de votre banque dès la demande de prêt : garanties exigées, équivalence, délai de réponse de 10 jours ouvrés et ce que vous pouvez économiser."),
  h1="Délégation d'assurance : choisir votre assurance de prêt dès le départ",
  chapo="Rien ne vous oblige à prendre l'assurance proposée par votre banque, ni au départ, ni plus tard. C'est la délégation d'assurance. Bien utilisée dès la demande de prêt, elle baisse souvent nettement le coût total du crédit.",
  minutes=5,
  points=[("Votre choix","La banque ne peut pas imposer son contrat."),
          ("Garanties équivalentes","C'est la seule condition."),
          ("10 jours ouvrés","Pour que la banque réponde.")],
  body='''
<h2 id="principe">Le principe</h2>
<p>La banque exige une assurance qui la protège si vous ne pouvez plus rembourser. Mais elle ne peut pas vous imposer <strong>son</strong> contrat. Vous pouvez présenter un contrat d'un autre assureur, à condition qu'il offre des <strong>garanties équivalentes</strong> à celles qu'elle demande.</p>

<h2 id="garanties">Les garanties à comparer</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Garantie</th><th scope="col">Ce qu'elle couvre</th></tr></thead>
<tbody>
<tr><th scope="row">Décès</th><td>Le capital restant dû est remboursé à la banque</td></tr>
<tr><th scope="row">Perte totale et irréversible d'autonomie</th><td>Invalidité qui empêche toute activité et nécessite l'aide d'une personne</td></tr>
<tr><th scope="row">Invalidité permanente totale ou partielle</th><td>Prise en charge des échéances selon le taux d'invalidité</td></tr>
<tr><th scope="row">Incapacité temporaire de travail</th><td>Prise en charge des échéances pendant un arrêt de travail, après un délai de franchise</td></tr>
<tr><th scope="row">Perte d'emploi</th><td>Garantie optionnelle, rarement exigée</td></tr>
</tbody></table></div>
<p>La banque remet une <strong>fiche standardisée d'information</strong> qui liste les critères exigés. C'est sur cette liste que l'équivalence est vérifiée.</p>

<h2 id="delai">Ce que la banque doit faire</h2>
<p>Elle doit répondre à votre demande de délégation dans un délai de <strong>10 jours ouvrés</strong>, et motiver un éventuel refus par écrit. Elle ne peut pas modifier le taux de votre prêt en échange, ni facturer de frais pour l'étude de votre contrat.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous comparons l'assurance de la banque à des contrats aux garanties équivalentes, dès la demande de prêt, et nous intégrons le moins cher au dossier. Pour un prêt déjà en cours, la <a href="guide-assurance-pret-loi-lemoine.html">loi Lemoine</a> permet de changer à tout moment.</p>
''',
  sim="sim_assurance", sim_titre="Estimez votre économie",
  lien=("assurance-emprunteur.html","Notre service assurance de prêt"),
  faqs=[("La délégation fait-elle monter le taux du prêt ?","Non. La loi interdit à la banque de modifier le taux ou les conditions du prêt parce que vous choisissez un autre assureur."),
        ("Quand faut-il demander la délégation ?","Le plus tôt possible, idéalement dès la demande de prêt, pour que l'offre intègre directement le bon contrat."),
        ("Toutes les banques l'acceptent-elles ?","Elles y sont obligées dès lors que les garanties sont équivalentes. En pratique, un dossier bien préparé évite les allers-retours.")]
),
dict(
  f="guide-assurance-pret-questionnaire-sante.html",
  date="2026-12-19",
  court="Questionnaire de santé et droit à l'oubli",
  tag="Assurance de prêt",
  seo=("Assurance de prêt : questionnaire de santé et droit à l'oubli | KAIRN",
       "Depuis la loi Lemoine, plus de questionnaire de santé sous conditions, et un droit à l'oubli ramené à 5 ans après certains cancers. Qui est concerné et ce qui change pour votre prêt."),
  h1="Questionnaire de santé et droit à l'oubli : ce qui a changé",
  chapo="Depuis la loi Lemoine de 2022, beaucoup d'emprunteurs n'ont plus de questionnaire de santé à remplir, et le droit à l'oubli a été renforcé. Voici qui est concerné, et ce qui se passe quand un questionnaire reste nécessaire.",
  minutes=5,
  points=[("Pas de questionnaire","Sous 200 000 € assurés par personne, prêt fini avant 60 ans."),
          ("Droit à l'oubli","5 ans après la fin du protocole thérapeutique."),
          ("Sinon","Le questionnaire, et parfois la convention AERAS.")],
  body='''
<h2 id="suppression">Quand le questionnaire de santé est supprimé</h2>
<p>L'assureur ne peut pas vous demander de questionnaire de santé si deux conditions sont réunies :</p>
<ul class="guide-list">
<li><b>La part assurée est inférieure à 200 000 € par personne</b>, tous prêts immobiliers assurés compris.</li>
<li><b>Le prêt se termine avant vos 60 ans.</b></li>
</ul>
<p>Un couple qui emprunte 350 000 € avec une quotité de 50 % chacun est assuré pour 175 000 € par personne : il peut être concerné.</p>

<h2 id="oubli">Le droit à l'oubli</h2>
<p>Pour les anciens malades d'un cancer ou d'une hépatite C, vous n'avez plus à déclarer la maladie <strong>5 ans après la fin du protocole thérapeutique</strong>, sans rechute. Ce délai s'applique quel que soit l'âge auquel la maladie a été diagnostiquée.</p>

<h2 id="sinon">Quand un questionnaire reste nécessaire</h2>
<p>Au-delà de ces seuils, l'assureur peut demander un questionnaire, voire des examens. Répondez avec exactitude : une fausse déclaration peut entraîner la nullité du contrat. En cas de problème de santé, la <a href="guide-assurance-pret-risque-aggrave-aeras.html">convention AERAS</a> organise l'étude de votre demande.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous vérifions si vous êtes concerné par la suppression du questionnaire, nous ajustons la quotité quand c'est pertinent, et nous comparons les contrats pour trouver la meilleure couverture au meilleur prix.</p>
''',
  sim="sim_assurance", sim_titre="Estimez votre économie",
  lien=("assurance-emprunteur.html","Notre service assurance de prêt"),
  faqs=[("Le seuil de 200 000 € s'entend-il par prêt ou par personne ?","Par personne, en additionnant la part assurée de tous vos prêts immobiliers assurés."),
        ("Le droit à l'oubli concerne-t-il d'autres maladies ?","La loi vise les cancers et l'hépatite C. Pour d'autres pathologies, la grille de référence de la convention AERAS prévoit des conditions d'assurance sans surprime ou avec des délais propres."),
        ("Que risque-t-on en cas de fausse déclaration ?","L'assureur peut refuser de prendre en charge le sinistre, voire annuler le contrat. Il faut toujours répondre avec exactitude.")]
),
dict(
  f="guide-assurance-pret-risque-aggrave-aeras.html",
  date="2026-12-19",
  court="Risque aggravé de santé et AERAS",
  tag="Assurance de prêt",
  seo=("Assurance de prêt et risque aggravé de santé : la convention AERAS | KAIRN",
       "Problème de santé, maladie chronique, antécédents : comment la convention AERAS organise l'étude de votre assurance de prêt, les trois niveaux d'examen et nos conseils."),
  h1="Risque aggravé de santé : comment obtenir votre assurance de prêt",
  chapo="Un problème de santé ne ferme pas la porte à un prêt immobilier. La convention AERAS organise l'étude des dossiers à risque aggravé, et la mise en concurrence des assureurs change souvent tout. Voici comment cela fonctionne.",
  minutes=5,
  points=[("AERAS","Une convention entre l'État, les banques et les assureurs."),
          ("Trois niveaux","Chaque refus déclenche un examen plus poussé."),
          ("Comparer","Les assureurs n'évaluent pas tous le même risque.")],
  body='''
<h2 id="aeras">La convention AERAS</h2>
<p>La convention AERAS, pour « s'assurer et emprunter avec un risque aggravé de santé », est signée par l'État, les banques, les assureurs et les associations de patients. Elle s'applique automatiquement quand votre questionnaire de santé révèle un risque que l'assureur ne couvre pas aux conditions standard.</p>

<h2 id="niveaux">Les trois niveaux d'examen</h2>
<ol class="guide-list">
<li><b>Premier niveau</b> : l'assureur étudie votre demande avec ses règles habituelles.</li>
<li><b>Deuxième niveau</b> : en cas de refus, un service médical spécialisé réexamine votre dossier.</li>
<li><b>Troisième niveau</b> : en cas de nouveau refus, un pool de réassureurs étudie les risques les plus lourds.</li>
</ol>
<p>L'assureur peut aussi accepter avec une <strong>surprime</strong> ou une <strong>exclusion</strong> de garantie. Des mécanismes d'écrêtement des surprimes existent selon vos revenus.</p>

<h2 id="conseils">Nos conseils</h2>
<ul class="guide-list">
<li><b>Faites jouer la concurrence.</b> Une surprime chez un assureur peut ne pas exister chez un autre.</li>
<li><b>Préparez vos justificatifs médicaux</b> : comptes rendus récents et suivi, pour une étude rapide.</li>
<li><b>Vérifiez la suppression du questionnaire</b> : sous certaines conditions, il n'y en a plus. Voir notre guide sur <a href="guide-assurance-pret-questionnaire-sante.html">le questionnaire de santé</a>.</li>
<li><b>Pensez aux garanties alternatives</b> que la banque peut accepter, comme un nantissement d'épargne, quand l'assurance est très limitée.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Nous présentons votre dossier à plusieurs assureurs, nous comparons les propositions et nous négocions avec la banque l'acceptation de la meilleure. Votre dossier médical reste confidentiel entre vous et l'assureur.</p>
''',
  sim="sim_assurance", sim_titre="Estimez votre économie",
  lien=("assurance-emprunteur.html","Notre service assurance de prêt"),
  faqs=[("La convention AERAS s'applique-t-elle automatiquement ?","Oui, dès que votre demande d'assurance présente un risque aggravé de santé, sans démarche particulière de votre part."),
        ("Le courtier voit-il mon dossier médical ?","Non. Les informations médicales sont transmises directement au service médical de l'assureur, sous pli confidentiel."),
        ("Peut-on emprunter si l'assurance refuse ?","Parfois, avec des garanties alternatives acceptées par la banque, comme un nantissement d'épargne ou une hypothèque sur un autre bien.")]
),
dict(
  f="guide-assurance-pret-couple-quotite.html",
  date="2026-12-19",
  court="Assurance de prêt en couple : la quotité",
  tag="Assurance de prêt",
  seo=("Assurance de prêt en couple : bien choisir la quotité | KAIRN",
       "50/50, 100/100, 70/30 : comment répartir l'assurance de prêt entre deux emprunteurs, ce que cela change en cas de décès ou d'arrêt de travail, et l'impact sur le coût."),
  h1="Assurance de prêt en couple : bien choisir la quotité",
  chapo="Quand on emprunte à deux, il faut décider quelle part du prêt chacun assure : c'est la quotité. Ce choix change le coût de l'assurance, mais surtout ce qui se passe pour celui qui reste en cas de coup dur.",
  minutes=4,
  points=[("Au moins 100 %","Le total des deux quotités."),
          ("100/100","La protection maximale, le coût le plus élevé."),
          ("Selon les revenus","Une répartition qui suit le budget du foyer.")],
  body='''
<h2 id="principe">Le principe</h2>
<p>La quotité est la part du prêt couverte par l'assurance de chaque emprunteur. À deux, le total doit atteindre <strong>au moins 100 %</strong>. Chaque emprunteur peut être assuré de 1 à 100 %.</p>

<h2 id="options">Les répartitions courantes</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Répartition</th><th scope="col">En cas de décès d'un emprunteur</th><th scope="col">Coût</th></tr></thead>
<tbody>
<tr><th scope="row">50 % / 50 %</th><td>La moitié du capital restant dû est remboursée, l'autre reste à la charge du survivant</td><td>Le plus bas</td></tr>
<tr><th scope="row">100 % / 100 %</th><td>Tout le capital restant dû est remboursé</td><td>Le plus élevé</td></tr>
<tr><th scope="row">Selon les revenus, par exemple 70 % / 30 %</th><td>La part remboursée suit le poids de chaque revenu dans le foyer</td><td>Intermédiaire</td></tr>
</tbody></table></div>

<h2 id="choisir">Comment choisir</h2>
<p>La bonne question est simple : si l'un de nous disparaît ou ne peut plus travailler, l'autre peut-il continuer à payer la mensualité seul ? Si la réponse est non, une quotité plus élevée sur le revenu principal, voire 100 % sur chaque tête, est plus sûre. La quotité joue aussi sur le seuil de 200 000 € par personne qui permet d'éviter le <a href="guide-assurance-pret-questionnaire-sante.html">questionnaire de santé</a>.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous simulons plusieurs répartitions avec vous, avec leur coût et leur effet sur le budget du foyer, puis nous comparons les contrats pour la quotité retenue.</p>
''',
  sim="sim_assurance", sim_titre="Estimez votre économie",
  lien=("assurance-emprunteur.html","Notre service assurance de prêt"),
  faqs=[("Peut-on changer de quotité en cours de prêt ?","Oui, en changeant de contrat grâce à la loi Lemoine, à condition que la banque accepte la nouvelle répartition au regard des garanties exigées."),
        ("La quotité est-elle la même pour toutes les garanties ?","Pas forcément. Certains contrats permettent des quotités différentes selon les garanties. Nous vérifions ce que la banque exige."),
        ("Un emprunteur seul peut-il être assuré à moins de 100 % ?","En général non : la banque demande que le prêt soit couvert en totalité.")]
),
dict(
  f="guide-pret-viager-hypothecaire-qui-contacter.html",
  date="2026-12-22",
  court="Viager hypothécaire : qui contacter",
  tag="Prêt viager hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt viager hypothécaire : qui contacter ? | KAIRN",
       "Banque, établissement spécialisé, courtier, notaire : qui contacter pour un prêt viager hypothécaire, dans quel ordre, et les questions à poser avant de signer."),
  h1="Prêt viager hypothécaire : qui contacter, et dans quel ordre",
  chapo="Peu d'établissements proposent le prêt viager hypothécaire, et beaucoup de seniors ne savent pas à qui s'adresser. Voici les interlocuteurs possibles, ce que chacun fait, et comment s'y prendre.",
  minutes=4,
  points=[("Peu de prêteurs","La plupart des banques ne le proposent pas."),
          ("Un notaire obligatoire","Le prêt est signé chez lui."),
          ("En parler en famille","Le prêt réduit ce qui sera transmis.")],
  body='''
<h2 id="rappel">Le prêt viager hypothécaire en deux phrases</h2>
<p>C'est un prêt réservé aux propriétaires, garanti par leur logement, qui ne demande <strong>aucune mensualité</strong> : les intérêts s'ajoutent à la dette, et le tout est remboursé à la fin, en général lors de la succession ou de la vente du bien. Vous restez propriétaire et vous continuez à habiter chez vous. Notre <a href="guide-pret-viager-hypothecaire.html">guide complet</a> détaille le fonctionnement.</p>

<h2 id="banques">Quelles banques proposent le prêt viager hypothécaire ?</h2>
<p>Très peu. La plupart des grandes banques de réseau ne le proposent pas, ou seulement de façon ponctuelle et pour leurs clients. Les offres changent dans le temps : avant de vous déplacer, demandez à votre conseiller si l'établissement le pratique réellement aujourd'hui. Un courtier qui suit ce marché sait quels prêteurs sont actifs au moment de votre demande.</p>

<h2 id="interlocuteurs">Les quatre interlocuteurs possibles</h2>
<ul class="guide-list">
<li><b>Votre banque.</b> C'est le premier réflexe, mais la plupart des banques de réseau ne proposent pas ce prêt. Si la vôtre le propose, demandez une offre écrite pour pouvoir comparer.</li>
<li><b>Un établissement spécialisé.</b> Quelques prêteurs seulement le pratiquent en France. Vous pouvez les contacter directement, mais vous n'aurez que leur offre.</li>
<li><b>Un courtier qui connaît le viager hypothécaire.</b> Il sait quels prêteurs sont actifs, compare leurs conditions, et vérifie avec vous si un <a href="guide-viager-hypothecaire-ou-vente-viager.html">prêt viager, une vente en viager</a> ou un <a href="pret-hypothecaire.html">prêt hypothécaire classique</a> convient mieux.</li>
<li><b>Votre notaire.</b> Il signe obligatoirement l'acte et inscrit la garantie. Il peut aussi vous conseiller sur la succession et sur ce que le prêt changera pour vos héritiers.</li>
</ul>

<h2 id="ordre">Dans quel ordre s'y prendre</h2>
<ol class="guide-list">
<li><b>Clarifier le besoin</b> : montant, usage (travaux, aide aux enfants, compléter la retraite, rembourser un crédit), délai.</li>
<li><b>Faire estimer le logement</b> : le montant prêté dépend de sa valeur et de votre âge.</li>
<li><b>Comparer les solutions</b> avec un courtier ou directement auprès des prêteurs.</li>
<li><b>En parler en famille</b>, et avec le notaire, avant de signer.</li>
<li><b>Recevoir l'offre</b>, puis respecter le délai de réflexion de 10 jours prévu par la loi, avant la signature chez le notaire. Les <a href="guide-pret-viager-hypothecaire-etapes.html">étapes détaillées</a> sont dans notre guide.</li>
</ol>

<h2 id="questions">Les questions à poser avant de signer</h2>
<ul class="guide-list">
<li>Quel montant est prêté, et quel sera le montant dû dans 10, 15 ou 20 ans ?</li>
<li>Quels sont tous les frais : dossier, garantie, notaire, honoraires éventuels ?</li>
<li>Peut-on rembourser par anticipation, et à quelles conditions ?</li>
<li>Que se passe-t-il pour les héritiers au décès, et quels sont leurs choix ?</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>KAIRN est un courtier en crédit indépendant installé à Lorient depuis 2012, immatriculé à l'ORIAS sous le n° 14003265. Le prêt hypothécaire et le prêt viager hypothécaire font partie de nos spécialités. Nous étudions votre situation, comparons les solutions avec vous et, si vous le souhaitez, avec vos proches, puis accompagnons le dossier jusqu'à la signature chez votre notaire, partout en France et à distance si besoin. L'étude est gratuite.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-viager-hypothecaire.html","Notre service prêt viager hypothécaire"),
  faqs=[("Qui contacter pour un prêt viager hypothécaire ?","Votre banque si elle le propose, ce qui est rare, un établissement spécialisé directement, ou un courtier qui connaît les quelques prêteurs actifs et peut comparer avec les autres solutions. Le notaire signe dans tous les cas l'acte et peut vous conseiller sur la succession."),
        ("Quelle banque pratique le prêt viager hypothécaire ?","Très peu d'établissements le proposent, et la liste change dans le temps. La plupart des banques de réseau ne le pratiquent pas ou seulement pour certains clients. Un courtier qui suit ce marché sait quels prêteurs sont actifs au moment de votre demande."),
        ("Mes enfants doivent-ils être d'accord ?","Leur accord n'est pas exigé, mais le prêt réduit ce qui leur sera transmis. Il est préférable d'en parler en famille avant de signer, et de les associer aux rendez-vous si vous le souhaitez."),
        ("Combien coûte l'accompagnement d'un courtier ?","L'étude est gratuite. Les honoraires éventuels sont fixés dans un mandat écrit et ne peuvent être payés qu'une fois le prêt obtenu.")]
),
dict(
  f="guide-choisir-courtier-assurance-pret.html",
  date="2026-12-22",
  court="Choisir son courtier en assurance de prêt",
  tag="Assurance de prêt",
  seo=("Assurance de prêt : faut-il passer par un courtier ? | KAIRN",
       "Changer d'assurance de prêt avec la loi Lemoine : ce que fait un courtier, comment le choisir, les points à vérifier sur les garanties et les signaux d'alerte."),
  h1="Assurance de prêt : comment choisir son courtier",
  chapo="Depuis la loi Lemoine, vous pouvez changer d'assurance de prêt à tout moment. Encore faut-il comparer des garanties équivalentes et faire accepter le changement par la banque. C'est là qu'un courtier est utile.",
  minutes=4,
  points=[("À tout moment","Grâce à la loi Lemoine."),
          ("Garanties équivalentes","La banque ne peut refuser que sur ce point."),
          ("Calcul gratuit","De l'économie possible, chez KAIRN.")],
  body='''
<h2 id="role">Ce que fait un courtier en assurance de prêt</h2>
<p>Il compare les contrats du marché avec celui de votre banque, vérifie que les garanties sont au moins équivalentes à celles exigées par votre prêteur, prépare la demande de substitution et suit la réponse de la banque. Pour vous, l'enjeu est souvent une économie sur le coût total de l'assurance, à garanties égales. Voir notre guide sur la <a href="guide-assurance-pret-loi-lemoine.html">loi Lemoine</a>.</p>

<h2 id="criteres">Les critères pour le choisir</h2>
<ul class="guide-list">
<li><b>L'ORIAS.</b> Un intermédiaire en assurance doit être immatriculé, vérifiable sur orias.fr.</li>
<li><b>La comparaison à garanties égales.</b> Un tarif plus bas avec des garanties moindres sera refusé par la banque, ou vous couvrira moins bien.</li>
<li><b>Le suivi de la substitution.</b> Il doit gérer l'envoi à la banque, la réponse et l'avenant, pas seulement vous donner un devis.</li>
<li><b>Les situations de santé.</b> En cas de <a href="guide-assurance-pret-risque-aggrave-aeras.html">risque aggravé</a>, il doit connaître la convention AERAS et le <a href="guide-assurance-pret-questionnaire-sante.html">droit à l'oubli</a>.</li>
<li><b>La transparence.</b> Le coût total sur la durée restante, pas seulement la mensualité.</li>
</ul>

<h2 id="alerte">Les signaux qui doivent vous alerter</h2>
<ul class="guide-list">
<li>Une économie annoncée sans avoir vu votre offre de prêt ni la fiche standardisée d'information.</li>
<li>Aucune mention des garanties, seulement un prix.</li>
<li>Une pression pour résilier avant que la banque ait accepté le nouveau contrat.</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>KAIRN est un courtier en crédit indépendant installé à Lorient depuis 2012, immatriculé à l'ORIAS sous le n° 14003265. Nous calculons gratuitement l'économie possible sur votre assurance de prêt, comparons à garanties équivalentes et suivons la substitution auprès de votre banque, à Lorient comme partout en France.</p>
''',
  sim="sim_assurance", sim_titre="Estimez votre économie",
  lien=("assurance-emprunteur.html","Notre service assurance de prêt"),
  faqs=[("Faut-il passer par un courtier pour changer d'assurance de prêt ?","Ce n'est pas obligatoire, mais un courtier compare les contrats à garanties équivalentes, prépare la demande de substitution et suit la réponse de la banque, ce qui évite la plupart des refus."),
        ("La banque peut-elle refuser le changement d'assurance ?","Seulement si les garanties du nouveau contrat ne sont pas équivalentes à celles qu'elle exige. Un refus doit être motivé par écrit."),
        ("Combien coûte un courtier en assurance de prêt ?","Chez KAIRN, le calcul de l'économie possible est gratuit. Les éventuels honoraires sont annoncés dès le départ.")]
),
dict(
  f="guide-pret-professionnel-sans-caution-personnelle.html",
  date="2026-12-23",
  court="Prêt pro sans caution personnelle",
  tag="Prêt professionnel",
  seo=("Prêt professionnel sans caution personnelle : est-ce possible ? | KAIRN",
       "Prêt professionnel sans caution du dirigeant : garanties de remplacement, caution limitée, nantissement, garantie d'un organisme, et comment négocier avec la banque."),
  h1="Prêt professionnel sans caution personnelle : est-ce possible ?",
  chapo="La caution personnelle du dirigeant est souvent demandée pour un prêt professionnel. Elle n'est pas toujours inévitable, et elle se négocie. Voici les solutions qui permettent de la réduire ou de la remplacer.",
  minutes=4,
  points=[("Souvent demandée","Surtout en création ou en reprise."),
          ("Négociable","En montant, en durée, en part du prêt."),
          ("Remplaçable","Par d'autres garanties, selon le dossier.")],
  body='''
<h2 id="pourquoi">Pourquoi la banque demande une caution</h2>
<p>Une jeune société a peu d'historique et peu d'actifs. La caution personnelle rassure la banque : si l'entreprise ne rembourse pas, le dirigeant s'est engagé à le faire, jusqu'au montant prévu. Plus le dossier est solide, plus cette exigence se discute.</p>

<h2 id="alternatives">Les solutions pour la réduire ou la remplacer</h2>
<ul class="guide-list">
<li><b>Une garantie d'un organisme spécialisé</b>, comme Bpifrance ou une société de caution mutuelle : elle couvre une partie du prêt et réduit d'autant ce que la banque attend du dirigeant.</li>
<li><b>Le nantissement</b> du fonds de commerce, des parts sociales ou du matériel financé.</li>
<li><b>Une hypothèque</b> sur les murs achetés par l'entreprise ou sur un bien de la SCI.</li>
<li><b>Un apport plus important</b>, éventuellement renforcé par un prêt d'honneur, qui réduit le risque pris par la banque.</li>
<li><b>Une caution limitée</b> : plafonnée en montant, limitée à une partie du prêt et à une durée précise, plutôt qu'illimitée.</li>
</ul>

<h2 id="negocier">Comment négocier</h2>
<p>La meilleure carte, c'est le dossier : un prévisionnel réaliste, une expérience du métier, un apport, des garanties de substitution. Mettre plusieurs banques en concurrence permet aussi de comparer leurs exigences, qui varient beaucoup d'un établissement à l'autre. Voir aussi <a href="guide-pret-professionnel-ce-que-regarde-la-banque.html">ce que regarde la banque pour un prêt professionnel</a>.</p>

<h2 id="attention">Avant de signer une caution</h2>
<ul class="guide-list">
<li>Vérifiez le montant maximum et la durée de l'engagement.</li>
<li>Demandez si votre conjoint doit consentir, selon votre régime matrimonial.</li>
<li>Gardez en tête que la caution engage votre patrimoine personnel jusqu'au montant prévu.</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Nous présentons votre dossier à plusieurs banques et négocions les garanties en même temps que le taux : part couverte par un organisme, caution limitée, nantissement. Courtier installé à Lorient depuis 2012, ORIAS 14003265.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Peut-on obtenir un prêt professionnel sans caution personnelle ?","C'est possible selon le dossier, surtout avec un apport solide, une garantie d'un organisme spécialisé, un nantissement ou une hypothèque. En création, la banque demande souvent au moins une caution partielle, qui se négocie."),
        ("Une caution peut-elle être limitée ?","Oui. Elle est plafonnée à un montant et peut être limitée à une partie du prêt et à une durée. Une caution sans limite n'est pas la norme à accepter."),
        ("La garantie Bpifrance remplace-t-elle la caution ?","Elle couvre une partie du risque de la banque, ce qui réduit en général la part demandée au dirigeant. Elle ne supprime pas toujours toute caution.")]
),
dict(
  f="guide-pret-professionnel-ce-que-regarde-la-banque.html",
  date="2026-12-23",
  court="Prêt pro : ce que regarde la banque",
  tag="Prêt professionnel",
  seo=("Prêt professionnel : ce que regarde la banque (apport, prévisionnel) | KAIRN",
       "Apport, prévisionnel, expérience, capacité de remboursement, garanties : les critères qu'une banque examine avant d'accorder un prêt professionnel, et comment préparer votre dossier."),
  h1="Prêt professionnel : ce que la banque regarde vraiment",
  chapo="Avant d'accorder un prêt professionnel, la banque cherche à répondre à une question : l'entreprise pourra-t-elle rembourser ? Voici les critères qu'elle examine, et comment présenter chacun d'eux.",
  minutes=5,
  points=[("Le porteur de projet","Expérience, formation, implication."),
          ("Les chiffres","Prévisionnel ou bilans, capacité de remboursement."),
          ("L'apport et les garanties","Ce que vous engagez à côté de la banque.")],
  body='''
<h2 id="porteur">Vous, le porteur de projet</h2>
<p>Votre expérience du métier, votre formation et votre connaissance du marché comptent beaucoup, surtout en création. La banque veut comprendre pourquoi vous allez réussir. Un CV clair et une présentation précise du projet font la différence.</p>

<h2 id="chiffres">Les chiffres</h2>
<ul class="guide-list">
<li><b>En création ou en reprise :</b> un prévisionnel sur trois ans, avec des hypothèses de chiffre d'affaires justifiées, un plan de financement et un plan de trésorerie.</li>
<li><b>Pour une entreprise existante :</b> les derniers bilans, la rentabilité et la capacité d'autofinancement, c'est-à-dire ce que l'activité dégage pour rembourser.</li>
<li><b>La capacité de remboursement :</b> les échéances du nouveau prêt doivent rester couvertes avec une marge.</li>
</ul>

<h2 id="apport">L'apport</h2>
<p>C'est la part du projet que vous financez vous-même. En création, les banques attendent souvent 20 à 30 % du projet, selon le secteur et le profil. Un <a href="guide-pret-creation-entreprise.html">prêt d'honneur</a> peut renforcer cet apport. Pour une entreprise existante, la banque regarde aussi la trésorerie et les fonds propres.</p>

<h2 id="garanties">Les garanties</h2>
<p>Caution personnelle, nantissement, hypothèque ou garantie d'un organisme comme Bpifrance : elles réduisent le risque de la banque. Elles se négocient, voir notre guide <a href="guide-pret-professionnel-sans-caution-personnelle.html">prêt professionnel sans caution personnelle</a>.</p>

<h2 id="comptes">Vos comptes</h2>
<p>La tenue des comptes personnels et professionnels, l'absence d'incidents de paiement et la cohérence entre ce que vous annoncez et ce que montrent vos relevés comptent aussi.</p>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Nous construisons avec vous un dossier qui répond à chacun de ces points, puis nous le présentons à plusieurs banques. Création, reprise, murs professionnels, professions libérales : courtier installé à Lorient depuis 2012, ORIAS 14003265.</p>
''',
  sim="sim_pro", sim_titre="Estimez votre mensualité",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Quel apport pour un prêt professionnel ?","En création, les banques attendent souvent 20 à 30 % du projet, selon le secteur et le profil. Un prêt d'honneur peut compléter l'apport."),
        ("Que regarde la banque pour un prêt professionnel ?","Le porteur de projet et son expérience, le prévisionnel ou les bilans, la capacité de remboursement, l'apport, les garanties et la tenue des comptes."),
        ("Combien de temps pour obtenir un prêt professionnel ?","Comptez en général plusieurs semaines entre le dépôt d'un dossier complet et l'accord, davantage si une garantie d'un organisme est demandée.")]
),
dict(
  f="guide-caution-hypothecaire.html",
  date="2026-12-23",
  court="Caution hypothécaire",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Caution hypothécaire : définition, fonctionnement et risques | KAIRN",
       "Caution hypothécaire : quand un proche ou une société garantit votre prêt avec son bien. Fonctionnement, limites, différence avec la caution personnelle et l'hypothèque classique."),
  h1="Caution hypothécaire : quand un bien d'un proche garantit votre prêt",
  chapo="Vous empruntez, mais c'est le bien d'un parent, d'un associé ou d'une SCI qui sert de garantie. C'est la caution hypothécaire. Voici comment elle fonctionne, ce qu'elle engage et ce qu'elle n'engage pas.",
  minutes=4,
  points=[("Le bien d'un tiers","Il garantit la dette de l'emprunteur."),
          ("Limitée au bien","Le garant n'engage pas ses autres biens."),
          ("Chez le notaire","Acte authentique obligatoire.")],
  body='''
<h2 id="definition">Définition</h2>
<p>Une caution hypothécaire, appelée aussi <strong>sûreté réelle pour autrui</strong>, est une hypothèque consentie par une personne sur son propre bien pour garantir le prêt d'une autre personne. Exemple : des parents acceptent que leur maison garantisse le prêt de leur enfant, ou une SCI familiale garantit le prêt de l'un des associés.</p>

<h2 id="difference">Ce qui la distingue d'une caution classique</h2>
<ul class="guide-list">
<li><b>Caution personnelle.</b> La personne s'engage sur tout son patrimoine, jusqu'au montant prévu.</li>
<li><b>Caution hypothécaire.</b> L'engagement porte uniquement sur le bien hypothéqué. En cas d'impayé, la banque peut faire valoir sa garantie sur ce bien, mais pas sur les autres biens ni sur les revenus du garant.</li>
<li><b>Hypothèque classique.</b> C'est l'emprunteur lui-même qui donne son propre bien en garantie. Voir notre guide <a href="guide-garantie-hypothecaire.html">garantie hypothécaire</a>.</li>
</ul>

<h2 id="quand">Dans quels cas l'utiliser</h2>
<ul class="guide-list">
<li>Un emprunteur qui n'a pas encore de bien à donner en garantie, aidé par sa famille.</li>
<li>Un chef d'entreprise dont la société emprunte, avec un bien personnel ou celui d'une SCI en garantie.</li>
<li>Un projet <a href="pret-hypothecaire.html">hypothécaire</a> où le bien de valeur appartient à un autre membre de la famille.</li>
</ul>

<h2 id="precautions">Les précautions à prendre</h2>
<ul class="guide-list">
<li><b>Bien informer le garant.</b> Il risque de perdre son bien si l'emprunteur ne rembourse pas. Le notaire l'explique lors de la signature.</li>
<li><b>Vérifier qui doit consentir.</b> Le conjoint, si le bien est commun ou s'il s'agit du logement de la famille ; les associés, selon les statuts, pour un bien de SCI.</li>
<li><b>Prévoir la fin.</b> La garantie disparaît quand le prêt est remboursé ; en cas de vente du bien avant, une mainlevée est nécessaire. Les frais sont détaillés dans notre guide <a href="guide-cout-hypotheque-frais.html">Combien coûte une hypothèque ?</a></li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Nous montons régulièrement des dossiers où la garantie vient d'un proche ou d'une société familiale. Nous vérifions avec vous et le notaire qui doit signer, et nous présentons le dossier aux banques qui acceptent ce type de garantie. Courtier installé à Lorient depuis 2012, ORIAS 14003265.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que le bien peut garantir",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Qu'est-ce qu'une caution hypothécaire ?","C'est une hypothèque qu'une personne consent sur son propre bien pour garantir le prêt d'une autre personne. Son engagement est limité à ce bien."),
        ("Le garant doit-il rembourser le prêt si l'emprunteur ne paie pas ?","Il n'est pas tenu sur ses revenus ni sur ses autres biens. Mais la banque peut faire valoir sa garantie sur le bien hypothéqué."),
        ("Une SCI peut-elle garantir le prêt d'un associé ?","Oui, si les statuts le permettent ou si les associés l'autorisent dans les conditions prévues. Le notaire le vérifie avant la signature.")]
),
]

for _g in GUIDES_PRO_ASSUR:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!") for x in _v)
        else: _g[_k]=_v.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!")
