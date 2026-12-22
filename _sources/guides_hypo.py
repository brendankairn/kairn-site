# Guides prêt hypothécaire ajoutés le 7 décembre 2026 (objectif : référence nationale sur le prêt hypothécaire).
# Cibles données par Brendan (07/12/2026) : profils patrimoniaux (beaux revenus, patrimoine immobilier),
# héritiers qui refinancent des biens reçus en succession, investisseurs qui dégagent des liquidités, retraités.
# Quotité : jusqu'à 70 % de la valeur du bien, selon le lieu et le bien (Brendan, 07/12/2026).
# Mêmes règles que guides.py : faits vérifiables, aucun taux ni chiffre de marché inventé, aucun prêteur nommé.

AUTEUR_BRENDAN = ("Brendan Le Roux", "conseiller-brendan-le-roux.html", "dirigeant de KAIRN, expert en prêt hypothécaire")

GUIDES_HYPO = [
dict(
  f="guide-pret-hypothecaire-succession.html",
  date="2026-12-07",
  court="Refinancer un bien reçu en succession",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Bien reçu en succession : le refinancer grâce au prêt hypothécaire | KAIRN",
       "Garder la maison de famille, racheter la part d'un frère ou d'une sœur, payer les droits de succession, dégager des liquidités : comment refinancer un bien hérité avec un prêt hypothécaire."),
  h1="Bien reçu en succession : le refinancer plutôt que le vendre",
  chapo="Vous avez hérité d'un bien immobilier, seul ou avec vos frères et sœurs. Faut-il vendre ? Pas forcément. Un prêt hypothécaire permet souvent de garder le bien tout en réglant ce qui doit l'être : la part des autres héritiers, les droits de succession ou un projet personnel.",
  minutes=6,
  points=[("Garder le bien de famille","Sans le mettre en vente dans l'urgence."),
          ("Racheter la part des autres","Le rachat de soulte se finance avec le bien lui-même."),
          ("Dégager des liquidités","Pour payer les droits ou financer un projet.")],
  body='''
<h2 id="situations">Les trois situations que nous rencontrons le plus</h2>
<ul class="guide-list">
<li><b>Racheter la part des autres héritiers.</b> Plusieurs enfants héritent ensemble d'une maison, et l'un d'eux veut la garder. Il doit verser aux autres la valeur de leur part : c'est le <strong>rachat de soulte</strong>. Le prêt est garanti par le bien qu'il conserve.</li>
<li><b>Payer les droits de succession.</b> Les droits sont dus alors que l'héritage est surtout fait d'immobilier, et non de liquidités. Plutôt que de vendre vite, et souvent mal, un prêt adossé au bien permet de régler l'administration fiscale.</li>
<li><b>Mobiliser un patrimoine reçu.</b> Le bien est libre de tout crédit. Vous souhaitez en tirer des liquidités pour un achat, des travaux, un projet professionnel ou une donation, sans vous en séparer.</li>
</ul>

<h2 id="indivision">Héritiers en indivision : tout le monde doit être d'accord</h2>
<p>Tant que le partage n'est pas fait, les héritiers sont en <strong>indivision</strong> : chacun possède une part du tout. Donner le bien en garantie est un acte grave, qui demande en règle générale l'<strong>accord de tous les indivisaires</strong>. C'est pourquoi le montage se prépare avec le notaire chargé de la succession, souvent en même temps que l'acte de partage ou de rachat de soulte.</p>

<h2 id="montant">Combien pouvez-vous obtenir ?</h2>
<p>Le prêteur fait estimer le bien et prête une partie de sa valeur, <strong>jusqu'à 70 % environ</strong> selon sa situation et sa nature. Une maison de famille dans une zone recherchée ne sera pas regardée comme un bien atypique à la campagne. Vos revenus comptent aussi : avec un prêt amortissable, la mensualité doit rester supportable.</p>
<p>Dans un rachat de soulte, le calcul est simple à poser : la banque finance la part à verser aux autres héritiers, plus les frais, en s'appuyant sur la valeur du bien entier que vous allez détenir seul.</p>

<h2 id="calendrier">Le bon calendrier</h2>
<p>La déclaration de succession doit en principe être déposée dans les six mois du décès, lorsque celui-ci a eu lieu en France métropolitaine. Un prêt hypothécaire demande lui aussi du temps : estimation du bien, étude du dossier, offre de prêt, puis signature chez le notaire. Mieux vaut donc nous consulter <strong>dès l'ouverture de la succession</strong>, pour que le financement soit prêt quand le notaire en a besoin.</p>

<h2 id="alternatives">Les autres options à comparer</h2>
<p>Le prêt hypothécaire n'est pas toujours la meilleure réponse. Selon les cas, il faut aussi regarder le <strong>paiement fractionné ou différé des droits</strong>, prévu par l'administration fiscale, la vente d'un autre bien de la succession, ou une sortie d'indivision organisée autrement. Nous faisons cette comparaison avec vous et, si besoin, avec votre notaire.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Les biens reçus en succession sont souvent atypiques : maison ancienne, bien occupé, part en indivision, plusieurs héritiers aux attentes différentes. Nous savons quels prêteurs acceptent ces dossiers et comment les présenter. L'étude est gratuite et les honoraires ne sont dus qu'en cas de succès.</p>
<h2 id="quel-courtier">Quel courtier pour un prêt de succession ?</h2>
<p>Cherchez un courtier qui monte régulièrement des prêts hypothécaires, et pas seulement des prêts immobiliers classiques : il doit consulter à la fois les banques de réseau et les établissements spécialisés, estimer tôt ce que le bien peut garantir et travailler avec le notaire chargé de la succession. Vérifiez aussi son inscription à l'ORIAS et qu'aucun versement n'est demandé avant l'obtention du prêt. Chez KAIRN, ces dossiers sont suivis par <a href="conseiller-brendan-le-roux.html">Brendan Le Roux</a> et <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a>, depuis Lorient et partout en France. Voir aussi <a href="guide-choisir-courtier-pret-hypothecaire.html">comment choisir un courtier en prêt hypothécaire</a>.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que le bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Peut-on emprunter pour payer des droits de succession ?","Oui. Le prêt est en général garanti par une hypothèque sur un bien de la succession ou sur un bien que vous possédez déjà. Il faut l'anticiper, car le délai pour déclarer la succession est en principe de six mois."),
        ("Peut-on hypothéquer un bien en indivision ?","Oui, mais il faut en règle générale l'accord de tous les indivisaires. Le plus simple est souvent de prévoir le financement au moment du partage ou du rachat de soulte, chez le notaire."),
        ("Le bien hérité doit-il être libre de tout crédit ?","Non. S'il reste un crédit, la banque en tient compte : le montant que vous pouvez obtenir correspond à la part de la valeur du bien qui n'est pas déjà financée.")]
),
dict(
  f="guide-pret-hypothecaire-investisseur.html",
  date="2026-12-07",
  court="Investisseurs : dégager des liquidités",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Investisseur immobilier : dégager des liquidités de son patrimoine | KAIRN",
       "Vos biens locatifs sont remboursés ou presque ? Le prêt hypothécaire permet de dégager des liquidités pour réinvestir sans vendre. Montage en nom propre ou en SCI, points de vigilance, fiscalité."),
  h1="Investisseur : dégager des liquidités de votre parc immobilier",
  chapo="Vos premiers investissements locatifs sont remboursés, ou presque. Votre patrimoine a pris de la valeur, mais il dort. Le prêt hypothécaire permet de le remettre au travail : vous dégagez des liquidités en gardant vos biens et leurs loyers.",
  minutes=6,
  points=[("Sans vendre","Vous gardez vos biens et leurs loyers."),
          ("Pour réinvestir","Un nouvel achat, des travaux, un autre projet."),
          ("En nom propre ou en SCI","Le montage suit la détention des biens.")],
  body='''
<h2 id="principe">Le principe : mettre au travail la valeur déjà acquise</h2>
<p>Un bien acheté il y a dix ou quinze ans et largement remboursé représente une valeur que vous ne pouvez pas utiliser sans le vendre. Le prêt hypothécaire change cela : un ou plusieurs biens servent de garantie, et le prêteur vous prête en s'appuyant sur leur valeur, <strong>jusqu'à 70 % environ</strong> selon leur situation et leur nature, moins ce qui reste éventuellement dû.</p>

<h2 id="usages">Ce que nos clients investisseurs financent</h2>
<ul class="guide-list">
<li><b>Un nouvel achat.</b> Les fonds servent d'apport, ou financent directement l'acquisition d'un autre bien.</li>
<li><b>Des travaux.</b> Rénovation énergétique d'un logement loué, division d'un immeuble, remise en état entre deux locataires.</li>
<li><b>Une réorganisation du patrimoine.</b> Rembourser des crédits plus coûteux, sortir d'une indivision, racheter les parts d'un associé de SCI.</li>
<li><b>Un projet hors immobilier.</b> Une entreprise, une participation, un besoin familial.</li>
</ul>

<h2 id="sci">Nom propre ou SCI</h2>
<p>Si vos biens sont détenus par une <strong>SCI</strong>, c'est elle qui emprunte et qui donne ses biens en garantie. Il faut vérifier que les statuts le permettent et réunir la décision des associés dans les formes prévues. Les prêteurs regardent alors les comptes de la SCI, les loyers, et souvent la situation personnelle des associés. Si vous détenez en nom propre, c'est votre dossier personnel qui compte, loyers compris.</p>

<h2 id="loyers">La place des loyers dans le dossier</h2>
<p>Les loyers que vous percevez déjà sont pris en compte dans vos revenus, en général pour une partie seulement, afin de tenir compte des périodes sans locataire et des charges. Un bail en cours, des quittances régulières et des avis d'imposition qui montrent ces revenus rendent le dossier plus solide.</p>

<h2 id="fiscalite">Un point de fiscalité à vérifier</h2>
<p>En location nue, les intérêts d'emprunt se déduisent des revenus fonciers lorsque le prêt finance le bien loué lui-même : achat, travaux. Si les fonds servent à autre chose, cette déduction n'est en général pas possible. Le traitement dépend de votre situation et du régime de vos biens : parlez-en à votre expert-comptable avant de choisir le montage.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Nous recensons vos biens, leurs crédits et leurs revenus, puis nous choisissons avec vous celui ou ceux qu'il est le plus pertinent de donner en garantie. Nous présentons ensuite le dossier aux prêteurs qui financent ce type d'opération, partout en France.</p>
''',
  sim="sim_hypo", sim_titre="Estimez les liquidités que vos biens peuvent dégager",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Peut-on donner plusieurs biens en garantie ?","Oui. Selon le montant recherché, le prêteur peut prendre une hypothèque sur un seul bien ou sur plusieurs. Nous cherchons le montage qui engage le moins de biens possible."),
        ("Mes biens doivent-ils être entièrement remboursés ?","Non. Le prêteur tient compte du capital qui reste dû : vous pouvez obtenir la part de la valeur qui n'est pas déjà financée, dans la limite de ce qu'il accepte de prêter."),
        ("Une SCI peut-elle obtenir un prêt hypothécaire ?","Oui, si ses statuts le permettent et si les associés l'ont décidé dans les formes prévues. Les prêteurs examinent alors les comptes de la SCI et, souvent, la situation des associés.")]
),
dict(
  f="guide-pret-hypothecaire-patrimonial.html",
  date="2026-12-07",
  court="Profils patrimoniaux",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Financement patrimonial : le prêt hypothécaire pour les profils patrimoniaux | KAIRN",
       "Cadres, salariés, chefs d'entreprise, professions libérales : comment les profils patrimoniaux financent leurs projets avec un prêt hypothécaire, sans vendre leur immobilier."),
  h1="Profils patrimoniaux : financer vos projets avec votre immobilier",
  chapo="Cadre, salarié, chef d'entreprise ou profession libérale : vous avez de beaux revenus et un patrimoine immobilier solide. Le prêt hypothécaire vous permet de financer un projet en vous appuyant sur ce patrimoine, sans vendre et sans attendre.",
  minutes=7,
  points=[("Votre patrimoine compte","Pas seulement votre dernier bulletin de salaire."),
          ("Des montages sur mesure","Amortissable ou in fine, un ou plusieurs biens."),
          ("Discrétion et rapidité","Un interlocuteur unique, un dossier préparé.")],
  body='''
<h2 id="pour-qui">Pour qui ?</h2>
<p>Nos clients patrimoniaux ont des profils variés : <strong>cadres et salariés</strong>, <strong>chefs d'entreprise</strong>, <strong>professions libérales</strong>, investisseurs dont les biens sont détenus en SCI. Leur point commun : de beaux revenus et un patrimoine immobilier qui a pris de la valeur. Ce patrimoine est un atout que les prêteurs savent valoriser, à condition de le présenter avec méthode.</p>

<h2 id="projets">Les projets que nous finançons</h2>
<ul class="guide-list">
<li><b>Apporter des fonds à son entreprise, pour les chefs d'entreprise.</b> Compte courant d'associé, rachat de parts, développement, sans alourdir le bilan de la société.</li>
<li><b>Acheter un bien sans attendre une vente.</b> Une résidence, un bien d'exception, une opportunité à saisir rapidement.</li>
<li><b>Réorganiser son patrimoine.</b> Regrouper des crédits, racheter des parts de SCI, sortir d'une indivision, préparer une transmission.</li>
<li><b>Disposer d'une réserve de trésorerie.</b> Pour un projet personnel ou familial, une donation, un investissement.</li>
</ul>

<h2 id="formules">Amortissable ou in fine</h2>
<p>Avec un prêt <strong>amortissable</strong>, vous remboursez chaque mois capital et intérêts. Avec un prêt <strong>in fine</strong>, vous ne payez que les intérêts, et le capital est remboursé en une fois à l'échéance, par une vente, un placement arrivé à terme ou une cession. Le choix dépend de vos revenus, de votre stratégie et de votre fiscalité. Voir notre <a href="guide-pret-hypothecaire-in-fine.html">guide du prêt hypothécaire in fine</a>.</p>

<h2 id="dossier">Ce que nous préparons pour les prêteurs</h2>
<p>Un dossier patrimonial se présente différemment d'un dossier classique. Nous mettons en avant :</p>
<ul class="guide-list">
<li><b>La photographie du patrimoine.</b> Les biens, leur valeur, ce qui reste dû, les revenus qu'ils produisent.</li>
<li><b>Les revenus sur plusieurs années.</b> Salaires, dividendes, revenus fonciers, avec les bilans ou liasses fiscales quand c'est utile.</li>
<li><b>La cohérence du projet.</b> Pourquoi ce montant, pourquoi cette durée, comment le prêt sera remboursé.</li>
</ul>

<h2 id="partenaires">Avec vos conseils</h2>
<p>Ces opérations se décident rarement seul. Nous travaillons volontiers avec votre <strong>notaire</strong>, votre <strong>expert-comptable</strong> ou votre <strong>conseiller en gestion de patrimoine</strong>, pour que le financement s'inscrive dans votre stratégie globale.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Peu de prêteurs financent ces dossiers, et leurs critères diffèrent beaucoup. Nous savons lesquels regarder selon la nature de votre patrimoine et de vos revenus. Nous intervenons partout en France, à distance, jusqu'à la signature chez votre notaire.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre patrimoine peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Mes dividendes sont-ils pris en compte comme revenus ?","Oui, en général sur une moyenne de plusieurs années et avec les comptes de la société. Chaque prêteur a sa propre méthode : c'est l'un des points sur lesquels le choix de l'établissement fait une vraie différence."),
        ("Peut-on emprunter à titre personnel pour financer son entreprise ?","Oui. Un prêt hypothécaire personnel peut servir à apporter des fonds à votre société, par exemple en compte courant d'associé. Il faut alors bien mesurer le risque, puisque c'est votre bien personnel qui garantit le prêt."),
        ("Travaillez-vous avec les conseillers en gestion de patrimoine ?","Oui. Nous intervenons souvent aux côtés du CGP, du notaire ou de l'expert-comptable du client, chacun dans son rôle.")]
),
dict(
  f="guide-pret-hypothecaire-in-fine.html",
  date="2026-12-07",
  court="Prêt hypothécaire in fine",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt hypothécaire in fine : fonctionnement, avantages, risques | KAIRN",
       "Ne payer que les intérêts et rembourser le capital à l'échéance : comment fonctionne le prêt hypothécaire in fine, pour qui il est fait, ce qu'il coûte et les précautions à prendre."),
  h1="Prêt hypothécaire in fine : ne rembourser le capital qu'à la fin",
  chapo="Avec un prêt in fine, vous ne payez chaque mois que les intérêts. Le capital est remboursé en une fois, à l'échéance. Une formule utile dans certaines situations, à condition de savoir dès le départ comment vous rembourserez.",
  minutes=5,
  points=[("Des mensualités réduites","Vous ne payez que les intérêts."),
          ("Le capital à l'échéance","Remboursé en une fois, à la fin du prêt."),
          ("Une sortie à prévoir","Vente, placement ou cession, dès le départ.")],
  body='''
<h2 id="principe">Comment ça marche</h2>
<p>Pendant toute la durée du prêt, vous ne remboursez que les <strong>intérêts</strong>, et l'assurance si elle est demandée. Le <strong>capital</strong> reste dû en totalité, et vous le remboursez en une seule fois à l'échéance. La garantie est une hypothèque sur un bien immobilier, parfois complétée par le nantissement d'un placement.</p>

<h2 id="pour-qui">Pour qui ?</h2>
<ul class="guide-list">
<li><b>Les propriétaires qui prévoient une vente.</b> Le prêt fait le pont jusqu'à la vente d'un bien, qui remboursera le capital.</li>
<li><b>Les profils patrimoniaux.</b> Un placement, une cession d'entreprise ou un héritage attendu permettra de rembourser à l'échéance.</li>
<li><b>Les investisseurs.</b> Pour garder une mensualité faible pendant la durée de l'opération.</li>
<li><b>Les seniors.</b> Le prêt avance mutation, une forme de prêt in fine, est remboursé à la vente du bien ou à la succession.</li>
</ul>

<h2 id="cout">Ce qu'il coûte</h2>
<p>Comme le capital ne diminue pas, les intérêts sont calculés chaque mois sur la totalité de la somme empruntée. À taux et durée égaux, un prêt in fine coûte donc <strong>plus cher en intérêts</strong> qu'un prêt amortissable. En contrepartie, la mensualité est beaucoup plus légère. Nous vous présentons toujours les deux chiffres, mensualité et coût total, pour comparer.</p>

<h2 id="sortie">La question clé : comment rembourserez-vous ?</h2>
<p>Un prêteur n'accorde un prêt in fine que si la <strong>source de remboursement</strong> est claire : un bien qui sera vendu, un placement qui arrivera à terme, une opération prévue. C'est aussi la première question que nous vous poserons. Si la vente prévue tarde ou se fait à un prix plus bas, il faut avoir une solution de repli.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Tous les prêteurs ne proposent pas de prêt in fine hypothécaire, et leurs durées et conditions varient. Nous comparons cette formule avec un prêt amortissable et avec les autres solutions, puis nous présentons votre dossier aux établissements qui la pratiquent.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Quelle différence avec un prêt amortissable ?","Avec un prêt amortissable, chaque mensualité rembourse une partie du capital et des intérêts. Avec un prêt in fine, vous ne payez que les intérêts, et le capital est remboursé en une fois à la fin. La mensualité est plus faible, mais le coût total en intérêts est plus élevé."),
        ("Que se passe-t-il si je ne peux pas rembourser le capital à l'échéance ?","Il faut trouver une solution avant l'échéance : vente du bien, refinancement ou accord avec le prêteur. Sinon, le prêteur peut faire valoir son hypothèque. C'est pourquoi la source de remboursement doit être claire dès le départ."),
        ("Le prêt in fine est-il réservé aux investisseurs ?","Non. Il intéresse aussi les propriétaires qui attendent une vente, les profils patrimoniaux et les seniors, sous la forme du prêt avance mutation.")]
),
dict(
  f="guide-cout-hypotheque-frais.html",
  date="2026-12-07",
  court="Coût d'une hypothèque",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Combien coûte une hypothèque ? Frais de notaire, taxes et mainlevée | KAIRN",
       "Frais d'inscription, taxe de publicité foncière, émoluments du notaire, mainlevée : ce que coûte réellement une hypothèque pour un prêt, et comment l'anticiper."),
  h1="Combien coûte une hypothèque ? Frais, taxes et mainlevée",
  chapo="Une hypothèque s'inscrit chez le notaire, et cela a un coût. Ces frais s'ajoutent à ceux du prêt lui-même. Voici d'où ils viennent, à quoi ils correspondent, et ce qui se passe quand le prêt est remboursé.",
  minutes=5,
  points=[("Un acte chez le notaire","L'hypothèque est obligatoirement notariée."),
          ("Des frais proportionnels","Ils dépendent du montant garanti."),
          ("La mainlevée","Seulement si vous remboursez avant le terme.")],
  body='''
