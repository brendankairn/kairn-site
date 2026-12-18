# Guides terrain + construction ajoutés le 17 décembre 2026 (leads « acheter un terrain et faire construire », demande de Brendan).
# Faits vérifiables seulement : échéancier CCMI (art. R231-7 CCH), PTZ (service-public.fr, vérifié le 15/09/2026 ;
# quotités maison individuelle des offres émises depuis le 1er avril 2025), délai de réflexion de 10 jours.
# Aucun taux, aucun prix de terrain ou de construction inventé, aucun constructeur nommé.

GUIDES_CONSTRUCTION = [
dict(
  f="guide-budget-terrain-construction.html",
  date="2026-12-17",
  court="Budget terrain + construction",
  tag="Prêt immobilier",
  seo=("Terrain + construction : calculer votre budget total | KAIRN",
       "Terrain, maison, frais de notaire, raccordements, étude de sol, taxe d'aménagement, extérieurs : tous les postes d'un projet de construction, pour un budget sans mauvaise surprise."),
  h1="Terrain + construction : comment calculer votre budget total",
  chapo="Le prix du terrain et celui de la maison ne font pas tout le budget. Raccordements, frais de notaire, taxe d'aménagement, extérieurs : voici tous les postes à prévoir avant de signer, pour que votre financement couvre vraiment le projet.",
  minutes=5,
  points=[("Deux prix principaux","Le terrain et le contrat de construction."),
          ("Des postes oubliés","Raccordements, taxe, extérieurs, cuisine."),
          ("Un budget complet","C'est lui que la banque finance.")],
  body='''
<h2 id="postes">Les postes d'un projet de construction</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Poste</th><th scope="col">Ce qu'il comprend</th><th scope="col">À vérifier</th></tr></thead>
<tbody>
<tr><th scope="row">Le terrain</th><td>Prix d'achat, frais de notaire, éventuels frais d'agence</td><td>Terrain viabilisé ou non, en lotissement ou en diffus</td></tr>
<tr><th scope="row">La viabilisation</th><td>Raccordements à l'eau, à l'électricité, au réseau d'assainissement ou fosse individuelle, au téléphone et à la fibre</td><td>Distance aux réseaux, devis des concessionnaires</td></tr>
<tr><th scope="row">L'étude de sol</th><td>Étude géotechnique, qui adapte les fondations au terrain</td><td>Fournie par le vendeur dans les zones exposées au retrait-gonflement des argiles</td></tr>
<tr><th scope="row">La construction</th><td>Le prix du contrat de construction</td><td>Ce qui est inclus ou non : peinture, sols, cuisine, garage</td></tr>
<tr><th scope="row">Les assurances</th><td>Assurance dommages-ouvrage, obligatoire</td><td>Souvent proposée par le constructeur</td></tr>
<tr><th scope="row">Les taxes</th><td>Taxe d'aménagement, réclamée après l'achèvement de la maison</td><td>Montant calculé par la mairie selon la surface</td></tr>
<tr><th scope="row">Les extérieurs</th><td>Clôture, allée, terrasse, portail, plantations</td><td>Rarement compris dans le contrat de construction</td></tr>
<tr><th scope="row">Le financement</th><td>Frais de dossier, de garantie, assurance de prêt, honoraires de courtage</td><td>Intérêts payés pendant le chantier</td></tr>
</tbody></table></div>

<h2 id="pieges">Les trois oublis les plus fréquents</h2>
<ul class="guide-list">
<li><b>Les travaux « laissés à votre charge ».</b> Un contrat peut exclure la peinture, les sols ou la cuisine. Ces postes doivent être chiffrés et financés dès le départ.</li>
<li><b>Les extérieurs.</b> Une maison sans allée ni clôture est difficile à habiter. Une banque finance plus facilement ces travaux dans le prêt initial qu'après coup.</li>
<li><b>Les intérêts pendant le chantier.</b> Les fonds sont versés au fil des travaux, et vous payez des intérêts sur les sommes déjà débloquées. Voir notre guide sur <a href="guide-deblocage-fonds-construction.html">le déblocage des fonds</a>.</li>
</ul>

<h2 id="aides">Les aides qui réduisent le budget à financer</h2>
<p>Le <a href="guide-ptz-construction-maison.html">prêt à taux zéro</a> finance une partie d'une construction neuve, terrain compris s'il est acheté avec la construction, sous conditions de revenus. Des prêts employeurs ou des aides locales existent aussi selon votre situation : nous les vérifions avec vous.</p>
<p>Avant de signer le terrain, nous calculons votre budget réel et vous remettons une attestation de financement, à présenter au vendeur ou au lotisseur.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("pret-terrain-construction.html","Notre service terrain + construction"),
  faqs=[("Faut-il un apport pour faire construire ?","Les banques apprécient un apport qui couvre au moins les frais, comme pour un achat. Le PTZ, quand vous y avez droit, joue un rôle proche. Chaque dossier s'étudie selon les revenus et l'épargne."),
        ("Les extérieurs peuvent-ils être financés par le prêt ?","Oui, s'ils sont chiffrés par des devis au moment de la demande. Il est plus simple de les intégrer dès le départ que de demander un second prêt."),
        ("Le terrain et la maison sont-ils financés par le même prêt ?","En général oui : un seul financement couvre le terrain, la construction et les frais, avec des versements échelonnés.")]
),
dict(
  f="guide-deblocage-fonds-construction.html",
  date="2026-12-17",
  court="Déblocage des fonds en construction",
  tag="Prêt immobilier",
  seo=("Prêt construction : le déblocage des fonds pendant le chantier | KAIRN",
       "Appels de fonds du constructeur, échéancier légal du CCMI, intérêts intercalaires, différé : comment votre prêt est versé au fil du chantier, et ce que vous payez avant d'emménager."),
  h1="Prêt construction : comment les fonds sont débloqués pendant le chantier",
  chapo="Quand vous faites construire, la banque ne verse pas tout le prêt d'un coup. Elle paie le terrain à l'acte, puis le constructeur au fil des étapes du chantier. Voici comment cela fonctionne et ce que vous payez avant d'emménager.",
  minutes=5,
  points=[("Le terrain d'abord","Versé le jour de l'acte chez le notaire."),
          ("Puis par étapes","Selon l'avancement du chantier."),
          ("Pendant les travaux","Des intérêts seulement, en général.")],
  body='''
<h2 id="principe">Le principe : un versement par étape</h2>
<p>Le prêt est signé pour le montant total du projet, mais les fonds sont <strong>débloqués progressivement</strong>. Le terrain est payé le jour de l'acte chez le notaire. Ensuite, à chaque étape du chantier, le constructeur vous adresse un <strong>appel de fonds</strong>, que vous transmettez à la banque. Elle paie alors directement le constructeur.</p>

<h2 id="echeancier">L'échéancier du contrat de construction de maison individuelle</h2>
<p>Avec un contrat de construction de maison individuelle avec fourniture de plan (CCMI), la loi fixe le pourcentage maximal du prix que le constructeur peut demander à chaque étape (article R231-7 du Code de la construction et de l'habitation) :</p>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Étape du chantier</th><th scope="col">Part du prix payée au plus, en cumulé</th></tr></thead>
<tbody>
<tr><th scope="row">Ouverture du chantier</th><td>15 %</td></tr>
<tr><th scope="row">Achèvement des fondations</th><td>25 %</td></tr>
<tr><th scope="row">Achèvement des murs</th><td>40 %</td></tr>
<tr><th scope="row">Mise hors d'eau</th><td>60 %</td></tr>
<tr><th scope="row">Achèvement des cloisons et mise hors d'air</th><td>75 %</td></tr>
<tr><th scope="row">Achèvement des équipements, plomberie, menuiserie, chauffage</th><td>95 %</td></tr>
<tr><th scope="row">Réception de la maison</th><td>Le solde</td></tr>
</tbody></table></div>
<p>Si vous émettez des réserves à la réception, une somme au plus égale à 5 % du prix peut être consignée jusqu'à leur levée. Selon les garanties du contrat, de petits acomptes peuvent aussi être demandés avant l'ouverture du chantier.</p>

<h2 id="interets">Ce que vous payez pendant le chantier</h2>
<ul class="guide-list">
<li><b>Les intérêts intercalaires.</b> Pendant la construction, vous ne payez en général que les intérêts sur les sommes déjà versées, plus l'assurance. La mensualité grimpe donc au fil du chantier.</li>
<li><b>Le différé total</b>, proposé par certaines banques : rien à payer pendant les travaux, les intérêts s'ajoutant au capital. Plus confortable, mais plus cher.</li>
<li><b>Le loyer ou le prêt actuel</b>, qui continue jusqu'à l'emménagement. Nous en tenons compte dans le calcul de votre budget.</li>
</ul>
<p>Le remboursement complet du prêt commence au dernier déblocage, ou à une date prévue dans l'offre. La durée peut aller jusqu'à 27 ans dans certains cas de construction, différé compris.</p>

<h2 id="artisans">Et sans constructeur ?</h2>
<p>Si vous faites construire avec un architecte ou des artisans, chaque déblocage se fait sur facture. Les banques demandent alors des devis détaillés dès la demande de prêt et regardent de près la marge de sécurité du budget. Le contrat de construction de maison individuelle, avec son prix ferme et sa garantie de livraison, reste le cadre le plus simple à financer.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("pret-terrain-construction.html","Notre service terrain + construction"),
  faqs=[("Qui envoie les appels de fonds à la banque ?","Le constructeur vous les adresse, et vous les transmettez à la banque avec votre accord. Elle paie ensuite directement le constructeur."),
        ("Peut-on éviter de payer un loyer et des intérêts en même temps ?","Le différé total supprime les mensualités pendant le chantier, au prix d'un coût plus élevé. Nous comparons les deux options avec vous."),
        ("Que se passe-t-il si le chantier prend du retard ?","Avec un CCMI, la garantie de livraison couvre le respect du prix et des délais convenus. Les pénalités de retard sont prévues au contrat.")]
),
dict(
  f="guide-ptz-construction-maison.html",
  date="2026-12-17",
  court="PTZ pour faire construire",
  tag="Prêt immobilier",
  seo=("PTZ pour faire construire une maison : conditions et montant | KAIRN",
       "Prêt à taux zéro pour une construction neuve : partout en France depuis avril 2025, terrain compris, conditions de revenus, part financée selon vos revenus. Ce qu'il faut savoir avant de déposer votre dossier."),
  h1="PTZ pour faire construire : conditions et montant",
  chapo="Depuis avril 2025, le prêt à taux zéro finance la construction d'une maison neuve partout en France, et plus seulement dans les grandes villes. Voici qui peut en bénéficier, ce qu'il finance et comment il s'ajoute à votre prêt principal.",
  minutes=5,
  points=[("Partout en France","Pour une construction neuve, depuis avril 2025."),
          ("Terrain compris","S'il est acheté avec la construction."),
          ("Sous conditions","De revenus et de première propriété.")],
  body='''
<h2 id="qui">Qui peut en bénéficier ?</h2>
<ul class="guide-list">
<li><b>Ne pas avoir été propriétaire de sa résidence principale</b> au cours des 2 années précédant le prêt. Des exceptions existent, notamment en cas d'invalidité.</li>
<li><b>Respecter un plafond de revenus</b>, qui dépend de la zone du logement et du nombre de personnes du foyer. Le revenu retenu est le plus élevé de deux montants : votre revenu fiscal de référence de l'année N-2, ou le coût total du projet divisé par 9.</li>
<li><b>Habiter la maison</b> comme résidence principale, au plus tard un an après la fin des travaux, au moins 8 mois par an.</li>
</ul>

<h2 id="combien">Combien finance le PTZ ?</h2>
<p>Le PTZ finance une part du coût total de l'opération, dans la limite d'un plafond qui dépend de la zone et de la taille du foyer. Pour une maison individuelle neuve, cette part va de <strong>10 % à 30 %</strong> selon la tranche de revenus du foyer : plus les revenus sont modestes, plus elle est élevée.</p>
<p>Le <strong>terrain</strong> entre dans le coût de l'opération s'il est acheté en même temps que la construction, ou moins de 2 ans avant l'offre de prêt. Les frais de notaire et les droits d'enregistrement n'y entrent pas.</p>

<h2 id="remboursement">Comment il se rembourse</h2>
<p>Le PTZ ne coûte aucun intérêt. Selon vos revenus, son remboursement peut être <strong>différé</strong> de plusieurs années, ce qui allège les premières mensualités, puis étalé jusqu'à 25 ans. Il doit toujours accompagner un autre prêt, et la banque n'est pas obligée de l'accorder : il fait partie de la négociation.</p>
<p>Le dispositif actuel concerne les offres de prêt émises jusqu'à fin 2027. Les règles évoluent souvent : nous vérifions votre éligibilité et le montant exact à chaque dossier, sur la base des textes en vigueur.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous calculons votre droit au PTZ, nous l'intégrons au plan de financement et nous présentons le dossier aux banques qui le distribuent, en négociant l'ensemble : prêt principal, PTZ, assurance et garanties.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("pret-terrain-construction.html","Notre service terrain + construction"),
  faqs=[("Le PTZ est-il possible pour une maison en Bretagne ?","Oui. Depuis avril 2025, la construction d'une maison neuve ouvre droit au PTZ dans toutes les zones, y compris en dehors des grandes villes, sous conditions de revenus."),
        ("Peut-on cumuler le PTZ avec d'autres prêts ?","Oui, il doit même accompagner au moins un autre prêt, en général le prêt immobilier principal. D'autres prêts aidés peuvent s'y ajouter selon votre situation."),
        ("Le PTZ finance-t-il un terrain seul ?","Non. Le terrain n'est pris en compte qu'avec la construction de la maison.")]
),
dict(
  f="guide-etapes-financement-construction.html",
  date="2026-12-17",
  court="Étapes du financement d'une construction",
  tag="Prêt immobilier",
  seo=("Faire construire : les étapes du financement, du terrain aux clés | KAIRN",
       "Budget, compromis du terrain, contrat de construction, permis, offre de prêt, acte, chantier, réception : les étapes d'un financement de construction dans l'ordre, avec les délais à prévoir."),
  h1="Faire construire : les étapes du financement, du terrain aux clés",
  chapo="Faire construire demande de coordonner trois calendriers : celui du terrain, celui du constructeur et celui de la banque. Voici les étapes dans l'ordre, et les protections à prévoir à chacune.",
  minutes=6,
  points=[("Avant tout","Un budget complet et une attestation de financement."),
          ("Aux signatures","Des conditions suspensives qui vous protègent."),
          ("Pendant le chantier","Des versements au fil des étapes.")],
  body='''
<h2 id="budget">1. Le budget et l'attestation de financement</h2>
<p>Avant de réserver un terrain, nous calculons votre <a href="guide-budget-terrain-construction.html">budget total</a> : terrain, construction, raccordements, frais, extérieurs. Vous obtenez une attestation de financement, utile face aux lotisseurs et aux vendeurs.</p>

<h2 id="terrain">2. Le compromis du terrain</h2>
<p>Le compromis doit prévoir une <strong>condition suspensive d'obtention du prêt</strong> et, le plus souvent, une <strong>condition d'obtention du permis de construire</strong>. Si l'une d'elles n'est pas remplie, vous récupérez votre dépôt de garantie.</p>

<h2 id="contrat">3. Le contrat de construction</h2>
<p>Le contrat de construction de maison individuelle (CCMI) est signé sous conditions suspensives : achat du terrain, permis, prêt, assurance dommages-ouvrage et garantie de livraison. Ses plans et sa notice descriptive servent de base à la demande de prêt.</p>

<h2 id="permis">4. Le permis de construire</h2>
<p>Pour une maison individuelle, l'instruction du permis dure en principe 2 mois. Une fois le permis obtenu et affiché sur le terrain, les tiers disposent de 2 mois pour former un recours. La plupart des banques et des constructeurs attendent la fin de ce délai.</p>

<h2 id="pret">5. La demande de prêt et l'offre</h2>
<p>Nous présentons le dossier complet à plusieurs banques : prêt principal, <a href="guide-ptz-construction-maison.html">PTZ</a> si vous y avez droit, assurance de prêt, garantie. Une fois l'offre reçue, la loi vous impose un délai de réflexion de 10 jours avant de l'accepter.</p>

<h2 id="acte">6. L'acte d'achat du terrain</h2>
<p>Le terrain est acheté chez le notaire. La banque verse ce jour-là la part du prêt qui le finance.</p>

<h2 id="chantier">7. Le chantier et les appels de fonds</h2>
<p>Le constructeur appelle les fonds au fil des étapes, selon l'échéancier légal. Vous payez en général des intérêts sur les sommes versées. Tout le détail dans notre guide sur <a href="guide-deblocage-fonds-construction.html">le déblocage des fonds</a>.</p>

<h2 id="reception">8. La réception et les clés</h2>
<p>À la réception, vous visitez la maison avec le constructeur et notez les éventuelles réserves. Le solde est versé, ou une part consignée jusqu'à la levée des réserves. Le remboursement complet du prêt commence alors.</p>

<p>Notre cabinet est à Lorient. Nous accompagnons les projets de construction dans le Morbihan, en Bretagne Sud et partout en France.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("pret-terrain-construction.html","Notre service terrain + construction"),
  faqs=[("Combien de temps entre le terrain et les clés ?","Il faut compter plusieurs mois pour le permis et le financement, puis la durée du chantier fixée au contrat. Le calendrier dépend du terrain, du constructeur et des délais de recours."),
        ("Faut-il trouver le financement avant le terrain ?","Mieux vaut connaître son budget avant de réserver un terrain. L'offre de prêt elle-même arrive après le compromis et le contrat de construction."),
        ("Accompagnez-vous les projets hors de Bretagne ?","Oui. Notre cabinet est à Lorient, et nous accompagnons des clients partout en France, à distance.")]
),
]

for _g in GUIDES_CONSTRUCTION:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!") for x in _v)
        else: _g[_k]=_v.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!")
