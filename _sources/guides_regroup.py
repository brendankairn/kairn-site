# Guides regroupement de crédits ajoutés le 15 décembre 2026 (objectif : référence nationale, demande de Brendan).
# Faits vérifiables seulement (Code de la consommation), aucun taux ni barème inventé, aucun prêteur nommé.
# Vocabulaire : pas de « surendettement » ni de « difficultés financières » ; ton positif (retrouver de l'air, projet).

GUIDES_REGROUP = [
dict(
  f="guide-regroupement-credits-proprietaire.html",
  date="2026-12-15",
  court="Regroupement de crédits pour propriétaire",
  tag="Regroupement de crédits",
  auteur=AUTEUR_BRENDAN,
  seo=("Regroupement de crédits propriétaire : avec ou sans hypothèque ? | KAIRN",
       "Propriétaire, vous pouvez regrouper vos crédits avec une garantie sur votre bien : durée plus longue, taux souvent plus bas, trésorerie possible. Ce qu'il faut savoir avant de choisir."),
  h1="Regroupement de crédits pour propriétaire : avec ou sans hypothèque ?",
  chapo="Être propriétaire change beaucoup de choses dans un regroupement de crédits. Votre bien peut servir de garantie, ce qui ouvre des durées plus longues, des conditions souvent meilleures et la possibilité d'ajouter une trésorerie. Voici comment choisir entre les deux formules.",
  minutes=5,
  points=[("Deux formules","Avec garantie sur votre bien, ou sans."),
          ("Avec hypothèque","Durée plus longue, conditions souvent meilleures."),
          ("Vous restez propriétaire","Le bien sert de garantie, rien de plus.")],
  body='''
<h2 id="deux-formules">Deux formules possibles</h2>
<p>Quand vous êtes propriétaire, le regroupement de crédits peut se faire <strong>sans garantie</strong>, comme pour un locataire, ou <strong>avec une garantie sur votre bien</strong>, le plus souvent une hypothèque. Dans les deux cas, vos crédits sont remboursés et remplacés par un seul prêt, avec une seule mensualité.</p>

<h2 id="tableau">Les deux formules côte à côte</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col"></th><th scope="col">Sans garantie</th><th scope="col">Avec garantie sur le bien</th></tr></thead>
<tbody>
<tr><th scope="row">Montants</th><td>Plus limités</td><td>Plus élevés, selon la valeur du bien</td></tr>
<tr><th scope="row">Durée</th><td>Plus courte</td><td>Plus longue possible</td></tr>
<tr><th scope="row">Conditions</th><td>Proches d'un crédit à la consommation</td><td>Souvent plus favorables</td></tr>
<tr><th scope="row">Frais</th><td>Frais de dossier</td><td>Frais de dossier, de garantie et d'acte notarié</td></tr>
<tr><th scope="row">Trésorerie en plus</th><td>Possible, plus limitée</td><td>Possible, plus confortable</td></tr>
</tbody></table></div>

<h2 id="avec">Quand la garantie sur le bien s'impose</h2>
<ul class="guide-list">
<li><b>Il reste un crédit immobilier.</b> Il représente souvent l'essentiel du total, et le regroupement suit alors les règles du crédit immobilier.</li>
<li><b>Le montant à regrouper est important</b>, ou vous voulez y ajouter une trésorerie pour un projet.</li>
<li><b>Vous voulez une mensualité nettement plus basse</b>, ce qui suppose une durée plus longue.</li>
</ul>

<h2 id="sans">Quand rester sans garantie</h2>
<p>Si vous n'avez que quelques crédits à la consommation, pour un montant modéré, un regroupement sans garantie évite les frais d'hypothèque et d'acte notarié. Il est souvent plus simple et plus rapide.</p>

<h2 id="bien">Votre bien ne change pas de mains</h2>
<p>L'hypothèque est une garantie, pas une vente. Vous restez propriétaire, vous continuez à y vivre ou à le louer. À la fin du prêt, la garantie s'éteint. Si vous vendez avant, le prêt est remboursé avec le prix de vente. Pour en savoir plus, lisez notre guide <a href="guide-pret-hypothecaire.html">du prêt hypothécaire</a>.</p>

<h2 id="residence">Résidence principale, secondaire ou locative</h2>
<p>La garantie peut porter sur votre résidence principale, mais aussi sur une résidence secondaire ou un bien locatif. Les établissements regardent la valeur du bien, ce qui reste à rembourser dessus et sa localisation.</p>

<h2 id="conseil">Notre conseil</h2>
<p>Nous chiffrons les deux formules côte à côte : mensualité, durée, coût total et frais. Vous voyez ce que la garantie vous apporte vraiment avant de choisir.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Faut-il hypothéquer sa maison pour regrouper ses crédits ?","Non, ce n'est pas obligatoire. Mais si vous avez un crédit immobilier en cours ou un montant important à regrouper, la garantie sur le bien permet en général une durée plus longue et de meilleures conditions."),
        ("Peut-on utiliser un bien locatif comme garantie ?","Oui. La garantie peut porter sur une résidence principale, secondaire ou locative, selon les établissements."),
        ("Que se passe-t-il si je vends le bien ?","Le prêt est remboursé avec le prix de vente, et la garantie est levée chez le notaire. Le reste vous revient.")]
),
dict(
  f="guide-regroupement-credits-locataire.html",
  date="2026-12-15",
  court="Regroupement de crédits pour locataire",
  tag="Regroupement de crédits",
  auteur=AUTEUR_BRENDAN,
  seo=("Regroupement de crédits locataire : est-ce possible ? | KAIRN",
       "Locataire, vous pouvez regrouper vos crédits à la consommation en une seule mensualité, sans garantie. Ce que regardent les établissements et comment préparer votre dossier."),
  h1="Regroupement de crédits pour locataire : est-ce possible ?",
  chapo="Oui, on peut regrouper ses crédits sans être propriétaire. Le regroupement se fait alors sans garantie, sur la base de vos revenus et de vos charges. Voici ce qui compte pour les établissements et comment mettre toutes les chances de votre côté.",
  minutes=4,
  points=[("Sans garantie","Le dossier repose sur vos revenus."),
          ("Crédits à la consommation","Auto, travaux, renouvelable, prêts personnels."),
          ("Un dossier clair","C'est ce qui fait la différence.")],
  body='''
<h2 id="principe">Le principe</h2>
<p>Un établissement rembourse vos crédits à la consommation (prêt auto, prêt travaux, prêts personnels, crédits renouvelables) et les remplace par un seul prêt. Vous n'avez plus qu'une mensualité, à une seule date. Sans bien à donner en garantie, c'est un regroupement <strong>sans garantie</strong>.</p>

<h2 id="criteres">Ce que regardent les établissements</h2>
<ul class="guide-list">
<li><b>La stabilité de vos revenus</b> : contrat de travail, ancienneté, pension de retraite, revenus d'activité.</li>
<li><b>Ce qui vous reste pour vivre</b> une fois la nouvelle mensualité et le loyer payés.</li>
<li><b>La tenue de vos comptes</b> sur les derniers mois.</li>
<li><b>Votre projet</b> : simplifier votre budget, préparer un achat, financer un besoin précis.</li>
</ul>

<h2 id="limites">Ce qu'il faut savoir</h2>
<p>Sans garantie, les montants et les durées sont plus limités que pour un propriétaire, et les conditions proches de celles d'un crédit à la consommation. Le regroupement suit alors les règles du crédit à la consommation : vous disposez d'un <strong>délai de rétractation de 14 jours</strong> après la signature.</p>
<p>Les crédits renouvelables sont en général soldés et fermés, pour que le budget retrouve vraiment de l'air.</p>

<h2 id="dossier">Préparer son dossier</h2>
<ul class="guide-list">
<li>Pièce d'identité et justificatif de domicile</li>
<li>Derniers bulletins de salaire ou de pension, dernier avis d'imposition</li>
<li>Derniers relevés de compte</li>
<li>Pour chaque crédit : le contrat ou le dernier relevé, avec le capital restant dû</li>
</ul>

<h2 id="achat">Et si vous voulez devenir propriétaire ?</h2>
<p>Regrouper ses crédits peut aussi préparer un futur achat : un budget plus clair et des comptes bien tenus rassurent la banque. Si c'est votre objectif, dites-le-nous dès le départ, nous construirons le regroupement en conséquence. Voir notre <a href="guide-premier-achat.html">guide du premier achat</a>.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Peut-on regrouper ses crédits sans être propriétaire ?","Oui. Le regroupement se fait alors sans garantie, sur la base de vos revenus, de vos charges et de la tenue de vos comptes."),
        ("Peut-on regrouper un seul crédit renouvelable ?","Oui, c'est possible, mais l'intérêt dépend de son montant et de son coût. Nous vous disons franchement si le regroupement vaut le coup."),
        ("Combien de temps pour se rétracter ?","Pour un regroupement de crédits à la consommation, vous disposez de 14 jours après la signature.")]
),
dict(
  f="guide-regroupement-credits-cout.html",
  date="2026-12-15",
  court="Regroupement de crédits : le vrai coût",
  tag="Regroupement de crédits",
  auteur=AUTEUR_BRENDAN,
  seo=("Regroupement de crédits : comment calculer le vrai coût | KAIRN",
       "Mensualité, durée, coût total, indemnités de remboursement anticipé, frais de dossier et de garantie : la méthode pour savoir si un regroupement de crédits vaut vraiment le coup."),
  h1="Regroupement de crédits : comment calculer le vrai coût",
  chapo="Une mensualité plus basse ne veut pas dire une opération rentable. Pour juger un regroupement de crédits, il faut regarder quatre chiffres, pas un seul. Voici la méthode que nous utilisons avec nos clients.",
  minutes=5,
  points=[("Quatre chiffres","Mensualité, durée, coût total, frais."),
          ("Comparer à aujourd'hui","Ce que vous payeriez sans rien changer."),
          ("Le TAEG","Le seul taux qui inclut tous les frais.")],
  body='''
<h2 id="quatre">Les quatre chiffres à regarder</h2>
<ol class="guide-list">
<li><b>La nouvelle mensualité</b>, assurance comprise, comparée au total de vos mensualités actuelles.</li>
<li><b>La durée</b> du nouveau prêt, comparée à la durée restante de vos crédits actuels.</li>
<li><b>Le coût total</b> : tout ce que vous rembourserez jusqu'à la fin, comparé à ce qu'il vous reste à payer aujourd'hui.</li>
<li><b>Les frais de l'opération</b> : frais de dossier, indemnités de remboursement anticipé, frais de garantie.</li>
</ol>

<h2 id="duree">Pourquoi le coût total augmente souvent</h2>
<p>Pour faire baisser la mensualité, on étale le remboursement sur plus longtemps. Vous payez donc des intérêts plus longtemps. Il est fréquent que le coût total augmente, même avec un bon taux. Ce n'est pas forcément un problème : c'est le prix d'un budget plus confortable. L'essentiel est de le savoir avant de signer.</p>

<h2 id="ira">Les indemnités de remboursement anticipé</h2>
<p>Rembourser un crédit avant son terme peut coûter des indemnités. Pour un crédit immobilier, la loi les plafonne à <strong>6 mois d'intérêts</strong>, dans la limite de <strong>3 % du capital restant dû</strong>, et le contrat peut prévoir moins. Pour un crédit à la consommation, elles sont plus limitées encore, et inexistantes pour un crédit renouvelable. Elles doivent entrer dans le calcul.</p>

<h2 id="taeg">Le TAEG, le bon point de comparaison</h2>
<p>Le taux nominal ne dit pas tout. Le <strong>TAEG</strong> (taux annuel effectif global) intègre les intérêts, les frais de dossier, l'assurance obligatoire et les frais de garantie. C'est lui qu'il faut comparer d'une offre à l'autre, et il figure obligatoirement dans l'offre de prêt.</p>

<h2 id="leviers">Les leviers pour réduire la facture</h2>
<ul class="guide-list">
<li><b>Choisir la durée juste</b>, pas la plus longue : quelques années de moins changent beaucoup le coût total.</li>
<li><b>Mettre en concurrence l'assurance</b> du nouveau prêt. Voir notre <a href="guide-assurance-pret-loi-lemoine.html">guide de l'assurance de prêt</a>.</li>
<li><b>Garder un crédit qui coûte peu</b> en dehors du regroupement, s'il n'a pas d'intérêt à être racheté.</li>
<li><b>Utiliser une garantie sur votre bien</b> si vous êtes propriétaire, pour obtenir de meilleures conditions.</li>
</ul>

<h2 id="methode">Notre méthode</h2>
<p>Nous vous remettons un comparatif écrit : votre situation actuelle, puis plusieurs scénarios avec, pour chacun, la mensualité, la durée, le coût total et les frais. Vous décidez en connaissance de cause, et nous vous disons franchement quand l'opération ne vaut pas le coup.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Un regroupement de crédits coûte-t-il toujours plus cher ?","Le coût total augmente souvent, parce que la durée s'allonge. Ce n'est pas systématique : un meilleur taux ou une durée bien choisie peuvent le limiter. Il faut comparer le coût total avant et après."),
        ("Quel taux regarder pour comparer ?","Le TAEG, qui inclut les intérêts, les frais de dossier, l'assurance obligatoire et la garantie. Il figure dans chaque offre."),
        ("Les indemnités de remboursement anticipé sont-elles obligatoires ?","Elles dépendent de chaque contrat. Pour un crédit immobilier, elles sont plafonnées à 6 mois d'intérêts et 3 % du capital restant dû.")]
),
dict(
  f="guide-regroupement-credits-tresorerie.html",
  date="2026-12-15",
  court="Regroupement de crédits avec trésorerie",
  tag="Regroupement de crédits",
  auteur=AUTEUR_BRENDAN,
  seo=("Regroupement de crédits avec trésorerie : financer un projet | KAIRN",
       "Ajouter une trésorerie à votre regroupement de crédits pour financer des travaux, un achat ou un projet familial, avec une seule mensualité. Fonctionnement, conditions et points de vigilance."),
  h1="Regroupement de crédits avec trésorerie : financer un nouveau projet",
  chapo="Un regroupement de crédits ne sert pas qu'à alléger un budget. On peut y ajouter une somme pour un projet : des travaux, une voiture, l'aide à un enfant. Tout est réuni dans une seule mensualité. Voici comment ça marche.",
  minutes=4,
  points=[("Une somme en plus","Ajoutée au montant des crédits regroupés."),
          ("Une seule mensualité","Projet et crédits dans le même prêt."),
          ("Un projet à justifier","Les établissements demandent son objet.")],
  body='''
<h2 id="principe">Le principe</h2>
<p>Le nouveau prêt rembourse vos crédits en cours, et une somme supplémentaire vous est versée pour un projet. C'est ce qu'on appelle la <strong>trésorerie</strong>. Vous remboursez le tout avec une seule mensualité, souvent proche de ce que vous payez déjà, ou plus basse.</p>

<h2 id="projets">Pour quels projets ?</h2>
<ul class="guide-list">
<li><b>Des travaux</b> : rénovation énergétique, agrandissement, adaptation du logement.</li>
<li><b>Un achat</b> : une voiture, un équipement.</li>
<li><b>Un projet familial</b> : aider un enfant pour ses études ou son installation.</li>
<li><b>Une réserve</b> pour faire face à une dépense importante prévue.</li>
</ul>

<h2 id="combien">Combien peut-on ajouter ?</h2>
<p>Cela dépend de vos revenus, de vos charges et, si vous êtes propriétaire, de la valeur de votre bien. Avec une garantie sur le bien, la trésorerie peut être plus importante. Sans garantie, elle reste plus limitée. Les établissements demandent en général à quoi elle servira, et parfois des devis.</p>

<h2 id="vigilance">Les points de vigilance</h2>
<p>La trésorerie est remboursée sur toute la durée du nouveau prêt, souvent plus longue que celle d'un prêt dédié. Pour un petit montant, un prêt séparé peut coûter moins cher. Nous comparons les deux solutions pour vous.</p>

<h2 id="hypothecaire">Pour un projet plus important</h2>
<p>Si le projet dépasse largement le montant de vos crédits, un <a href="pret-hypothecaire.html">prêt hypothécaire</a> peut être plus adapté : il permet de mobiliser la valeur de votre patrimoine pour un projet, en remboursant au passage vos crédits si besoin. Voir aussi notre guide <a href="guide-pret-hypothecaire-liquidites.html">pour transformer votre patrimoine en liquidités</a>.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Peut-on ajouter de l'argent à un regroupement de crédits ?","Oui. On parle de trésorerie : une somme versée en plus du rachat de vos crédits, pour un projet, remboursée avec la même mensualité."),
        ("Faut-il justifier l'utilisation de la trésorerie ?","Les établissements demandent en général l'objet du projet, et parfois des devis, surtout pour des travaux."),
        ("Est-ce possible sans être propriétaire ?","Oui, mais la trésorerie est alors plus limitée. Avec une garantie sur un bien, elle peut être plus importante.")]
),
dict(
  f="guide-regroupement-credits-etapes.html",
  date="2026-12-15",
  court="Regroupement de crédits : les étapes",
  tag="Regroupement de crédits",
  auteur=AUTEUR_BRENDAN,
  seo=("Regroupement de crédits : les étapes et les documents | KAIRN",
       "Bilan de vos crédits, scénarios chiffrés, dossier, offre, délai de réflexion ou de rétractation, remboursement des anciens prêts : les étapes d'un regroupement de crédits et les pièces à fournir."),
  h1="Regroupement de crédits : les étapes et les documents",
  chapo="Un regroupement de crédits se fait en quelques étapes simples, à condition d'avoir un dossier complet dès le départ. Voici le déroulé, du premier échange au remboursement de vos anciens crédits, et la liste des pièces à préparer.",
  minutes=4,
  points=[("Six étapes","Du bilan au remboursement des anciens crédits."),
          ("10 ou 14 jours","Délai de réflexion ou de rétractation selon le prêt."),
          ("À distance","Partout en France, signature électronique ou chez le notaire.")],
  body='''
<h2 id="etapes">Les étapes, dans l'ordre</h2>
<ol class="guide-list">
<li><b>Le bilan.</b> Nous listons tous vos crédits : capital restant dû, mensualité, taux, date de fin. Et votre budget : revenus, charges, projet éventuel.</li>
<li><b>Les scénarios.</b> Nous comparons votre situation actuelle avec plusieurs regroupements possibles : mensualité, durée, coût total. Vous choisissez.</li>
<li><b>Le dossier.</b> Nous le constituons et le présentons aux établissements qui correspondent à votre profil.</li>
<li><b>L'offre.</b> Elle détaille le montant, la durée, le TAEG, l'assurance et les frais.</li>
<li><b>Le délai légal.</b> Si le regroupement suit les règles du crédit immobilier, vous disposez d'un <strong>délai de réflexion de 10 jours</strong> avant de pouvoir accepter l'offre. S'il suit les règles du crédit à la consommation, d'un <strong>délai de rétractation de 14 jours</strong> après la signature.</li>
<li><b>Le remboursement des anciens crédits.</b> Les fonds sont versés directement aux anciens prêteurs. La trésorerie éventuelle vous est versée. Vous ne payez plus qu'une mensualité.</li>
</ol>

<h2 id="regle">Crédit immobilier ou à la consommation ?</h2>
<p>Si la part de crédit immobilier dépasse <strong>60 %</strong> du total regroupé, le nouveau prêt suit les règles du crédit immobilier. En dessous, celles du crédit à la consommation. Avec une garantie hypothécaire, l'acte est signé chez le notaire.</p>

<h2 id="documents">Les documents à préparer</h2>
<ul class="guide-list">
<li>Pièce d'identité, justificatif de domicile, livret de famille le cas échéant</li>
<li>Derniers bulletins de salaire ou de pension, derniers avis d'imposition</li>
<li>Indépendants : derniers bilans ou déclarations de revenus professionnels</li>
<li>Derniers relevés de compte</li>
<li>Pour chaque crédit : contrat, tableau d'amortissement ou dernier relevé</li>
<li>Propriétaires : titre de propriété, taxe foncière, estimation du bien</li>
</ul>

<h2 id="duree">Combien de temps ?</h2>
<p>Comptez en général quelques semaines entre le premier échange et le remboursement des anciens crédits, un peu plus avec une garantie hypothécaire et un passage chez le notaire. Un dossier complet dès le départ fait gagner beaucoup de temps.</p>

<h2 id="distance">Partout en France</h2>
<p>Notre cabinet est à Lorient, et nous accompagnons des clients dans toute la France, par téléphone ou en visio. Les documents s'échangent en ligne, et la signature se fait en ligne ou chez un notaire proche de chez vous.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Combien de temps dure un regroupement de crédits ?","En général quelques semaines, un peu plus avec une garantie hypothécaire et un acte chez le notaire. Un dossier complet dès le départ accélère tout."),
        ("Dois-je résilier moi-même mes anciens crédits ?","Non. Le nouvel établissement rembourse directement vos anciens prêteurs. Les crédits renouvelables sont en général clôturés."),
        ("Faut-il se déplacer à Lorient ?","Non. Nous accompagnons nos clients partout en France à distance, et la signature a lieu en ligne ou chez votre notaire.")]
),
]

for _g in GUIDES_REGROUP:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :"," :").replace(" ?"," ?").replace(" !"," !") for x in _v)
        else: _g[_k]=_v.replace(" :"," :").replace(" ?"," ?").replace(" !"," !")
