# Guides prêt immobilier ajoutés le 20 décembre 2026 (référencement sur tous les métiers, demande de Brendan).
# Pratiques bancaires générales seulement (règle des 35 %, revenus locatifs retenus en partie), aucun taux,
# aucun avantage fiscal chiffré, aucune banque nommée.

GUIDES_IMMO = [
dict(
  f="guide-pret-investissement-locatif.html",
  date="2026-12-20",
  court="Financer un investissement locatif",
  tag="Prêt immobilier",
  seo=("Prêt pour investissement locatif : comment la banque calcule | KAIRN",
       "Revenus locatifs retenus, taux d'endettement, apport, nom propre ou SCI, location nue ou meublée : comment se finance un investissement locatif et ce que la banque regarde."),
  h1="Investissement locatif : comment la banque finance votre projet",
  chapo="Un investissement locatif se finance en partie avec les loyers qu'il rapportera. Encore faut-il savoir comment la banque les compte, et quel montage présenter. Voici les règles du jeu.",
  minutes=5,
  points=[("Les loyers","Pris en compte en partie par la banque."),
          ("Le montage","Nom propre ou SCI, nu ou meublé."),
          ("La règle des 35 %","S'applique aussi à l'investissement.")],
  body='''
<h2 id="loyers">Comment la banque compte les loyers</h2>
<p>La banque ne retient en général qu'une <strong>partie des loyers attendus</strong>, souvent autour de 70 %, pour tenir compte de la vacance, des charges et des impayés. Ces loyers s'ajoutent à vos revenus pour calculer votre taux d'endettement, plafonné à 35 % assurance comprise, ou viennent en déduction des charges selon la méthode de la banque.</p>
<p>Pour un bien déjà loué, le bail en cours fait foi. Pour un bien vide, la banque demande souvent une estimation de loyer par une agence.</p>

<h2 id="montage">Quel montage présenter ?</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Montage</th><th scope="col">Principe</th><th scope="col">Pour la banque</th></tr></thead>
<tbody>
<tr><th scope="row">Nom propre, location nue</th><td>Vous achetez seul ou à deux, vous louez vide</td><td>Le plus simple à financer</td></tr>
<tr><th scope="row">Nom propre, location meublée</th><td>Statut de loueur en meublé</td><td>Même analyse, loyers souvent plus élevés</td></tr>
<tr><th scope="row">SCI</th><td>Une société civile achète et loue</td><td>Analyse des associés, caution personnelle demandée</td></tr>
</tbody></table></div>
<p>Le choix du statut a des conséquences fiscales importantes : il se fait avec votre expert-comptable ou votre conseiller en gestion de patrimoine.</p>

<h2 id="apport">Apport et durée</h2>
<ul class="guide-list">
<li><b>L'apport</b> couvre au moins les frais de notaire dans la plupart des dossiers. Un investisseur avec une bonne épargne peut parfois financer davantage.</li>
<li><b>La durée</b> joue sur la mensualité et donc sur l'équilibre entre loyer et remboursement.</li>
<li><b>Les travaux</b> peuvent être intégrés au prêt, sur devis.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Nous calculons avec vous l'équilibre du projet, nous choisissons les banques qui financent le plus volontiers l'investissement locatif et nous négocions le taux, l'assurance et la garantie. Si vous possédez déjà des biens remboursés, un <a href="guide-pret-hypothecaire-investisseur.html">prêt hypothécaire</a> peut aussi dégager des liquidités pour réinvestir.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("credit-immobilier.html","Notre service prêt immobilier"),
  faqs=[("Peut-on investir sans apport ?","C'est plus difficile qu'avant, mais possible pour certains profils avec une épargne solide et un projet bien équilibré. La plupart des banques demandent au moins les frais."),
        ("Les loyers sont-ils pris à 100 % ?","Rarement. Les banques retiennent en général une partie des loyers, souvent autour de 70 %, pour tenir compte des charges et de la vacance."),
        ("Faut-il passer par une SCI ?","Ce n'est pas obligatoire. La SCI facilite l'achat à plusieurs et la transmission, mais elle a des conséquences fiscales à étudier avec un spécialiste.")]
),
dict(
  f="guide-pret-residence-secondaire.html",
  date="2026-12-20",
  court="Financer une résidence secondaire",
  tag="Prêt immobilier",
  seo=("Prêt pour une résidence secondaire : ce que la banque regarde | KAIRN",
       "Maison de vacances, pied-à-terre en bord de mer : apport, taux d'endettement, reste à vivre, location saisonnière. Comment financer une résidence secondaire en Bretagne ou ailleurs."),
  h1="Résidence secondaire : comment la financer",
  chapo="Une maison en bord de mer, un pied-à-terre près de la famille : la résidence secondaire se finance comme une résidence principale, mais les banques y regardent de plus près. Voici ce qui fait la différence.",
  minutes=4,
  points=[("Deux crédits","Souvent un prêt principal encore en cours."),
          ("L'apport","Plus souvent demandé que pour une résidence principale."),
          ("Le reste à vivre","Doit rester confortable.")],
  body='''
<h2 id="banque">Ce que la banque regarde</h2>
<ul class="guide-list">
<li><b>Le taux d'endettement</b>, plafonné à 35 % assurance comprise, en additionnant le prêt de votre résidence principale et le nouveau prêt.</li>
<li><b>Le reste à vivre</b> : ce qu'il vous reste chaque mois une fois toutes les mensualités payées.</li>
<li><b>L'apport</b> : la banque attend en général au moins les frais de notaire, souvent davantage.</li>
<li><b>Votre épargne</b> après l'achat, qui montre que le projet ne vous met pas en tension.</li>
</ul>

<h2 id="location">Et la location saisonnière ?</h2>
<p>Si vous comptez louer le bien une partie de l'année, les banques sont prudentes sur ces revenus, qui varient d'une saison à l'autre. Elles les retiennent rarement en totalité, voire pas du tout. Mieux vaut bâtir le projet pour qu'il tienne sans eux, et voir les loyers comme un bonus.</p>

<h2 id="leviers">Les leviers pour faire passer le dossier</h2>
<ul class="guide-list">
<li><b>Allonger la durée</b> du nouveau prêt pour alléger la mensualité.</li>
<li><b>Renégocier ou faire racheter</b> le prêt de la résidence principale. Voir notre guide sur <a href="guide-rachat-pret-immobilier.html">le rachat de prêt</a>.</li>
<li><b>Changer d'assurance de prêt</b> sur le premier crédit pour baisser vos charges. Voir <a href="guide-assurance-pret-loi-lemoine.html">la loi Lemoine</a>.</li>
<li><b>Utiliser la valeur de votre résidence principale</b> déjà remboursée, avec un <a href="pret-hypothecaire.html">prêt hypothécaire</a>.</li>
</ul>

<h2 id="kairn">Notre rôle</h2>
<p>Depuis Lorient, nous accompagnons des projets de résidence secondaire sur tout le littoral breton, du golfe du Morbihan au pays de Quimperlé, et partout en France. Nous savons quelles banques sont les plus ouvertes à ces projets.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("credit-immobilier.html","Notre service prêt immobilier"),
  faqs=[("Les taux sont-ils plus élevés pour une résidence secondaire ?","Les banques peuvent être un peu plus exigeantes, surtout sur l'apport. La mise en concurrence de plusieurs banques compte encore plus que pour une résidence principale."),
        ("Peut-on acheter une résidence secondaire avec un prêt en cours ?","Oui, si le total de vos mensualités reste dans les limites de la banque et que votre reste à vivre est suffisant."),
        ("Les revenus de location saisonnière comptent-ils ?","Rarement en totalité. Les banques préfèrent un projet qui tient sans eux.")]
),
dict(
  f="guide-pret-achat-avec-travaux.html",
  date="2026-12-20",
  court="Financer un achat avec travaux",
  tag="Prêt immobilier",
  seo=("Achat avec travaux : financer le bien et la rénovation dans un seul prêt | KAIRN",
       "Maison à rénover, appartement à rafraîchir : intégrer les travaux au prêt immobilier, devis, déblocage des fonds, rénovation énergétique et aides. Ce qu'il faut savoir avant de signer."),
  h1="Achat avec travaux : un seul prêt pour le bien et la rénovation",
  chapo="Acheter un bien à rénover permet souvent de payer moins cher et de faire un logement à son goût. À condition de financer les travaux dès le départ, dans le même prêt. Voici comment s'y prendre.",
  minutes=5,
  points=[("Un seul prêt","Le bien et les travaux ensemble."),
          ("Des devis","Indispensables avant la demande."),
          ("Un déblocage","Au fil des factures.")],
  body='''
<h2 id="principe">Le principe : tout dans le même prêt</h2>
<p>Les travaux s'intègrent au prêt immobilier, avec le même taux et la même durée, à condition d'être <strong>chiffrés par des devis</strong> au moment de la demande. C'est bien plus avantageux qu'un crédit travaux séparé souscrit après coup.</p>

<h2 id="devis">Préparer les devis</h2>
<ul class="guide-list">
<li><b>Faites chiffrer avant le compromis</b>, ou pendant le délai de la condition suspensive de prêt.</li>
<li><b>Prévoyez une marge</b> pour les imprévus, fréquents dans l'ancien.</li>
<li><b>Vérifiez les qualifications</b> des artisans, notamment la mention RGE pour la rénovation énergétique.</li>
</ul>

<h2 id="deblocage">Comment les fonds sont versés</h2>
<p>Le prix du bien est versé le jour de la vente chez le notaire. La part des travaux est débloquée ensuite, au fur et à mesure, sur présentation des factures. Pendant cette période, vous payez en général des intérêts sur les sommes déjà versées.</p>

<h2 id="energie">Rénovation énergétique</h2>
<p>Un logement avec une mauvaise note au diagnostic de performance énergétique est souvent moins cher à l'achat, mais demande des travaux d'isolation ou de chauffage. Des aides publiques et l'éco-prêt à taux zéro peuvent compléter le financement, sous conditions. Nous les intégrons au plan de financement quand vous y avez droit.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous calculons le budget total, bien et travaux, nous vérifions que les devis rassurent la banque et nous négocions un prêt adapté au calendrier du chantier. Nous accompagnons les projets de rénovation à Lorient, dans le Morbihan, en Bretagne et partout en France.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("credit-immobilier.html","Notre service prêt immobilier"),
  faqs=[("Peut-on ajouter des travaux au prêt après l'achat ?","C'est possible avec un nouveau prêt, mais souvent moins avantageux. Mieux vaut intégrer les travaux dès le départ, sur devis."),
        ("Faut-il des devis signés ?","Des devis détaillés suffisent en général pour la demande de prêt. La banque débloque ensuite les fonds sur factures."),
        ("Les travaux que je fais moi-même sont-ils finançables ?","En général seulement l'achat des matériaux, sur factures. Les banques préfèrent des travaux réalisés par des professionnels.")]
),
]

for _g in GUIDES_IMMO:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!") for x in _v)
        else: _g[_k]=_v.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!")