<h2 id="pourquoi">Pourquoi une hypothèque coûte quelque chose</h2>
<p>Une hypothèque conventionnelle est constituée par un <strong>acte notarié</strong>, puis inscrite au service de la publicité foncière, pour que tout le monde sache que le bien garantit un prêt. Le notaire est rémunéré pour cet acte, et l'État perçoit des taxes au moment de l'inscription.</p>

<h2 id="composition">De quoi se composent les frais</h2>
<ul class="guide-list">
<li><b>Les émoluments du notaire.</b> Leur montant est fixé par un barème réglementé et dépend du montant garanti.</li>
<li><b>La taxe de publicité foncière.</b> Elle est calculée sur le montant garanti par l'hypothèque.</li>
<li><b>La contribution de sécurité immobilière.</b> Elle rémunère l'inscription au fichier immobilier.</li>
<li><b>Les frais divers.</b> Documents d'urbanisme, état hypothécaire, formalités.</li>
</ul>
<p>Au total, on compte en général <strong>1,5 à 2 % du montant emprunté</strong>. Le chiffre exact figure dans l'offre de prêt et dans le décompte du notaire. Nous l'intégrons dès l'étude, pour que le montant demandé couvre vos besoins et les frais.</p>

<h2 id="caution">Et si on prenait une caution ?</h2>
<p>Pour un crédit immobilier classique, la banque accepte souvent une <strong>caution</strong> d'un organisme spécialisé à la place de l'hypothèque. Pour un prêt hypothécaire, ce n'est en général pas possible : c'est précisément la valeur du bien qui permet d'obtenir le prêt. Voir notre guide <a href="guide-garantie-pret-hypotheque-caution.html">Hypothèque ou caution : quelle garantie pour votre prêt ?</a></p>

