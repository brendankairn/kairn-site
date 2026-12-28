# Guides ajoutés le 2 décembre 2026 : prêt hypothécaire (retraités, liquidités et projets) et marchands de biens.
# Mêmes règles que guides.py : faits vérifiables, aucun taux ni chiffre de marché inventé.
# Le seul chiffre commercial (apport à partir de 20 % pour les marchands de biens expérimentés) vient de Brendan (02/12/2026).

GUIDES_DEC = [
dict(
  f="guide-pret-hypothecaire-retraite.html",
  date="2026-12-02",
  court="Prêt hypothécaire à la retraite",
  tag="Prêt hypothécaire",
  seo=("Prêt hypothécaire à la retraite : conditions et solutions | KAIRN",
       "Emprunter à la retraite grâce à votre bien immobilier : âge, durée, assurance, prêt amortissable, in fine ou viager hypothécaire. Le guide KAIRN, courtier spécialiste du prêt hypothécaire."),
  h1="Prêt hypothécaire à la retraite : emprunter grâce à votre bien",
  chapo="Vous êtes à la retraite, propriétaire, et votre banque vous dit que vous êtes « trop âgé » pour emprunter ? Ce n'est souvent pas une question d'âge, mais de montage. Votre bien immobilier peut changer la réponse.",
  minutes=6,
  points=[("Vos revenus sont stables","Une pension régulière rassure les prêteurs."),
          ("Votre bien sert de garantie","Il compte autant que l'âge dans la décision."),
          ("Trois formules","Avec mensualités, intérêts seuls, ou sans mensualité.")],
  body='''
<h2 id="pourquoi">Pourquoi les banques hésitent après 65 ou 70 ans</h2>
<p>Pour un prêt classique, la banque regarde deux choses que l'âge complique : <strong>l'âge en fin de prêt</strong>, avec une limite qui varie selon les établissements, et <strong>l'assurance décès</strong>, qui devient plus chère et parfois plus difficile à obtenir avec les années.</p>
<p>Pourtant, un retraité propriétaire a souvent un profil solide : des revenus réguliers, peu ou plus de crédit immobilier, et un patrimoine. Le prêt hypothécaire permet de mettre ce patrimoine en avant. La garantie sur le bien rassure le prêteur, et certains établissements adaptent alors leurs exigences sur la durée ou l'assurance.</p>

<h2 id="usages">Ce que financent nos clients retraités</h2>
<ul class="guide-list">
<li><b>Aider un enfant ou un petit-enfant.</b> Un apport pour son premier achat, une donation, un coup de pouce pour son entreprise.</li>
<li><b>Adapter ou rénover le logement.</b> Travaux d'accessibilité, rénovation énergétique, toiture.</li>
<li><b>Acheter un autre bien.</b> Un logement plus petit ou plus proche de la famille, avant d'avoir vendu l'actuel, ou un bien à louer.</li>
<li><b>Rembourser des crédits en cours.</b> Pour alléger le budget mensuel une fois les revenus de la retraite connus.</li>
<li><b>Compléter ses revenus.</b> Disposer d'une réserve de trésorerie pour les années à venir.</li>
</ul>

<h2 id="formules">Trois formules, selon votre budget</h2>
<p><strong>Le prêt hypothécaire amortissable.</strong> Vous remboursez chaque mois capital et intérêts, comme un crédit classique. C'est en général la formule la moins chère au total, si vos revenus le permettent.</p>
<p><strong>Le prêt hypothécaire in fine, ou prêt avance mutation.</strong> Vous ne payez que les intérêts, ou rien selon les formules, et le capital est remboursé à la vente du bien. Utile quand une vente est prévue, ou pour garder une mensualité très légère.</p>
<p><strong>Le prêt viager hypothécaire.</strong> Aucune mensualité : le prêt est remboursé à la vente ou à la succession, et la dette ne peut jamais dépasser la valeur du bien. Voir notre <a href="guide-pret-viager-hypothecaire.html">guide du prêt viager hypothécaire</a>.</p>

<h2 id="montant">Combien pouvez-vous obtenir ?</h2>
<p>Le prêteur fait estimer le bien et ne prête qu'une partie de sa valeur, pour garder une marge de sécurité. Le montant dépend ensuite de la formule choisie : avec des mensualités, vos revenus fixent la limite ; sans mensualité, c'est surtout la valeur du bien et votre âge qui comptent.</p>

<h2 id="famille">En parler en famille</h2>
<p>Une hypothèque engage le bien que vous transmettrez. Nous conseillons toujours d'en parler avec vos enfants et avec votre notaire avant de signer, surtout pour un prêt in fine ou viager. C'est aussi pour cela que nous comparons systématiquement ces solutions avec les autres options : vente, donation, vente de la nue-propriété.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Peu de banques font ce type de prêt, et chacune a ses propres limites d'âge et de durée. Nous savons lesquelles regarder selon votre âge, votre bien et votre projet. L'étude est gratuite, et nous vous disons aussi quand le prêt hypothécaire n'est pas la bonne solution.</p>
''',
  sim="sim_hypo", sim_titre="Estimez ce que votre bien peut financer",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Y a-t-il un âge maximum pour un prêt hypothécaire ?","Il n'y a pas de limite fixée par la loi. Chaque établissement fixe ses propres règles, notamment sur l'âge en fin de prêt. C'est pour cela qu'il est utile de comparer plusieurs prêteurs."),
        ("L'assurance décès est-elle obligatoire ?","La loi ne l'impose pas, mais la plupart des prêteurs la demandent pour un prêt avec mensualités. Avec l'âge, elle coûte plus cher. Le prêt viager hypothécaire, lui, n'en demande pas, puisqu'il est remboursé au décès."),
        ("Mes enfants devront-ils rembourser ?","Le prêt est remboursé par la vente du bien ou par la succession. Pour un prêt viager hypothécaire, la dette ne peut jamais dépasser la valeur du bien. Pour un prêt classique, ce qui reste dû fait partie de la succession.")]
),
dict(
  f="guide-pret-hypothecaire-liquidites.html",
  date="2026-12-02",
  court="Liquidités grâce à son bien",
  tag="Prêt hypothécaire",
  seo=("Prêt hypothécaire : obtenir des liquidités grâce à son bien | KAIRN",
       "Trésorerie, achat immobilier sans apport, travaux, dettes, rachat de soulte : comment un prêt hypothécaire transforme votre patrimoine en liquidités. Le guide KAIRN, courtier spécialiste."),
  h1="Prêt hypothécaire : transformer votre patrimoine en liquidités",
  chapo="Vous êtes propriétaire d'un bien qui a de la valeur, mais votre argent est « immobilisé » dedans. Le prêt hypothécaire permet de le mobiliser sans vendre : pour investir, acheter, faire des travaux ou remettre vos finances à plat.",
  minutes=7,
  points=[("Sans vendre","Vous gardez votre bien, il sert seulement de garantie."),
          ("Un usage libre ou affecté","Trésorerie, projet immobilier, dettes, famille."),
          ("Selon la valeur du bien","Le montant dépend d'abord de votre patrimoine.")],
  body='''
<h2 id="principe">Le principe : votre bien comme garantie</h2>
<p>Un bien immobilier sans crédit, ou presque remboursé, représente une valeur importante, mais qui ne produit pas de trésorerie. Avec un prêt hypothécaire, vous empruntez en donnant ce bien en garantie au prêteur. Vous en restez propriétaire, vous continuez à l'habiter ou à le louer.</p>
<p>Pour le prêteur, la garantie compte autant que vos revenus. C'est ce qui rend possibles des projets qu'un crédit classique ne finance pas.</p>

<h2 id="liquidites">Obtenir de la trésorerie</h2>
<p>C'est l'usage le plus simple : disposer d'une somme pour un projet personnel, une dépense importante, une réserve de sécurité, ou un apport en compte courant dans votre société. Selon les prêteurs, l'utilisation des fonds peut être libre ou devoir être justifiée.</p>

<h2 id="immobilier">Financer un nouveau projet immobilier</h2>
<ul class="guide-list">
<li><b>Acheter sans apport.</b> Votre résidence principale ou un bien déjà détenu sert de garantie pour financer l'achat d'un bien locatif ou d'une résidence secondaire.</li>
<li><b>Acheter avant d'avoir vendu.</b> Le prêt hypothécaire peut remplacer un prêt relais quand la banque refuse, ou quand la vente prendra du temps.</li>
<li><b>Financer des travaux.</b> Rénovation, agrandissement, division d'un bien pour le louer.</li>
<li><b>Racheter une soulte.</b> Après une séparation ou une succession, pour garder le bien en rachetant la part de l'autre.</li>
</ul>

<h2 id="dettes">Rembourser des dettes : quand c'est utile, et quand ça ne l'est pas</h2>
<p>Le regroupement de crédits avec garantie hypothécaire rassemble crédit immobilier, crédits à la consommation, découverts et parfois dettes fiscales en un seul prêt, sur une durée plus longue. La mensualité baisse, et le budget redevient lisible.</p>
<p>C'est utile quand les mensualités sont devenues trop lourdes par rapport aux revenus, ou quand plusieurs crédits coûteux s'additionnent. Ce l'est moins si les dépenses du foyer dépassent durablement ses revenus : allonger la durée coûte plus cher au total, et ne règle pas la cause. Nous vous le disons franchement quand c'est le cas.</p>

<h2 id="banque">Ce que regarde le prêteur</h2>
<ol class="guide-steps">
<li><b>La valeur du bien.</b> Elle est estimée, puis le prêteur ne prête qu'une partie de cette valeur, déduction faite des crédits déjà garantis dessus.</li>
<li><b>Votre capacité de remboursement.</b> Pour un prêt avec mensualités, vos revenus et vos charges restent étudiés.</li>
<li><b>Le projet.</b> L'usage des fonds, et pour un investissement, sa cohérence.</li>
<li><b>Votre patrimoine.</b> Plus vos biens ont de valeur et moins il reste à rembourser dessus, plus le montant mobilisable est important.</li>
</ol>

<h2 id="formules">Avec ou sans mensualités</h2>
<p>Le prêt peut être <strong>amortissable</strong>, avec des mensualités qui remboursent capital et intérêts, ou <strong>in fine</strong> : vous payez les intérêts, et le capital est remboursé en une fois, souvent à la vente d'un bien. Le prêt in fine convient quand une vente ou une rentrée d'argent est prévue.</p>

<h2 id="couts">Les coûts à prévoir</h2>
<p>En plus des intérêts : l'acte notarié d'hypothèque, la taxe de publicité foncière, la contribution de sécurité immobilière, l'estimation du bien, et parfois des frais de dossier. Nous les chiffrons avant toute signature, pour que vous compariez le coût total.</p>
''',
  sim="sim_hypo", sim_titre="Simulez votre prêt hypothécaire",
  lien=("pret-hypothecaire.html","Notre service prêt hypothécaire"),
  faqs=[("Peut-on obtenir un prêt hypothécaire sans justifier l'utilisation des fonds ?","Certains prêteurs l'acceptent, d'autres demandent de justifier l'usage, surtout pour un investissement ou un remboursement de dettes. Nous orientons votre dossier vers les établissements adaptés à votre projet."),
        ("Peut-on hypothéquer un bien pour en acheter un autre ?","Oui. C'est un usage fréquent : la garantie porte sur le bien que vous possédez déjà, et l'argent finance tout ou partie du nouvel achat."),
        ("Un bien déjà sous crédit peut-il servir de garantie ?","Oui, si sa valeur dépasse suffisamment ce qui reste dû. Le prêteur tient compte des garanties déjà inscrites sur le bien.")]
),
dict(
  f="guide-pret-marchand-de-biens.html",
  date="2026-12-02",
  court="Financement marchand de biens",
  tag="Prêt professionnel",
  seo=("Prêt marchand de biens : financer vos opérations | KAIRN",
       "Financement des opérations de marchand de biens : crédit in fine, apport à partir de 20 % pour les profils expérimentés, ce que regardent les banques, dossier à préparer. Le guide KAIRN."),
  h1="Marchand de biens : financer vos opérations immobilières",
  chapo="Achat, travaux, division, revente : une opération de marchand de biens se gagne souvent à l'achat, et donc au financement. Voici comment les banques regardent ces dossiers, et comment présenter le vôtre pour obtenir une réponse rapide.",
  minutes=7,
  points=[("Apport dès 20 %","Pour les marchands de biens qui ont déjà réalisé des opérations."),
          ("En nom propre ou en société","Votre expérience compte, quelle que soit la structure."),
          ("Crédit in fine","Le capital est remboursé à la revente.")],
  body='''
<h2 id="principe">Comment se finance une opération</h2>
<p>Un marchand de biens achète un bien pour le revendre, souvent après des travaux, une division ou un changement d'usage. Le financement est donc pensé pour une <strong>durée courte</strong> : le crédit, souvent in fine, couvre l'achat et parfois les travaux, et le capital est remboursé à la vente des lots.</p>
<p>Les intérêts sont payés pendant l'opération, ou différés selon les montages. La garantie porte en général sur le bien acheté.</p>

<h2 id="experience">L'expérience fait la différence</h2>
<p>Pour une banque, le premier critère est votre <strong>historique d'opérations</strong>. Avoir déjà acheté, rénové et revendu, en nom propre comme en société, montre que vous savez tenir un prix de revient, un délai et une sortie.</p>
<p>Pour les marchands de biens qui ont déjà réalisé des opérations, nous avons accès à une solution de financement <strong>à partir de 20 % d'apport</strong>. Pour un premier projet, c'est possible aussi, mais l'apport demandé est en général plus élevé et le dossier doit être particulièrement solide.</p>

<h2 id="banque">Ce que regarde la banque</h2>
<ol class="guide-steps">
<li><b>Le prix de revient.</b> Prix d'achat, frais d'acquisition, travaux chiffrés sur devis, frais financiers, commercialisation.</li>
<li><b>La marge prévisionnelle.</b> L'écart entre prix de revient et prix de revente, et ce qui reste si la revente se fait moins cher ou plus tard que prévu.</li>
<li><b>La sortie.</b> Des prix de revente réalistes, appuyés sur des ventes comparables dans le quartier, et un calendrier crédible.</li>
<li><b>L'apport et les porteurs.</b> Le montant engagé, qui sont les associés, et leur patrimoine personnel.</li>
<li><b>Les garanties.</b> Hypothèque sur le bien acheté, et caution des dirigeants selon les cas.</li>
</ol>

<h2 id="dossier">Le dossier que nous préparons avec vous</h2>
<p>Un banquier lit vite. Nous lui présentons d'abord une <strong>fiche de synthèse d'une page</strong> : l'opération, les chiffres clés, la marge, l'apport et la sortie. Puis le détail : l'organigramme de vos sociétés et des associés, vos opérations passées, le plan de financement, les devis et les références de prix.</p>
<p>Un dossier clair et complet, c'est une réponse plus rapide, et un meilleur poids pour négocier le taux, les frais et les garanties.</p>

<h2 id="structure">Nom propre ou société ?</h2>
<p>Les deux se financent. La société, souvent une SAS ou une SARL au régime de marchand de biens, est la plus fréquente pour une activité régulière. Les droits d'enregistrement peuvent être réduits si vous vous engagez à revendre dans les cinq ans (article 1115 du Code général des impôts). La fiscalité de l'opération, notamment la TVA, se prépare avec votre expert-comptable avant l'achat.</p>

<h2 id="notre-role">Notre rôle</h2>
<p>Nous travaillons avec des banques régionales, des banques privées et des financeurs spécialisés qui connaissent l'activité de marchand de biens. Nous mettons votre opération en concurrence, et nous suivons le dossier jusqu'au déblocage des fonds, pour que vous puissiez signer l'achat dans les délais du compromis.</p>
<p>Pour vous former et échanger avec d'autres marchands de biens, nous recommandons <a href="https://lebonflip.com">LeBonFlip</a>, notre partenaire : une communauté, des outils gratuits comme un simulateur de marge, et un club pour avancer entouré.</p>
''',
  sim="sim_pro", sim_titre="Simulez le financement de votre opération",
  lien=("pret-professionnel.html","Notre service prêt professionnel"),
  faqs=[("Quel apport faut-il pour financer une opération de marchand de biens ?","Il dépend de votre expérience et de l'opération. Pour les marchands de biens qui ont déjà réalisé des opérations, en nom propre ou en société, nous avons une solution à partir de 20 % d'apport."),
        ("Peut-on financer une première opération ?","Oui, mais c'est plus exigeant : apport plus élevé, travaux chiffrés précisément et sortie bien documentée. Nous vous disons franchement si le dossier est prêt à être présenté."),
        ("Les travaux peuvent-ils être financés ?","Souvent oui, dans le même crédit que l'achat, sur la base de devis. Les fonds des travaux sont alors débloqués au fur et à mesure de leur avancement.")]
),
]
