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
dict(
  f="guide-garantie-hypothecaire.html",
  date="2026-12-21",
  court="Garantie hypothécaire",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Garantie hypothécaire : définition, montant et durée | KAIRN",
       "Garantie hypothécaire : comment elle fonctionne, combien la banque prête sur la valeur du bien, combien de temps elle dure, comment la lever en cas de vente. Le guide KAIRN."),
  h1="Garantie hypothécaire : comment elle fonctionne",
  chapo="La garantie hypothécaire permet à la banque de s'appuyer sur la valeur d'un bien immobilier plutôt que sur les seuls revenus. C'est elle qui rend possible le prêt hypothécaire. Voici ce qu'elle implique, du jour de la signature à la revente du bien.",
  minutes=6,
  points=[("Un droit sur le bien","Le bien garantit le remboursement du prêt."),
          ("Vous restez propriétaire","Vous l'habitez, le louez ou le vendez."),
          ("Une fin automatique","Un an après la dernière échéance.")],
  body='''
<h2 id="definition">Qu'est-ce qu'une garantie hypothécaire ?</h2>
<p>Une garantie hypothécaire donne à la banque un <strong>droit sur un bien immobilier</strong> pour garantir le remboursement d'un prêt. Si les échéances ne sont plus payées, elle peut, au terme d'une procédure judiciaire, faire vendre le bien et se rembourser en priorité sur le prix. Ce droit suit le bien, même s'il change de propriétaire.</p>
<p>Tant que le prêt est remboursé normalement, rien ne change pour vous : vous restez <strong>propriétaire</strong>, vous pouvez habiter le bien, le louer, y faire des travaux ou le vendre.</p>

<h2 id="formes">Les deux formes de garantie hypothécaire</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Garantie</th><th scope="col">Pour quoi</th><th scope="col">Coût</th></tr></thead>
<tbody>
<tr><th scope="row">Hypothèque conventionnelle</th><td data-label="Pour quoi">Tout prêt : achat, travaux, trésorerie, regroupement, prêt hypothécaire sur un bien déjà détenu</td><td data-label="Coût">Acte notarié, taxes et émoluments proportionnels au montant garanti</td></tr>
<tr><th scope="row">Hypothèque légale du prêteur de deniers (ex-PPD)</th><td data-label="Pour quoi">Seulement la part du prêt qui finance l'achat d'un bien existant ou d'un terrain</td><td data-label="Coût">En général moins coûteuse que l'hypothèque conventionnelle</td></tr>
</tbody></table></div>
<p>Pour un <a href="pret-hypothecaire.html">prêt hypothécaire</a>, c'est-à-dire un prêt obtenu grâce à un bien que vous possédez déjà, c'est l'hypothèque conventionnelle qui s'applique. Le détail des frais est dans notre guide <a href="guide-cout-hypotheque-frais.html">Combien coûte une hypothèque ?</a></p>

<h2 id="montant">Combien peut-on emprunter avec une garantie hypothécaire ?</h2>
<p>La banque ne prête pas la totalité de la valeur du bien. Elle retient une <strong>quotité</strong>, en général jusqu'à 70 % de la valeur, selon la nature du bien et sa localisation. Elle en déduit les crédits qui pèsent déjà dessus.</p>
<p>Exemple simplifié : une maison estimée 400 000 € sans crédit en cours peut garantir un prêt d'environ 280 000 € au maximum. Si 100 000 € restent dus sur un ancien prêt, la marge tombe autour de 180 000 €. Le montant accordé dépend aussi de votre capacité de remboursement : la garantie ne remplace pas une mensualité soutenable.</p>

<h2 id="biens">Quels biens peuvent servir de garantie ?</h2>
<ul class="guide-list">
<li><b>La résidence principale.</b> Le cas le plus courant.</li>
<li><b>Une résidence secondaire ou un bien locatif.</b> Souvent utilisés par les investisseurs et les héritiers.</li>
<li><b>Plusieurs biens à la fois.</b> Pour un montant important, deux biens peuvent être apportés ensemble.</li>
<li><b>Des biens détenus en SCI.</b> La SCI peut consentir la garantie, avec l'accord prévu par ses statuts.</li>
</ul>
<p>Un bien déjà hypothéqué peut parfois recevoir une seconde garantie, après la première. La banque regarde alors ce qui reste disponible sur la valeur.</p>

<h2 id="duree">Combien de temps dure la garantie ?</h2>
<p>L'inscription court jusqu'à <strong>un an après la dernière échéance</strong> prévue du prêt. Si vous remboursez jusqu'au bout, elle s'éteint d'elle-même, sans démarche ni frais.</p>

<h2 id="mainlevee">Vendre le bien ou rembourser plus tôt : la mainlevée</h2>
<p>Si vous vendez le bien ou remboursez le prêt avant son terme, le notaire rembourse la banque sur le prix de vente puis fait procéder à la <strong>mainlevée</strong>, l'acte qui supprime l'inscription. Elle a un coût, à prévoir si une vente est probable pendant la durée du prêt.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Nous estimons avec vous ce que votre bien peut garantir, nous choisissons le bien à apporter si vous en avez plusieurs, et nous présentons le dossier aux établissements qui pratiquent ce type de financement. Le coût complet, frais de garantie compris, est chiffré avant toute décision.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut garantir",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Une garantie hypothécaire, est-ce la même chose qu'un prêt hypothécaire ?","Pas tout à fait. La garantie hypothécaire est la sûreté inscrite sur le bien. Le prêt hypothécaire est le financement accordé grâce à cette garantie, souvent sur un bien que vous possédez déjà."),
        ("Peut-on vendre un bien sous garantie hypothécaire ?","Oui. Le notaire rembourse la banque sur le prix de vente, fait lever la garantie et vous verse le solde."),
        ("La banque peut-elle saisir le bien facilement ?","Non. Elle ne peut agir qu'en cas d'impayés et au terme d'une procédure judiciaire. C'est pourquoi nous vérifions que la mensualité reste supportable avant de monter le dossier."),
        ("Faut-il une garantie hypothécaire pour un crédit immobilier classique ?","Pas forcément : beaucoup de banques acceptent une caution d'un organisme spécialisé. Voir notre guide <a href='guide-garantie-pret-hypotheque-caution.html'>Hypothèque ou caution</a>.")]
),
dict(
  f="guide-choisir-courtier-lorient.html",
  date="2026-12-21",
  court="Choisir son courtier à Lorient",
  tag="Prêt immobilier",
  seo=("Quel courtier choisir à Lorient et dans le Morbihan ? | KAIRN",
       "Prêt immobilier, regroupement de crédits, prêt professionnel : les 6 points à vérifier pour choisir un courtier à Lorient et dans le Morbihan, et les questions à lui poser."),
  h1="Quel courtier choisir à Lorient et dans le Morbihan ?",
  chapo="Courtier national en ligne, réseau d'agences, cabinet indépendant : autour de Lorient, le choix ne manque pas. Voici les points qui font vraiment la différence, et les questions à poser avant de signer un mandat.",
  minutes=6,
  points=[("L'ORIAS","L'inscription se vérifie en deux minutes."),
          ("Les honoraires","Rien à payer avant l'obtention du prêt."),
          ("Les avis","Nombreux, récents, avec des réponses.")],
  body='''