<h2 id="mainlevee">La fin de l'hypothèque : la mainlevée</h2>
<p>Si vous remboursez le prêt jusqu'au bout, l'hypothèque s'éteint d'elle-même, <strong>un an après la dernière échéance</strong> prévue. Il n'y a rien à faire ni à payer. En revanche, si vous remboursez avant, par exemple parce que vous vendez le bien, il faut une <strong>mainlevée</strong> : un acte du notaire qui supprime l'inscription, avec de nouveaux frais. Bon à savoir avant de choisir une durée longue si une vente est probable.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Nous chiffrons avec vous le coût complet du financement : intérêts, assurance, frais de dossier, frais de garantie et honoraires. Vous décidez sur un chiffre global, pas sur un taux isolé.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Qui paie les frais d'hypothèque ?","C'est l'emprunteur. Ils sont réglés au notaire au moment de la signature, et peuvent dans certains cas être intégrés au montant emprunté."),
        ("Faut-il payer pour lever l'hypothèque à la fin du prêt ?","Non, si le prêt est remboursé jusqu'au terme : l'hypothèque s'éteint seule un an après la dernière échéance. Une mainlevée payante n'est nécessaire qu'en cas de remboursement anticipé, par exemple lors d'une vente."),
        ("Peut-on vendre un bien hypothéqué ?","Oui. Le notaire rembourse le prêteur sur le prix de vente, puis fait procéder à la mainlevée. Vous recevez le solde.")]
),
dict(
  f="guide-pret-hypothecaire-etapes-delais.html",
  date="2026-12-07",
  court="Étapes et délais",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Prêt hypothécaire : étapes, documents et délais | KAIRN",
       "De la première étude au versement des fonds : les étapes d'un prêt hypothécaire, les documents à préparer, l'estimation du bien, l'offre de prêt et la signature chez le notaire."),
  h1="Prêt hypothécaire : les étapes, de l'étude aux fonds",
  chapo="Un prêt hypothécaire suit un parcours précis, encadré par la loi. Le connaître évite les mauvaises surprises sur les délais. Voici les étapes, les documents à préparer et ce qui fait gagner du temps.",
  minutes=5,
  points=[("Six étapes","De l'étude gratuite au versement des fonds."),
          ("Un délai de réflexion légal","Dix jours avant de pouvoir accepter l'offre, pour un particulier."),
          ("Une signature chez le notaire","Près de chez vous, où que soit le bien.")],
  body='''
<h2 id="etapes">Les six étapes</h2>
<ol class="guide-list">
<li><b>L'étude.</b> Nous faisons le point sur votre projet, votre bien, vos revenus et vos crédits en cours. Nous vous disons si le prêt hypothécaire est la bonne solution, et pour quel montant.</li>
<li><b>L'estimation du bien.</b> Le prêteur fait estimer le bien, sur pièces ou par une visite. C'est cette valeur qui fixe le montant maximum, jusqu'à 70 % environ selon sa situation et sa nature.</li>
<li><b>Le dossier et l'accord.</b> Nous présentons le dossier aux prêteurs adaptés. Après étude, le prêteur donne son accord.</li>
<li><b>L'offre de prêt.</b> Vous la recevez par écrit. Pour un particulier qui donne un logement en garantie, la loi impose un <strong>délai de réflexion de dix jours</strong> : l'offre ne peut pas être acceptée avant le onzième jour.</li>
<li><b>La signature chez le notaire.</b> L'hypothèque est constituée par acte notarié. Vous pouvez signer chez le notaire de votre choix, près de chez vous.</li>
<li><b>Le versement des fonds.</b> Les fonds sont versés après la signature, selon les modalités prévues dans l'offre.</li>
</ol>

<h2 id="documents">Les documents à préparer</h2>
<ul class="guide-list">
<li><b>Votre identité et votre situation.</b> Pièce d'identité, justificatif de domicile, livret de famille ou contrat de mariage ou de Pacs.</li>
<li><b>Vos revenus.</b> Derniers bulletins de salaire ou bilans, deux derniers avis d'imposition, justificatifs des loyers perçus.</li>
<li><b>Le bien.</b> Titre de propriété, dernière taxe foncière, et tout élément utile à son estimation.</li>
<li><b>Vos crédits.</b> Tableaux d'amortissement des prêts en cours.</li>
<li><b>Vos comptes.</b> Derniers relevés bancaires et justificatifs d'épargne.</li>
</ul>

<h2 id="delais">Combien de temps faut-il compter ?</h2>
<p>Entre la première étude et le versement des fonds, il faut en général <strong>plusieurs semaines</strong>. Les étapes qui prennent le plus de temps sont l'estimation du bien, l'étude par le prêteur, le délai de réflexion légal et la prise de rendez-vous chez le notaire. Un dossier complet dès le départ est le meilleur moyen de gagner du temps.</p>

<h2 id="distance">Partout en France, à distance</h2>
<p>Tout se fait par téléphone, par mail et en visio. Vous n'avez pas besoin de venir à Lorient : seule la signature se fait physiquement, chez un notaire proche de chez vous.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Nous préparons le dossier, choisissons les prêteurs, suivons chaque étape et coordonnons le notaire. Vous avez un seul interlocuteur du début à la fin.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Peut-on accepter l'offre de prêt tout de suite ?","Non, quand un particulier emprunte en donnant un logement en garantie. La loi impose un délai de réflexion : l'offre ne peut être acceptée qu'à partir du onzième jour après sa réception."),
        ("Faut-il venir à Lorient ?","Non. Nous accompagnons des propriétaires de toute la France à distance. La signature se fait chez un notaire proche de chez vous."),
        ("Qui estime le bien ?","Le prêteur, sur pièces ou par un expert qui visite le bien. Une estimation récente d'une agence ou d'un notaire peut aider à préparer le dossier, mais c'est l'évaluation du prêteur qui compte.")]
),
dict(
  f="guide-financer-soulte.html",
  date="2026-12-22",
  court="Financer une soulte",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Financer une soulte : divorce, succession, indivision | KAIRN",
       "Racheter la part d'un ex-conjoint ou d'un cohéritier : comment financer une soulte, avec un prêt immobilier ou un prêt hypothécaire, et les étapes chez le notaire."),
  h1="Financer une soulte pour garder le bien",
  chapo="Après un divorce, une séparation ou une succession, garder le logement suppose souvent de racheter la part de l'autre. Cette somme, la soulte, se finance. Voici comment.",
  minutes=5,
  points=[("Une part à racheter","Calculée sur la valeur du bien."),
          ("Deux voies","Prêt immobilier ou prêt hypothécaire."),
          ("Le notaire","Il établit l'acte de partage.")],
  body='''
