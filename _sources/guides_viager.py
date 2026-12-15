# Guides prêt viager hypothécaire ajoutés le 15 décembre 2026 (objectif : référence nationale, demande de Brendan).
# Mêmes règles que guides.py : faits vérifiables (Code de la consommation), aucun taux, âge minimum ni pourcentage
# inventé (en attente des chiffres de Brendan), aucun prêteur nommé.

GUIDES_VIAGER = [
dict(
  f="guide-viager-hypothecaire-ou-vente-viager.html",
  date="2026-12-15",
  court="Prêt viager hypothécaire ou vente en viager ?",
  tag="Prêt viager hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt viager hypothécaire ou vente en viager : que choisir ? | KAIRN",
       "Rester propriétaire ou vendre en viager ? Comparatif clair entre le prêt viager hypothécaire, la vente en viager occupé et la vente de la nue-propriété : propriété, revenus, héritiers."),
  h1="Prêt viager hypothécaire ou vente en viager : que choisir ?",
  chapo="Les deux formules permettent de tirer de l'argent de votre logement tout en continuant à y vivre. Pourtant, elles n'ont presque rien en commun : dans un cas vous restez propriétaire et vous empruntez, dans l'autre vous vendez. Voici comment les comparer.",
  minutes=5,
  points=[("Prêt viager hypothécaire","Vous empruntez et restez propriétaire."),
          ("Vente en viager","Vous vendez et gardez l'usage du logement."),
          ("Les héritiers","Le choix change ce qui leur reviendra.")],
  body='''
<h2 id="difference">La différence en une phrase</h2>
<p>Avec le <strong>prêt viager hypothécaire</strong>, vous empruntez une somme garantie par votre logement et vous en restez propriétaire : le prêt est remboursé à votre décès ou à la vente du bien. Avec la <strong>vente en viager</strong>, vous vendez votre logement à un acheteur, qui vous verse en général un capital (le bouquet) puis une rente jusqu'à votre décès, et vous continuez à y vivre si la vente est en viager occupé.</p>

<h2 id="tableau">Les deux formules côte à côte</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col"></th><th scope="col">Prêt viager hypothécaire</th><th scope="col">Vente en viager occupé</th></tr></thead>
<tbody>
<tr><th scope="row">Propriétaire du logement</th><td>Vous</td><td>L'acheteur</td></tr>
<tr><th scope="row">Ce que vous recevez</th><td>Une somme prêtée, en une ou plusieurs fois</td><td>Un bouquet, puis une rente</td></tr>
<tr><th scope="row">Mensualités à payer</th><td>Aucune</td><td>Aucune</td></tr>
<tr><th scope="row">Au décès</th><td>Les héritiers remboursent le prêt ou vendent le bien, et gardent le reste</td><td>Le logement appartient déjà à l'acheteur</td></tr>
<tr><th scope="row">Si vous déménagez</th><td>Le prêt est remboursé à la vente du bien</td><td>Selon le contrat, la rente peut être revue</td></tr>
</tbody></table></div>

<h2 id="pret">Quand le prêt viager hypothécaire est le bon choix</h2>
<ul class="guide-list">
<li><b>Vous voulez transmettre votre logement.</b> Il reste dans votre patrimoine, et vos héritiers décideront de le garder ou de le vendre.</li>
<li><b>Vous avez besoin d'une somme précise.</b> Des travaux d'adaptation, une aide à un enfant, une dépense importante.</li>
<li><b>Vous ne voulez pas dépendre d'un acheteur.</b> Pas de rente à surveiller ni de débirentier à relancer.</li>
</ul>

<h2 id="vente">Quand la vente en viager peut mieux convenir</h2>
<ul class="guide-list">
<li><b>Vous voulez un complément de revenu régulier</b>, sous forme de rente, plutôt qu'un capital.</li>
<li><b>Vous n'avez pas d'héritier</b> ou ne souhaitez pas transmettre ce logement.</li>
<li><b>Vous préférez ne plus porter les charges de propriétaire</b> : selon le contrat, certaines passent à l'acheteur.</li>
</ul>

<h2 id="autres">Les autres options à regarder</h2>
<p>Entre les deux, il existe d'autres solutions : la <strong>vente de la nue-propriété</strong>, qui vous laisse l'usufruit, le <strong>prêt avance mutation</strong>, ou un <a href="guide-pret-hypothecaire-retraite.html">prêt hypothécaire classique à la retraite</a>, avec des mensualités, souvent moins coûteux si vos revenus le permettent.</p>

<h2 id="conseil">Notre conseil</h2>
<p>Le bon choix dépend de votre âge, de la valeur du logement, de votre besoin et de ce que vous voulez transmettre. Parlez-en en famille et avec votre notaire. De notre côté, nous étudions gratuitement la solution de financement et nous vous disons honnêtement si une autre voie vous convient mieux.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-viager-hypothecaire.html","Notre service prêt viager hypothécaire"),
  faqs=[("Avec un prêt viager hypothécaire, reste-t-on propriétaire ?","Oui. Vous gardez la propriété et l'usage de votre logement. Le prêt est garanti par une hypothèque et n'est remboursé qu'à votre décès ou à la vente du bien."),
        ("Peut-on vendre son logement après un prêt viager hypothécaire ?","Oui. Le prêt est alors remboursé avec le prix de vente, et le reste vous revient."),
        ("Lequel coûte le plus cher ?","Ils ne se comparent pas directement : l'un est un crédit dont les intérêts s'ajoutent à la dette, l'autre une vente dont le prix dépend de l'âge du vendeur et de la valeur du bien. La comparaison se fait sur votre situation, chiffres à l'appui.")]
),
dict(
  f="guide-pret-viager-hypothecaire-heritiers.html",
  date="2026-12-15",
  court="Prêt viager hypothécaire : et les héritiers ?",
  tag="Prêt viager hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt viager hypothécaire : que se passe-t-il pour les héritiers ? | KAIRN",
       "Au décès, les héritiers remboursent le prêt viager hypothécaire ou vendent le bien. La dette ne peut pas dépasser la valeur du logement. Leurs options expliquées simplement."),
  h1="Prêt viager hypothécaire : ce que deviennent les héritiers",
  chapo="C'est la question que posent presque toutes les familles : si mes parents signent un prêt viager hypothécaire, que se passera-t-il pour nous ? La loi protège les héritiers, et leurs options sont simples à comprendre.",
  minutes=5,
  points=[("Jamais plus que le bien","La dette est plafonnée à la valeur du logement."),
          ("Garder ou vendre","Les héritiers choisissent."),
          ("Rien à payer de leur poche","Au-delà de la valeur du bien.")],
  body='''
<h2 id="deces">Au décès : le prêt devient remboursable</h2>
<p>Le prêt viager hypothécaire ne se rembourse pas du vivant de l'emprunteur. À son décès, la somme due devient exigible : le capital prêté et les intérêts qui s'y sont ajoutés chaque année. C'est la succession qui la rembourse.</p>

<h2 id="plafond">Une protection importante : la dette est plafonnée</h2>
<p>Le Code de la consommation prévoit que la dette ne peut pas dépasser la <strong>valeur du bien</strong> au moment du remboursement. Si le logement vaut moins que la somme due, le prêteur ne peut pas réclamer la différence aux héritiers. Ils ne paient jamais de leur poche au-delà de ce que vaut le bien.</p>

<h2 id="options">Les trois options des héritiers</h2>
<ul class="guide-list">
<li><b>Garder le logement.</b> Ils remboursent la somme due, avec leurs propres fonds ou grâce à un nouveau prêt, par exemple un <a href="guide-pret-hypothecaire-succession.html">prêt hypothécaire de succession</a>. Le bien reste dans la famille.</li>
<li><b>Vendre le logement.</b> Le prêteur est remboursé avec le prix de vente, et ce qui reste revient aux héritiers.</li>
<li><b>Laisser le prêteur se rembourser sur le bien.</b> Si personne ne souhaite garder ni vendre, le prêteur fait valoir sa garantie sur le logement, dans le cadre prévu par la loi.</li>
</ul>

<h2 id="succession">Ce qui ne change pas dans la succession</h2>
<p>Les héritiers gardent leurs droits habituels : accepter la succession, l'accepter à concurrence de l'actif net, ou y renoncer. Le notaire chargé de la succession les guide dans ce choix, en tenant compte du prêt et de la valeur du logement.</p>

<h2 id="anticiper">En parler avant de signer</h2>
<p>Un prêt viager hypothécaire réduit ce qui sera transmis, puisque les intérêts s'ajoutent à la dette au fil des années. C'est une décision qui se prend mieux en famille. Nous recommandons d'en parler à vos enfants et à votre notaire avant de signer, et nous pouvons participer à cet échange si vous le souhaitez.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-viager-hypothecaire.html","Notre service prêt viager hypothécaire"),
  faqs=[("Les héritiers peuvent-ils devoir plus que la valeur du logement ?","Non. La loi plafonne la dette à la valeur du bien au moment du remboursement. Le prêteur ne peut pas leur réclamer la différence."),
        ("Les héritiers peuvent-ils garder le logement ?","Oui, en remboursant la somme due. Ils peuvent utiliser leurs propres fonds ou financer ce remboursement par un nouveau prêt."),
        ("Les enfants doivent-ils donner leur accord ?","Non, le propriétaire décide seul. Mais comme le prêt réduit ce qui sera transmis, il est préférable d'en parler en famille avant de signer.")]
),
dict(
  f="guide-pret-viager-hypothecaire-etapes.html",
  date="2026-12-15",
  court="Prêt viager hypothécaire : les étapes",
  tag="Prêt viager hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt viager hypothécaire : les étapes, de l'étude au versement | KAIRN",
       "Étude, estimation du logement, offre de prêt, délai de réflexion de 10 jours, acte chez le notaire, versement : les étapes d'un prêt viager hypothécaire et les documents à prévoir."),
  h1="Prêt viager hypothécaire : les étapes, de l'étude au versement",
  chapo="Un prêt viager hypothécaire se prépare plus qu'il ne se presse. Voici les étapes, dans l'ordre, et ce que vous aurez à fournir, pour savoir à quoi vous attendre avant de vous lancer.",
  minutes=4,
  points=[("Six étapes","Du premier échange au versement des fonds."),
          ("10 jours de réflexion","Prévus par la loi avant d'accepter l'offre."),
          ("Chez votre notaire","Il rédige l'acte et inscrit l'hypothèque.")],
  body='''
<h2 id="etapes">Les étapes, dans l'ordre</h2>
<ol class="guide-list">
<li><b>Un premier échange.</b> Votre âge, votre logement, votre besoin, ce que vous souhaitez transmettre. Nous vous disons si le prêt viager hypothécaire est adapté, ou si une autre solution l'est davantage.</li>
<li><b>Les documents.</b> Pièce d'identité, titre de propriété, taxe foncière, et le tableau d'amortissement s'il reste un crédit sur le logement.</li>
<li><b>L'estimation du logement.</b> Le prêteur le fait estimer, souvent par un expert. C'est cette valeur, avec votre âge, qui fixe le montant prêté.</li>
<li><b>L'offre de prêt.</b> Elle vous est adressée par écrit et précise le montant, le taux, les frais et le montant maximal dû.</li>
<li><b>Le délai de réflexion.</b> La loi vous laisse <strong>10 jours</strong> : vous ne pouvez pas accepter l'offre avant. Profitez-en pour la relire en famille et avec votre notaire.</li>
<li><b>L'acte chez le notaire et le versement.</b> Le notaire rédige l'acte et inscrit l'hypothèque. Les fonds sont ensuite versés, en une fois ou en plusieurs selon le contrat.</li>
</ol>

<h2 id="duree">Combien de temps ?</h2>
<p>Comptez en général plusieurs semaines entre le premier échange et le versement, selon le délai d'estimation du logement et la disponibilité du notaire. Si le financement doit être prêt à une date précise, parlez-nous-en dès le départ.</p>

<h2 id="frais">Les frais à prévoir</h2>
<p>En plus des intérêts, qui s'ajoutent à la dette, il faut compter l'estimation du logement, les frais de dossier éventuels et les frais de l'acte notarié et de l'hypothèque. Ils figurent dans l'offre de prêt. Nos honoraires ne sont dus qu'en cas de succès.</p>

<h2 id="notre-role">Notre rôle à chaque étape</h2>
<p>Peu d'établissements proposent ce prêt. Nous savons lesquels le font, à quelles conditions, et nous préparons le dossier pour vous. Nous restons votre interlocuteur jusqu'à la signature, à distance si vous habitez loin de Lorient.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-viager-hypothecaire.html","Notre service prêt viager hypothécaire"),
  faqs=[("Faut-il se déplacer à Lorient ?","Non. Nous accompagnons les propriétaires de toute la France à distance, et l'acte est signé chez votre notaire."),
        ("Peut-on obtenir un prêt viager hypothécaire s'il reste un crédit sur le logement ?","Oui, en général. Le prêt sert alors d'abord à rembourser ce qui reste dû, et le reste vous est versé."),
        ("Quand peut-on accepter l'offre ?","Pas avant 10 jours après l'avoir reçue : c'est le délai de réflexion prévu par la loi.")]
),
]

for _g in GUIDES_VIAGER:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :"," :").replace(" ?"," ?").replace(" !"," !") for x in _v)
        else: _g[_k]=_v.replace(" :"," :").replace(" ?"," ?").replace(" !"," !")