<h2 id="orias">1. Vérifier l'inscription à l'ORIAS</h2>
<p>Un courtier en crédit doit être inscrit à l'<strong>ORIAS</strong>, le registre des intermédiaires en assurance, banque et finance, comme intermédiaire en opérations de banque (IOBSP). Le numéro figure sur son site et ses documents ; il se vérifie gratuitement sur orias.fr. Sans inscription, passez votre chemin.</p>

<h2 id="honoraires">2. Comprendre comment il est payé</h2>
<p>La loi interdit d'exiger le moindre versement d'un particulier <strong>avant l'obtention du prêt</strong>. Un mandat écrit précise la mission et le montant des honoraires. Demandez ce montant dès le premier rendez-vous et comparez-le au gain obtenu sur le taux, l'assurance et les frais.</p>

<h2 id="banques">3. Savoir combien de banques il sollicite vraiment</h2>
<p>Un courtier qui travaille avec beaucoup d'établissements a plus de chances de trouver celui qui correspond à votre profil. Demandez lesquels il va consulter pour votre dossier, et pourquoi. Pour un regroupement de crédits ou un prêt hypothécaire, vérifiez qu'il travaille aussi avec les établissements spécialisés, que les banques de réseau ne proposent pas.</p>

<h2 id="local">4. Privilégier la connaissance du secteur</h2>
<p>Un achat en centre-ville de Lorient, une maison à rénover à Lanester, une résidence secondaire à Carnac ou un terrain à bâtir à Quéven ne se présentent pas de la même façon aux banques. Un courtier qui connaît les établissements du Morbihan et leurs critères gagne du temps et des conditions.</p>