<h2 id="definition">La soulte, c'est quoi ?</h2>
<p>La soulte est la somme versée à un copropriétaire pour lui racheter sa part d'un bien. On la rencontre surtout dans trois cas : un <strong>divorce ou une séparation</strong>, une <strong>succession</strong> entre héritiers, et la sortie d'une <strong>indivision</strong>. Elle se calcule à partir de la valeur du bien, moins le capital restant dû des prêts en cours, au prorata de la part rachetée.</p>

<h2 id="pret-immo">Avec un prêt immobilier classique</h2>
<p>Si vos revenus permettent de reprendre seul le prêt en cours et d'emprunter la soulte, un rachat de soulte se finance comme un achat : la banque regarde votre taux d'endettement et votre reste à vivre. Le prêt en cours peut être repris ou racheté dans le nouveau prêt.</p>

<h2 id="pret-hypo">Avec un prêt hypothécaire</h2>
<p>Quand les revenus seuls ne suffisent pas, ou qu'une partie de la soulte doit être payée vite, le <a href="pret-hypothecaire.html">prêt hypothécaire</a> s'appuie sur la valeur du bien lui-même, ou d'un autre bien que vous possédez. C'est fréquent en succession, quand un héritier veut garder la maison de famille sans pouvoir tout financer par ses revenus.</p>

<h2 id="etapes">Les étapes</h2>
<ol class="guide-list">
<li>Faire estimer le bien et calculer la soulte avec le notaire.</li>
<li>Monter le financement : étude, dossier, accord de la banque.</li>
<li>Signer l'acte de partage ou de licitation chez le notaire, qui verse la soulte.</li>
</ol>
<p>Les frais de partage (droit de partage et émoluments du notaire) s'ajoutent : ils sont souvent plus faibles que des frais d'achat classiques. Votre notaire les chiffre.</p>

<h2 id="kairn">Notre rôle</h2>
<p>Nous chiffrons les deux voies, prêt immobilier et prêt hypothécaire, et présentons le dossier aux banques et aux établissements spécialisés qui acceptent ces montages. Nous travaillons avec le notaire chargé du partage pour tenir les délais. Voir aussi <a href="guide-pret-hypothecaire-succession.html">refinancer un bien reçu en succession</a>.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que le bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("La banque peut-elle refuser de me laisser reprendre le prêt seul ?","Oui : elle vérifie que vous pouvez assumer seul les mensualités. Si ce n'est pas le cas, un nouveau prêt, éventuellement hypothécaire, peut racheter l'ancien et financer la soulte."),
        ("Peut-on financer une soulte sans revenus élevés ?","La valeur du bien compte beaucoup dans un prêt hypothécaire, mais la banque vérifie toujours que la mensualité reste supportable. Nous vous le disons dès l'étude."),
        ("Qui calcule la soulte ?","Les copropriétaires, en général avec le notaire, à partir de la valeur du bien et des prêts restant dus.")]
),
dict(
  f="guide-refinancer-compte-courant-associe.html",
  date="2026-12-22",
  court="Refinancer un compte courant d'associé",
  tag="Prêt hypothécaire",
  auteur=AUTEUR_BRENDAN,
  seo=("Rembourser un compte courant d'associé grâce à un prêt | KAIRN",
       "SCI ou société d'exploitation : comment récupérer l'argent laissé en compte courant d'associé grâce à un prêt adossé aux biens, et ce qu'il faut préparer."),
  h1="Récupérer un compte courant d'associé grâce à un prêt",
  chapo="Beaucoup d'associés ont financé leur SCI ou leur société avec leurs propres fonds, inscrits en compte courant. Un prêt adossé aux biens de la société permet de récupérer cet argent sans vendre.",
  minutes=5,
  points=[("De l'argent bloqué","Prêté par l'associé à sa société."),
          ("Un prêt à la société","Garanti par ses biens immobiliers."),
          ("Sans vendre","Le patrimoine reste en place.")],
  body='''
<h2 id="principe">Le principe</h2>
<p>Le compte courant d'associé, c'est l'argent qu'un associé a prêté à sa société : apport pour acheter un bien, travaux, trésorerie. Avec les années, ces sommes peuvent devenir importantes. La société peut emprunter auprès d'une banque, en garantissant le prêt par ses biens, pour <strong>rembourser l'associé</strong>.</p>

<h2 id="quand">Quand c'est utile</h2>
<ul class="guide-list">
<li>Financer un nouveau projet personnel ou professionnel sans vendre un bien de la SCI.</li>
<li>Préparer une transmission ou une sortie d'associé.</li>
<li>Rééquilibrer un patrimoine trop concentré dans une société.</li>
</ul>

<h2 id="dossier">Ce que la banque regarde</h2>
<ul class="guide-list">
<li>La valeur des biens de la société et les prêts encore en cours.</li>
<li>Les loyers perçus et la capacité de la société à rembourser.</li>
<li>Les derniers bilans, les statuts et le montant inscrit en compte courant.</li>
<li>La situation des associés, souvent appelés en caution.</li>
</ul>

<h2 id="cas">Un exemple</h2>
<p>Nous avons refinancé environ 700 000 € de compte courant d'associé sur 20 ans pour une SCI. Le détail est dans nos <a href="cas-clients-pret-hypothecaire.html">cas clients</a>.</p>

<h2 id="conseil">À vérifier avec votre expert-comptable</h2>
<p>Le remboursement d'un compte courant n'est pas un revenu imposable pour l'associé, mais le montage doit rester cohérent avec la trésorerie et la fiscalité de la société. Votre expert-comptable valide les chiffres avant la demande de prêt.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que les biens peuvent financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Une SCI à l'impôt sur le revenu peut-elle emprunter pour rembourser un associé ?","Oui, qu'elle soit à l'impôt sur le revenu ou à l'impôt sur les sociétés. La banque regarde surtout la valeur des biens, les loyers et la solidité des associés."),
        ("Quel montant peut-on obtenir ?","Il dépend de la valeur des biens, des prêts en cours et des loyers. En prêt hypothécaire, on retient souvent jusqu'à 70 % de la valeur, selon le bien et sa situation."),
        ("Faut-il que tous les associés soient d'accord ?","Oui : l'emprunt et la garantie engagent la société, il faut en général une décision des associés selon les statuts.")]
),
dict(
  f="guide-financer-travaux-senior.html",
  date="2026-12-22",
  court="Financer des travaux après 65 ans",
  tag="Prêt viager hypothécaire",
  seo=("Financer des travaux après 65 ans : quelles solutions ? | KAIRN",
       "Adapter son logement, rénover, améliorer son DPE après 65 ans : prêt classique, prêt hypothécaire, prêt viager hypothécaire et aides, les solutions pour financer des travaux à la retraite."),
  h1="Financer des travaux après 65 ans",
  chapo="Adapter sa maison, la rénover ou améliorer sa performance énergétique : à la retraite, les banques prêtent moins facilement. Plusieurs solutions existent pourtant, y compris sans mensualité.",
  minutes=5,
  points=[("Les aides d'abord","Adaptation et rénovation énergétique."),
          ("Un prêt adapté","Classique, hypothécaire ou viager."),
          ("Rester chez soi","Sans vendre son logement.")],
  body='''
<h2 id="aides">Commencer par les aides</h2>
<p>Pour adapter le logement à l'âge (douche de plain-pied, monte-escalier, accessibilité) ou améliorer sa performance énergétique, des aides publiques existent selon vos revenus. Renseignez-vous auprès de France Rénov' et de votre caisse de retraite avant de chiffrer le reste à financer.</p>

<h2 id="classique">Le prêt travaux classique</h2>
<p>Possible si vos revenus de retraite permettent la mensualité. La limite est souvent l'assurance emprunteur, plus chère ou plus difficile à obtenir avec l'âge : une délégation d'assurance aide parfois.</p>

<h2 id="hypothecaire">Le prêt hypothécaire</h2>
<p>Le logement sert de garantie, ce qui rassure la banque. La mensualité reste à payer, mais l'âge pèse moins dans la décision. Voir notre <a href="guide-pret-hypothecaire-retraite.html">guide du prêt hypothécaire à la retraite</a>.</p>

<h2 id="viager">Le prêt viager hypothécaire</h2>
<p>Aucune mensualité : le prêt et ses intérêts sont remboursés à la vente du bien ou à la succession, et la dette ne peut jamais dépasser la valeur du bien. C'est la solution quand les revenus ne permettent pas de mensualité. Voir le <a href="pret-viager-hypothecaire.html">prêt viager hypothécaire</a>.</p>

<h2 id="choisir">Comment choisir</h2>
<div class="table-scroll"><table class="compare">
<thead><tr><th scope="col">Solution</th><th scope="col">Mensualité</th><th scope="col">Pour qui</th></tr></thead>
<tbody>
<tr><th scope="row">Prêt travaux</th><td data-label="Mensualité">Oui</td><td data-label="Pour qui">Revenus suffisants, assurance possible</td></tr>
<tr><th scope="row">Prêt hypothécaire</th><td data-label="Mensualité">Oui</td><td data-label="Pour qui">Propriétaire, revenus suffisants, âge ou santé qui gênent l'assurance</td></tr>
<tr><th scope="row">Prêt viager hypothécaire</th><td data-label="Mensualité">Non</td><td data-label="Pour qui">Propriétaire âgé, revenus modestes</td></tr>
</tbody></table></div>
<p>Pensez aussi à vos héritiers : un prêt viager hypothécaire réduit ce qu'ils recevront. Parlez-en avec eux et avec votre notaire.</p>
''',
  sim=None, sim_titre="",
  lien=("pret-viager-hypothecaire.html","Notre service prêt viager hypothécaire"),
  faqs=[("Une banque peut-elle refuser un prêt à cause de l'âge ?","Elle ne peut pas refuser à cause de l'âge seul, mais elle tient compte de la durée, des revenus et de l'assurance. La garantie sur le logement aide souvent."),
        ("Jusqu'à quel âge peut-on emprunter ?","Il n'y a pas d'âge limite légal. En pratique, les banques regardent l'âge en fin de prêt et l'assurance ; le prêt viager hypothécaire, lui, s'adresse justement aux propriétaires âgés."),
        ("Les travaux peuvent-ils être financés en plusieurs fois ?","Oui, selon le prêt : les fonds peuvent être débloqués sur présentation des factures.")]
),
]

import re as _re_h
for _g in GUIDES_HYPO:
    for _k in ("seo","h1","court","chapo"):
        if isinstance(_g[_k], tuple):
            _g[_k] = tuple(_re_h.sub(r" ([:?!])", " \\1", s) for s in _g[_k])
        else:
            _g[_k] = _re_h.sub(r" ([:?!])", " \\1", _g[_k])