<h2 id="metiers">5. Vérifier qu'il couvre votre besoin</h2>
<p>Beaucoup de courtiers font surtout du prêt immobilier. Si votre projet est un <a href="rachat-de-credits.html">regroupement de crédits</a>, un <a href="pret-professionnel.html">prêt professionnel</a> ou un <a href="pret-hypothecaire.html">prêt hypothécaire</a>, demandez combien de dossiers de ce type il traite et qui s'en occupe.</p>

<h2 id="avis">6. Lire les avis clients</h2>
<p>Regardez la note, mais aussi le nombre d'avis, leur date et les réponses du cabinet. Des avis qui citent un conseiller par son nom et décrivent un vrai projet sont un bon signe.</p>

<h2 id="tableau">Les questions à poser avant de signer</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Question</th><th scope="col">Ce que vous devez obtenir</th></tr></thead>
<tbody>
<tr><th scope="row">Quel est votre numéro ORIAS ?</th><td data-label="Réponse attendue">Un numéro vérifiable sur orias.fr</td></tr>
<tr><th scope="row">Combien vais-je payer, et quand ?</th><td data-label="Réponse attendue">Un montant écrit, payable seulement après l'obtention du prêt</td></tr>
<tr><th scope="row">Quelles banques allez-vous consulter ?</th><td data-label="Réponse attendue">Plusieurs établissements, adaptés à votre profil</td></tr>
<tr><th scope="row">Qui suit mon dossier ?</th><td data-label="Réponse attendue">Un conseiller nommé, joignable directement</td></tr>
<tr><th scope="row">Négociez-vous aussi l'assurance ?</th><td data-label="Réponse attendue">Oui : elle pèse souvent autant que le taux</td></tr>
</tbody></table></div>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Nous sommes un cabinet de courtage installé à Lorient depuis 2012, inscrit à l'ORIAS sous le n° 14003265. Neuf personnes, plus de 20 banques partenaires, une note de 5,0 sur 208 avis Google. Nous traitons le prêt immobilier, le terrain + construction, le regroupement de crédits, le prêt professionnel, le prêt hypothécaire et l'assurance de prêt. L'étude est gratuite et nos honoraires ne sont dus qu'une fois votre financement obtenu. Tout sur notre agence : <a href="courtier-lorient.html">votre courtier à Lorient</a>.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("courtier-lorient.html","Notre agence de Lorient"),
  faqs=[("Un courtier est-il vraiment utile à Lorient ?","Souvent oui : il compare plusieurs banques, négocie aussi l'assurance et les frais, et prépare un dossier complet. Sur un marché où les biens partent vite, une attestation de financement solide aide aussi à convaincre un vendeur."),
        ("Quand faut-il contacter un courtier ?","Avant de visiter, idéalement. Il calcule votre budget réel et vous remet une attestation de financement. Vous pouvez aussi le contacter après la signature du compromis, mais les délais sont plus courts."),
        ("Courtier en ligne ou courtier local ?","Les deux fonctionnent à distance. Un cabinet local connaît mieux les banques du secteur et vous pouvez le rencontrer. L'essentiel reste l'ORIAS, les honoraires annoncés et le nombre de banques consultées.")]
),
dict(
  f="guide-choisir-courtier-pret-hypothecaire.html",
  date="2026-12-21",
  court="Choisir son courtier en prêt hypothécaire",
  tag="Prêt hypothécaire",
  seo=("Courtier en prêt hypothécaire : comment bien le choisir | KAIRN",
       "Prêt hypothécaire, succession, viager hypothécaire : comment choisir un courtier spécialisé, quelles questions lui poser et quels signaux doivent vous alerter."),
  h1="Comment choisir un courtier spécialisé en prêt hypothécaire",
  chapo="Le prêt hypothécaire n'est pas un crédit immobilier comme les autres. Peu de banques le pratiquent, et les dossiers demandent une vraie expertise. Voici comment reconnaître un courtier qui maîtrise le sujet.",
  minutes=5,
  points=[("Des établissements spécialisés","Souvent hors des banques de réseau."),
          ("Une estimation réaliste","Le montant dépend de la valeur du bien."),
          ("Un coût complet","Frais de garantie et honoraires compris.")],
  body='''
<h2 id="specialite">Pourquoi un courtier spécialisé</h2>
<p>Un prêt hypothécaire s'appuie d'abord sur la valeur d'un bien que vous possédez. Beaucoup de banques de réseau le proposent peu ou seulement à leurs clients. Les solutions se trouvent souvent auprès d'<strong>établissements spécialisés</strong>, qu'un courtier généraliste ne consulte pas toujours.</p>

<h2 id="criteres">Les critères qui comptent</h2>
<ul class="guide-list">
<li><b>L'expérience du sujet.</b> Demandez combien de prêts hypothécaires il monte par an, et pour quels profils : héritiers, investisseurs, chefs d'entreprise, seniors.</li>
<li><b>Les établissements consultés.</b> Banques de réseau et établissements spécialisés, pour comparer les deux.</li>
<li><b>Une estimation sérieuse.</b> Il doit vous dire tôt ce que votre bien peut garantir, en général jusqu'à 70 % de sa valeur, moins les crédits en cours, et ce que cela donne en mensualité.</li>
<li><b>Le coût complet.</b> Intérêts, assurance, frais de garantie, frais de dossier et honoraires, présentés ensemble.</li>
<li><b>L'ORIAS et les honoraires.</b> Inscription vérifiable sur orias.fr, et aucun versement avant l'obtention du prêt.</li>
</ul>

<h2 id="cas">Des situations qui demandent de l'expertise</h2>
<p>Payer des <a href="guide-pret-hypothecaire-succession.html">droits de succession</a> sans vendre, racheter la part d'un cohéritier, dégager des liquidités sur un patrimoine locatif, financer un projet professionnel avec ses biens personnels, ou, pour un senior, choisir entre <a href="pret-viager-hypothecaire.html">prêt viager hypothécaire</a> et vente en viager : chacune de ces situations a ses règles et ses pièges.</p>

<h2 id="alerte">Les signaux qui doivent vous alerter</h2>
<ul class="guide-list">
<li>Un versement demandé avant l'obtention du prêt.</li>
<li>Un montant promis sans estimation du bien ni étude de vos revenus.</li>
<li>Un taux annoncé seul, sans le coût total ni les frais de garantie.</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Le prêt hypothécaire est l'une de nos spécialités. Les dossiers sont suivis par <a href="conseiller-brendan-le-roux.html">Brendan Le Roux</a>, dirigeant de KAIRN, et <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a>. Nous travaillons depuis Lorient avec des clients de toute la France, à distance, jusqu'à la signature chez un notaire proche de chez eux. Voir aussi nos <a href="cas-clients-pret-hypothecaire.html">cas clients</a>.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Un courtier en prêt hypothécaire peut-il intervenir partout en France ?","Oui. Le dossier se monte à distance et la garantie est signée chez un notaire proche du bien ou de chez vous."),
        ("Combien coûte un courtier en prêt hypothécaire ?","Les honoraires sont fixés dans un mandat écrit et ne peuvent être payés qu'après l'obtention du prêt. Demandez le montant dès le départ et intégrez-le au coût total."),
        ("Faut-il des revenus élevés pour un prêt hypothécaire ?","La valeur du bien compte beaucoup, mais la banque vérifie toujours que la mensualité reste supportable. Un bon courtier vous le dira avant de monter le dossier.")]
),
dict(
  f="guide-choisir-courtier-regroupement-credits.html",
  date="2026-12-21",
  court="Choisir son courtier en regroupement",
  tag="Regroupement de crédits",
  seo=("Regroupement de crédits : comment choisir son courtier | KAIRN",
       "Regroupement de crédits : les points à vérifier pour choisir un courtier sérieux, les questions à poser et les signaux d'alerte, à Lorient comme partout en France."),
  h1="Regroupement de crédits : comment choisir son courtier",
  chapo="Le regroupement de crédits attire beaucoup d'offres, toutes plus rassurantes les unes que les autres. Pour faire le bon choix, il faut regarder au-delà de la mensualité promise.",
  minutes=5,
  points=[("Le coût total","Pas seulement la nouvelle mensualité."),
          ("Plusieurs scénarios","Avec et sans garantie, plusieurs durées."),
          ("Un avis franc","Y compris quand l'opération ne vaut pas le coup.")],
  body='''
<h2 id="mensualite">Regarder au-delà de la mensualité</h2>
<p>Un regroupement baisse en général la mensualité en <strong>allongeant la durée</strong>, ce qui peut augmenter le coût total. Un courtier sérieux vous présente toujours les deux chiffres côte à côte, avec les frais : indemnités de remboursement anticipé, frais de dossier, frais de garantie, honoraires.</p>

<h2 id="criteres">Les points à vérifier</h2>
<ul class="guide-list">
<li><b>L'inscription à l'ORIAS</b>, vérifiable sur orias.fr.</li>
<li><b>Aucun versement avant l'obtention du prêt</b> : c'est la loi.</li>
<li><b>Plusieurs scénarios chiffrés</b> : avec ou sans garantie sur le bien, plusieurs durées, avec ou sans trésorerie.</li>
<li><b>Les établissements consultés</b> : le regroupement passe souvent par des établissements spécialisés.</li>
<li><b>Un bilan complet</b> de vos crédits et de votre budget avant toute proposition.</li>
</ul>

<h2 id="alerte">Les signaux qui doivent vous alerter</h2>
<ul class="guide-list">
<li>Une baisse de mensualité promise avant toute étude de votre situation.</li>
<li>Un versement demandé pour « débloquer » le dossier.</li>
<li>Aucune information sur la durée ni sur le coût total.</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Nos dossiers de regroupement sont suivis par <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a> et <a href="conseiller-tifenn-le-bouedec.html">Tifenn Le Bouëdec</a>. Nous présentons plusieurs scénarios avant toute décision, et nous disons franchement quand l'opération ne vaut pas le coup. Agence à Lorient, accompagnement partout en France, et des pages dédiées pour <a href="regroupement-credits-lorient.html">Lorient</a>, <a href="regroupement-credits-vannes.html">Vannes</a>, <a href="regroupement-credits-quimper.html">Quimper</a> ou <a href="regroupement-credits-rennes.html">Rennes</a>.</p>
''',
  sim="sim_rachat", sim_titre="Simulez votre regroupement",
  lien=("rachat-de-credits.html","Notre service regroupement de crédits"),
  faqs=[("Faut-il passer par un courtier pour un regroupement de crédits ?","Ce n'est pas obligatoire, mais un courtier compare plusieurs établissements spécialisés et chiffre plusieurs scénarios, ce qu'une banque seule ne fait pas."),
        ("Un courtier peut-il refuser de faire le regroupement ?","Oui, et c'est bon signe : si l'opération coûte plus qu'elle ne rapporte, il doit vous le dire."),
        ("Combien de temps faut-il ?","Comptez en général quelques semaines entre le premier bilan et le versement des fonds, selon la rapidité à réunir les documents et la présence ou non d'une garantie.")]
),
dict(
  f="guide-choisir-courtier-pret-professionnel.html",
  date="2026-12-21",
  court="Choisir son courtier en prêt pro",
  tag="Prêt professionnel",
  seo=("Quel courtier pour un prêt professionnel à Lorient ? | KAIRN",
       "Création, reprise, murs, matériel, profession libérale : comment choisir un courtier en prêt professionnel à Lorient et dans le Morbihan, et ce qu'il doit vous apporter."),
  h1="Quel courtier pour un prêt professionnel à Lorient ?",
  chapo="Pour financer une création, une reprise, des locaux ou du matériel, la banque juge un projet autant qu'un dossier. Un courtier en prêt professionnel vous aide à présenter les deux. Voici comment le choisir.",
  minutes=5,
  points=[("Un dossier bancable","Prévisionnel, apport, garanties."),
          ("Les bonnes banques","Chacune a ses secteurs de prédilection."),
          ("Le prêt et l'assurance","Négociés ensemble.")],
  body='''
<h2 id="role">Ce qu'un courtier en prêt pro doit vous apporter</h2>
<ul class="guide-list">
<li><b>Un dossier que la banque comprend vite</b> : présentation du projet, prévisionnel cohérent, apport, besoins réels.</li>
<li><b>Le bon choix d'établissements</b> : chaque banque a ses secteurs et ses tailles de projet de prédilection, surtout en région.</li>
<li><b>Les garanties</b> : caution personnelle, nantissement, Bpifrance, société de caution mutuelle. Le courtier cherche à les limiter.</li>
<li><b>L'assurance emprunteur</b>, souvent négligée sur un prêt pro alors qu'elle pèse sur le coût.</li>
</ul>

<h2 id="criteres">Les points à vérifier</h2>
<ul class="guide-list">
<li><b>L'expérience du prêt professionnel</b>, pas seulement du prêt immobilier : demandez des exemples de projets proches du vôtre (commerce, artisan, profession libérale, murs en SCI).</li>
<li><b>La connaissance du tissu local</b> : à Lorient, les banques connaissent bien le port, la pêche, l'artisanat, le commerce de centre-ville et les professions de santé.</li>
<li><b>L'inscription à l'ORIAS</b> et des honoraires fixés par écrit.</li>
<li><b>Un interlocuteur nommé</b>, joignable pendant toute la durée du projet.</li>
</ul>

<h2 id="projets">Les projets que nous finançons le plus</h2>
<p><a href="guide-pret-creation-entreprise.html">Création d'entreprise</a>, <a href="guide-pret-reprise-entreprise.html">reprise de fonds de commerce ou de société</a>, <a href="guide-achat-murs-professionnels-sci.html">achat de murs en SCI</a>, <a href="guide-pret-profession-liberale.html">installation en profession libérale</a>, matériel, véhicules et travaux.</p>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Cabinet installé à Lorient depuis 2012, inscrit à l'ORIAS sous le n° 14003265, KAIRN finance des entreprises et des professions libérales dans le Morbihan, le Finistère et partout en France, avec plus de 20 banques partenaires. Nos clients en parlent : « C'est notre 3ème projet avec eux, en perso et en pro, et c'est une réussite à chaque fois » (Mathieu C., avis Google). Voir aussi nos pages <a href="pret-professionnel-vannes.html">Vannes</a>, <a href="pret-professionnel-quimper.html">Quimper</a>, <a href="pret-professionnel-brest.html">Brest</a> et <a href="pret-professionnel-rennes.html">Rennes</a>.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Faut-il un courtier pour un prêt professionnel ?","Ce n'est pas obligatoire, mais un courtier présente le projet à plusieurs banques à la fois et sait lesquelles financent votre secteur. Cela fait souvent gagner du temps et de meilleures conditions."),
        ("Ma banque actuelle suffit-elle ?","Elle vous connaît, c'est un atout. Mais sans comparaison, impossible de savoir si ses conditions sont bonnes. Le courtier peut d'ailleurs inclure votre banque dans la consultation."),
        ("Quels documents préparer ?","Présentation du projet, prévisionnel sur trois ans, derniers bilans si l'entreprise existe, justificatifs d'apport, devis ou compromis, et vos documents personnels.")]
),
dict(
  f="guide-courtier-ou-banque.html",
  date="2026-12-22",
  court="Courtier ou banque ?",
  tag="Prêt immobilier",
  seo=("Courtier ou banque : que choisir pour son prêt ? | KAIRN",
       "Passer par sa banque ou par un courtier pour un prêt immobilier, professionnel ou un regroupement de crédits : avantages, limites, coût, et dans quels cas chaque option est la meilleure."),
  h1="Courtier ou banque : que choisir pour votre prêt ?",
  chapo="Votre banque vous connaît, un courtier compare. Les deux voies peuvent mener à un bon financement. Tout dépend de votre profil, de votre projet et du temps que vous voulez y consacrer.",
  minutes=5,
  points=[("La banque","Une seule offre, celle de la maison."),
          ("Le courtier","Plusieurs banques consultées en même temps."),
          ("Le coût","Des honoraires, payés seulement si le prêt est obtenu.")],
  body='''
<h2 id="banque">Passer directement par sa banque</h2>
<p>Votre banque connaît vos comptes et votre historique. Si vous êtes un bon client et que votre projet est simple, elle peut faire une offre correcte, rapidement. Mais elle ne propose que ses propres conditions, et vous devez négocier seul. Pour comparer, il faut refaire le dossier dans chaque établissement.</p>

<h2 id="courtier">Passer par un courtier</h2>
<p>Le courtier présente votre dossier à plusieurs banques en même temps et négocie le taux, l'assurance, les garanties et les frais. Il sait quel établissement accepte quel profil. C'est souvent décisif pour les projets qui sortent du cadre : primo-accédant avec peu d'apport, profession libérale récemment installée, prêt hypothécaire, regroupement de crédits, terrain + construction.</p>

<h2 id="tableau">En résumé</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col"></th><th scope="col">Votre banque</th><th scope="col">Un courtier</th></tr></thead>
<tbody>
<tr><th scope="row">Nombre d'offres</th><td data-label="Banque">Une</td><td data-label="Courtier">Plusieurs, comparées</td></tr>
<tr><th scope="row">Négociation</th><td data-label="Banque">Par vous</td><td data-label="Courtier">Par le courtier, taux et assurance</td></tr>
<tr><th scope="row">Coût</th><td data-label="Banque">Frais de dossier</td><td data-label="Courtier">Frais de dossier + honoraires, après obtention</td></tr>
<tr><th scope="row">Profils atypiques</th><td data-label="Banque">Selon sa politique</td><td data-label="Courtier">Recherche de l'établissement adapté</td></tr>
<tr><th scope="row">Temps passé</th><td data-label="Banque">Un rendez-vous par banque</td><td data-label="Courtier">Un seul dossier</td></tr>
</tbody></table></div>

<h2 id="les-deux">Les deux ne s'opposent pas</h2>
<p>Un courtier peut inclure votre banque dans la consultation. Si elle fait la meilleure offre, vous restez chez elle, avec des conditions souvent meilleures que celles obtenues seul. Vous n'êtes jamais obligé d'accepter une offre présentée par le courtier.</p>

<h2 id="quand">Quand le courtier fait la plus grande différence</h2>
<ul class="guide-list">
<li>Un premier achat avec un apport limité.</li>
<li>Un projet professionnel : création, reprise, murs, installation libérale.</li>
<li>Un <a href="pret-hypothecaire.html">prêt hypothécaire</a> ou un <a href="rachat-de-credits.html">regroupement de crédits</a>, qui passent souvent par des établissements spécialisés.</li>
<li>Un calendrier serré, par exemple un compromis déjà signé.</li>
</ul>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Courtier installé à Lorient depuis 2012, inscrit à l'ORIAS sous le n° 14003265, KAIRN travaille avec plus de 20 banques. L'étude est gratuite et nos honoraires ne sont dus qu'une fois votre financement obtenu. Voir aussi <a href="guide-choisir-courtier-lorient.html">comment choisir son courtier</a> et <a href="guide-cout-courtier-credit.html">combien coûte un courtier</a>.</p>
''',
  sim="sim_capacite", sim_titre="Combien pouvez-vous emprunter ?",
  lien=("credit-immobilier.html","Notre service prêt immobilier"),
  faqs=[("Un courtier obtient-il toujours un meilleur taux que ma banque ?","Pas toujours, mais il compare plusieurs offres, y compris parfois celle de votre banque. Le gain se joue aussi sur l'assurance, les garanties et les frais, pas seulement sur le taux."),
        ("Dois-je changer de banque si je passe par un courtier ?","La banque qui prête demande souvent de domicilier vos revenus. Les conditions sont négociées et précisées dans l'offre ; un courtier peut aussi les assouplir."),
        ("Puis-je contacter ma banque et un courtier en même temps ?","Oui. Dites simplement au courtier ce que votre banque vous propose : il en tiendra compte pour la consultation.")]
),
dict(
  f="guide-cout-courtier-credit.html",
  date="2026-12-22",
  court="Combien coûte un courtier ?",
  tag="Prêt immobilier",
  seo=("Combien coûte un courtier en crédit ? Honoraires et règles | KAIRN",
       "Honoraires d'un courtier en crédit immobilier, professionnel ou en regroupement : comment ils sont fixés, quand ils sont payés, ce que dit la loi et comment les comparer au gain obtenu."),
  h1="Combien coûte un courtier en crédit ?",
  chapo="Les honoraires d'un courtier sont libres, mais encadrés. Voici comment ils sont fixés, quand vous les payez et comment savoir s'ils valent le coup.",
  minutes=4,
  points=[("Un mandat écrit","Le montant est connu dès le départ."),
          ("Rien avant le prêt","C'est la loi pour les particuliers."),
          ("Un calcul simple","Honoraires contre économies obtenues.")],
  body='''
<h2 id="comment">Comment le courtier est payé</h2>
<p>Un courtier perçoit en général deux types de rémunération : des <strong>honoraires</strong> payés par le client, et parfois une commission versée par la banque qui accorde le prêt. Les honoraires sont fixés librement par chaque cabinet, souvent en pourcentage du montant emprunté avec un minimum, ou sous forme de forfait.</p>

<h2 id="loi">Ce que dit la loi</h2>
<ul class="guide-list">
<li>Le courtier doit être inscrit à l'<strong>ORIAS</strong> comme intermédiaire en opérations de banque.</li>
<li>Avant toute démarche, il vous remet un <strong>mandat écrit</strong> qui précise sa mission et sa rémunération.</li>
<li>Pour un particulier, <strong>aucun versement ne peut être exigé avant l'obtention du prêt</strong>, c'est-à-dire avant le déblocage des fonds.</li>
</ul>

<h2 id="valoir">Comment savoir si ça vaut le coup</h2>
<p>Comparez les honoraires au gain réel : écart de taux sur toute la durée, assurance emprunteur (souvent la plus grosse économie), frais de garantie et de dossier négociés. Ajoutez le temps gagné et, pour les dossiers difficiles, le simple fait d'obtenir un accord. Demandez au courtier de vous présenter ce calcul.</p>

<h2 id="frais-bancaires">Ne pas confondre avec les frais de la banque</h2>
<p>Les frais de dossier, de garantie (caution ou hypothèque) et l'assurance sont facturés par la banque ou l'assureur, avec ou sans courtier. Ils apparaissent dans l'offre de prêt et dans le TAEG.</p>

<h2 id="kairn">Et KAIRN ?</h2>
<p>Chez KAIRN, l'étude est gratuite. Le montant de nos honoraires est indiqué dans le mandat avant toute démarche, et ils ne sont dus qu'une fois votre financement obtenu. Demandez-nous le chiffrage pour votre projet : <a href="contact.html">contact</a>.</p>
''',
  sim=None, sim_titre="",
  lien=("credit-immobilier.html","Notre service prêt immobilier"),
  faqs=[("Peut-on négocier les honoraires d'un courtier ?","Ils sont fixés dans le mandat. Certains cabinets les adaptent selon le montant ou la complexité du dossier : posez la question avant de signer."),
        ("Les honoraires du courtier sont-ils inclus dans le prêt ?","Ils peuvent souvent être financés dans le plan de financement, selon la banque et l'apport. Ils entrent alors dans le calcul du TAEG."),
        ("Que se passe-t-il si le courtier ne trouve pas de prêt ?","Pour un particulier, vous ne payez rien : aucun honoraire ne peut être exigé avant l'obtention du prêt.")]
),
]

for _g in GUIDES_IMMO:
    for _k in ("seo","h1","court","chapo"):
        _v=_g[_k]
        if isinstance(_v,tuple): _g[_k]=tuple(x.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!") for x in _v)
        else: _g[_k]=_v.replace(" :","\u00a0:").replace(" ?","\u00a0?").replace(" !","\u00a0!")
