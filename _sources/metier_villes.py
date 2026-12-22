# ---------- REGROUPEMENT DE CRÉDITS ET PRÊT PROFESSIONNEL PAR VILLE (20/12/2026) ----------
# Une page par métier et par ville où KAIRN est déjà présent dans Google.
# Contenu propre à chaque ville, aucun chiffre de marché ni taux inventé.
# Exécuté avant pages.py et locales.py : les listes servent aussi aux liens internes.

RAC_VILLES = [
 dict(f="regroupement-credits-lorient.html", ville="Lorient", zone="Lorient et son agglomération", local="courtier-lorient.html",
  seo=("Regroupement de crédits à Lorient · Courtier KAIRN",
       "Regroupement de crédits à Lorient, Lanester, Ploemeur, Hennebont : une seule mensualité, avec ou sans garantie. Courtier lorientais, étude gratuite et réponse sous 24 h."),
  lead="Plusieurs crédits, des mensualités qui pèsent sur le budget ? Notre agence est à Lorient : nous faisons le point avec vous, sur place ou à distance, et nous présentons votre dossier aux établissements spécialisés.",
  h="Un regroupement suivi par une agence lorientaise",
  p="<p>À Lorient, Lanester, Ploemeur ou Hennebont, beaucoup de ménages cumulent un prêt immobilier, un crédit auto et parfois un crédit renouvelable. Chaque prêt pris séparément semblait raisonnable. Ensemble, ils laissent peu de marge à la fin du mois.</p><p>Nous commençons par un <strong>bilan complet de vos crédits</strong>, puis nous chiffrons plusieurs scénarios côte à côte : mensualité, durée, coût total, frais. Vous venez à l'agence, au 8 mail Jeanne Villepreux-Power, ou tout se fait par téléphone et dans votre espace client sécurisé.</p><p>Et quand l'opération ne vaut pas le coup, nous vous le disons franchement.</p>",
  cas=[("Propriétaire avec un prêt immobilier","Regrouper l'immobilier et les crédits à la consommation, souvent avec garantie."),("Locataire","Regroupement sans garantie, sur les crédits à la consommation."),("Séparation","Reprendre seul les crédits du couple, ou racheter la part de l'autre."),("Un projet à ajouter","Travaux, véhicule, imprévu, financés dans la même mensualité.")],
  faq_local=[("Peut-on vous rencontrer à Lorient ?","Oui, à notre agence du 8 mail Jeanne Villepreux-Power, près de la gare de Lorient, sur rendez-vous. Beaucoup de clients préfèrent pourtant tout faire à distance : le dossier se constitue en ligne et la signature se fait par voie électronique ou chez un notaire du secteur."),
             ("Je suis propriétaire à Lanester ou Ploemeur, faut-il une hypothèque ?","Pas forcément. Si un prêt immobilier est en cours ou si le montant est important, une garantie sur le bien permet souvent une durée plus longue et de meilleures conditions. Nous chiffrons les deux formules, avec et sans garantie.")],
  communes="Lorient, Lanester, Ploemeur, Larmor-Plage, Quéven, Hennebont, Inzinzac-Lochrist, Caudan, Guidel, Kervignac, Riantec, Port-Louis, Pont-Scorff, Plouay."),
 dict(f="regroupement-credits-vannes.html", ville="Vannes", zone="Vannes et le golfe du Morbihan", local="courtier-vannes.html",
  seo=("Regroupement de crédits à Vannes · Courtier KAIRN",
       "Regroupement de crédits à Vannes, Séné, Saint-Avé et autour du golfe : une seule mensualité, avec ou sans garantie sur votre bien. Étude gratuite, réponse sous 24 h."),
  lead="À Vannes et autour du golfe, le logement pèse lourd dans le budget. Quand d'autres crédits s'y ajoutent, un regroupement bien construit redonne de la marge chaque mois.",
  h="Quand le logement et les autres crédits s'additionnent",
  p="<p>Autour du golfe du Morbihan, beaucoup de propriétaires ont emprunté sur une longue durée pour acheter leur résidence principale. Un crédit auto, un prêt travaux ou un crédit renouvelable viennent ensuite s'ajouter, et le budget se tend.</p><p>Le regroupement de crédits rassemble ces prêts en <strong>un seul crédit</strong>, avec une seule mensualité adaptée à vos revenus. Pour un propriétaire, la valeur du bien permet souvent d'obtenir une durée plus longue et de meilleures conditions qu'un regroupement sans garantie.</p><p>Nous étudions votre situation, nous vous montrons le coût total de chaque scénario, et nous présentons le dossier aux établissements qui correspondent à votre profil.</p>",
  cas=[("Propriétaire autour du golfe","Regroupement avec garantie sur la résidence principale."),("Résidence secondaire","Intégrer le prêt d'un second bien au regroupement."),("Départ à la retraite","Adapter les mensualités à la baisse de revenus."),("Trésorerie","Ajouter un projet au regroupement : travaux, aide à un enfant.")],
  faq_local=[("Avez-vous une agence à Vannes ?","Non, notre agence est à Lorient, à moins d'une heure. Nos clients vannetais nous rencontrent à l'agence, en visio ou par téléphone, et déposent leurs documents dans un espace client sécurisé. La signature se fait en ligne ou chez un notaire de Vannes."),
             ("Je possède aussi une résidence secondaire, peut-on l'inclure ?","Oui. Le prêt d'une résidence secondaire peut être repris dans le regroupement, et ce bien peut aussi servir de garantie. Nous regardons quel bien apporter en garantie pour obtenir les meilleures conditions.")],
  communes="Vannes, Séné, Saint-Avé, Theix-Noyalo, Arradon, Ploeren, Plescop, Elven, Surzur, Sarzeau, Arzon, Baden, Le Bono, Grand-Champ, Questembert."),
 dict(f="regroupement-credits-auray.html", ville="Auray", zone="Auray, Carnac et la baie de Quiberon", local="courtier-auray-carnac-quiberon.html",
  seo=("Regroupement de crédits à Auray, Carnac, Quiberon · KAIRN",
       "Regroupement de crédits à Auray, Carnac, Quiberon, Pluvigner et la ria d'Étel : une seule mensualité, avec ou sans garantie. Courtier basé à Lorient, étude gratuite."),
  lead="Résidence principale à Auray, maison de famille à Carnac, revenus qui suivent la saison à Quiberon : sur la côte, chaque regroupement de crédits demande un montage sur mesure.",
  h="Des budgets qui suivent le rythme de la côte",
  p="<p>Entre Auray, Carnac, La Trinité-sur-Mer et Quiberon, une partie de l'activité vit au rythme de la saison touristique. Quand les revenus varient d'un mois à l'autre, des mensualités fixes et nombreuses deviennent vite difficiles à tenir.</p><p>Le regroupement de crédits remplace ces prêts par <strong>une seule mensualité</strong>, calculée sur vos revenus annuels. Pour les propriétaires, une garantie sur le bien permet souvent d'allonger la durée et d'obtenir de meilleures conditions.</p><p>Nous vous présentons plusieurs scénarios chiffrés, avec la mensualité et le coût total, avant de solliciter les établissements.</p>",
  cas=[("Activité saisonnière","Une mensualité calculée sur les revenus de l'année."),("Maison de famille","Garder le bien en regroupant les crédits qui pèsent."),("Prêt immobilier et consommation","Tout réunir en un seul crédit."),("Retraite sur la côte","Alléger le budget au moment du départ en retraite.")],
  faq_local=[("Mes revenus varient selon la saison, est-ce un frein ?","Non, si le dossier est bien présenté. Nous montrons aux établissements vos revenus sur une année complète, avec les justificatifs adaptés, pour que la mensualité soit calculée sur une base réaliste."),
             ("Faut-il se déplacer à Lorient ?","Non. Notre agence est à une demi-heure d'Auray, mais tout peut se faire par téléphone, en visio et dans votre espace client sécurisé. La signature se fait en ligne ou chez un notaire du secteur.")],
  communes="Auray, Pluvigner, Crac'h, Brec'h, Pluneret, Locmariaquer, La Trinité-sur-Mer, Carnac, Plouharnel, Quiberon, Saint-Pierre-Quiberon, Erdeven, Étel, Belz, Landévant."),
 dict(f="regroupement-credits-quimper.html", ville="Quimper", zone="Quimper et la Cornouaille", local="courtier-quimper.html",
  seo=("Regroupement de crédits à Quimper · Courtier KAIRN",
       "Regroupement de crédits à Quimper, Ergué-Gabéric, Concarneau, Douarnenez et en Cornouaille : une seule mensualité, avec ou sans garantie. Étude gratuite sous 24 h."),
  lead="À Quimper et en Cornouaille, nous accompagnons les propriétaires comme les locataires qui veulent réunir leurs crédits en une seule mensualité, sans perdre de vue le coût total.",
  h="Retrouver un budget lisible en Cornouaille",
  p="<p>Un prêt immobilier à Quimper, un crédit pour la voiture, un autre pour l'équipement de la maison : chacun a sa date, son taux et sa durée. Le regroupement de crédits remplace tout cela par <strong>un seul prêt</strong> et une seule mensualité.</p><p>Nous faisons d'abord le bilan de vos crédits et de votre budget. Puis nous comparons plusieurs formules : avec ou sans garantie sur votre bien, avec ou sans trésorerie pour un projet. Vous voyez pour chacune la mensualité, la durée et le coût total.</p><p>Le dossier est ensuite présenté aux établissements spécialisés dans le regroupement, que votre banque ne vous proposera pas forcément.</p>",
  cas=[("Propriétaire à Quimper","Regroupement avec garantie sur le bien, durée plus longue."),("Locataire","Regroupement des crédits à la consommation, sans garantie."),("Changement de situation","Séparation, retraite, baisse de revenus."),("Projet à financer","Travaux ou achat ajoutés au regroupement.")],
  faq_local=[("Intervenez-vous à Quimper depuis Lorient ?","Oui. Quimper est à moins d'une heure de notre agence, et l'essentiel se fait à distance : téléphone, visio, espace client sécurisé. La signature a lieu en ligne ou chez un notaire de Quimper."),
             ("Peut-on regrouper ses crédits en étant locataire à Quimper ?","Oui, avec un regroupement sans garantie immobilière. Les montants sont plus limités et les conditions un peu moins favorables que pour un propriétaire, mais la baisse de mensualité peut être réelle.")],
  communes="Quimper, Ergué-Gabéric, Pluguffan, Briec, Fouesnant, Bénodet, Concarneau, Rosporden, Douarnenez, Pont-l'Abbé, Plomelin, Locronan, Châteaulin."),
 dict(f="regroupement-credits-brest.html", ville="Brest", zone="Brest et le Finistère nord", local="courtier-brest.html",
  seo=("Regroupement de crédits à Brest · Courtier KAIRN",
       "Regroupement de crédits à Brest, Guipavas, Plougastel, Landerneau et dans le Finistère nord : une seule mensualité, avec ou sans garantie. Étude gratuite, à distance."),
  lead="Brest, Guipavas, Plougastel, Landerneau : nous montons votre regroupement de crédits à distance, avec un conseiller dédié et plusieurs scénarios chiffrés avant toute décision.",
  h="Militaires, salariés, retraités : un regroupement sur mesure",
  p="<p>À Brest, une mutation, un changement de poste ou un départ à la retraite peut modifier le budget du jour au lendemain. Des crédits pris à une autre période deviennent alors trop lourds.</p><p>Le regroupement de crédits réunit vos prêts en <strong>une seule mensualité</strong>, adaptée à vos revenus actuels. Si vous êtes propriétaire, la valeur de votre bien peut servir de garantie pour obtenir une durée plus longue et de meilleures conditions.</p><p>Nous travaillons entièrement à distance pour nos clients brestois : bilan par téléphone, documents dans l'espace client, signature en ligne ou chez votre notaire.</p>",
  cas=[("Mutation ou changement de poste","Adapter les mensualités à la nouvelle situation."),("Propriétaire à Brest","Regroupement avec garantie sur le bien."),("Retraite","Réduire les mensualités au moment du départ."),("Plusieurs crédits à la consommation","Un seul prêt, une seule date de prélèvement.")],
  faq_local=[("Je suis militaire à Brest, est-ce possible ?","Oui. Le statut militaire est bien connu des établissements. Nous tenons compte d'une éventuelle mutation dans le montage, notamment si vous êtes propriétaire d'un bien que vous pourriez louer."),
             ("Tout peut-il se faire à distance depuis Brest ?","Oui. Notre agence est à Lorient, mais nous accompagnons nos clients brestois par téléphone et en visio. Les documents se déposent dans un espace client sécurisé et la signature se fait en ligne ou chez un notaire de Brest.")],
  communes="Brest, Guipavas, Le Relecq-Kerhuon, Plougastel-Daoulas, Gouesnou, Bohars, Guilers, Plouzané, Saint-Renan, Landerneau, Lesneven, Crozon."),
 dict(f="regroupement-credits-rennes.html", ville="Rennes", zone="Rennes et l'Ille-et-Vilaine", local="courtier-rennes.html",
  seo=("Regroupement de crédits à Rennes · Courtier KAIRN",
       "Regroupement de crédits à Rennes, Cesson-Sévigné, Bruz, Saint-Grégoire et en Ille-et-Vilaine : une seule mensualité, avec ou sans garantie. Étude gratuite, suivi à distance."),
  lead="Rennes et sa métropole attirent de nombreux jeunes ménages qui ont acheté avec un budget serré. Quand d'autres crédits s'ajoutent, un regroupement peut redonner de l'air.",
  h="Après l'achat, retrouver de la marge chaque mois",
  p="<p>Dans la métropole rennaise, beaucoup d'acheteurs empruntent au maximum de leur capacité pour leur premier logement. Une voiture, des travaux ou l'arrivée d'un enfant ajoutent ensuite d'autres crédits, et le reste à vivre diminue.</p><p>Le regroupement de crédits réunit le prêt immobilier et les crédits à la consommation en <strong>un seul prêt</strong>. La mensualité baisse en général parce que la durée s'allonge : nous vous montrons toujours le coût total, pour décider en connaissance de cause.</p><p>Nous accompagnons nos clients rennais à distance, avec un conseiller dédié du premier appel à la signature.</p>",
  cas=[("Jeunes propriétaires","Réunir prêt immobilier et crédits à la consommation."),("Naissance, travaux, voiture","Intégrer les nouveaux besoins sans multiplier les crédits."),("Locataire","Regroupement sans garantie des crédits à la consommation."),("Séparation","Racheter la part de l'autre et réunir les crédits.")],
  faq_local=[("Pourquoi un courtier de Lorient pour Rennes ?","Le regroupement de crédits se monte très bien à distance, et nos spécialistes en traitent toute l'année. Vous avez un seul interlocuteur, joignable directement, et la signature se fait en ligne ou chez un notaire rennais."),
             ("Mon prêt immobilier est récent, peut-on le regrouper ?","Oui, mais il faut vérifier les indemnités de remboursement anticipé et les frais de garantie. Nous les intégrons dans le calcul pour savoir si l'opération reste intéressante.")],
  communes="Rennes, Cesson-Sévigné, Saint-Grégoire, Bruz, Chantepie, Saint-Jacques-de-la-Lande, Pacé, Betton, Thorigné-Fouillard, Vitré, Fougères, Redon."),
 dict(f="regroupement-credits-saint-brieuc.html", ville="Saint-Brieuc", zone="Saint-Brieuc et la baie", local="courtier-saint-brieuc.html",
  seo=("Regroupement de crédits à Saint-Brieuc · Courtier KAIRN",
       "Regroupement de crédits à Saint-Brieuc, Plérin, Ploufragan, Langueux et dans la baie : une seule mensualité, avec ou sans garantie. Étude gratuite, suivi à distance."),
  lead="Saint-Brieuc, Plérin, Ploufragan, Langueux, Trégueux : nous réunissons vos crédits en une seule mensualité, avec des scénarios chiffrés avant toute décision.",
  h="Sur un budget modeste, chaque mensualité compte",
  p="<p>Autour de la baie de Saint-Brieuc, beaucoup de ménages ont acheté avec un prêt raisonnable, puis ajouté un crédit pour la voiture, des travaux dans une maison ancienne ou l'équipement de la maison. Pris un par un, ces crédits passaient. Ensemble, ils pèsent.</p><p>Le regroupement de crédits les remplace par <strong>un seul prêt</strong>, avec une mensualité adaptée à vos revenus. Pour un propriétaire, la valeur de la maison peut servir de garantie et permettre une durée plus longue.</p><p>Nous vous montrons pour chaque scénario la mensualité, la durée et le coût total, puis nous présentons le dossier aux établissements spécialisés.</p>",
  cas=[("Maison ancienne avec travaux","Intégrer le prêt travaux au regroupement."),("Propriétaire","Regroupement avec garantie sur le bien."),("Locataire","Regroupement des crédits à la consommation."),("Baisse de revenus","Retraite, séparation, changement d'emploi.")],
  faq_local=[("Faut-il venir à Lorient depuis Saint-Brieuc ?","Non. Tout se fait par téléphone, en visio et dans votre espace client sécurisé. La signature a lieu en ligne ou chez un notaire de la baie."),
             ("J'ai un prêt travaux en plus de mon prêt immobilier, peut-on tout réunir ?","Oui. Le prêt travaux, le prêt immobilier et les crédits à la consommation peuvent être repris dans un seul financement. Nous vérifions d'abord les frais de remboursement anticipé de chaque prêt.")],
  communes="Saint-Brieuc, Plérin, Ploufragan, Langueux, Trégueux, Yffiniac, Hillion, Pordic, Binic-Étables-sur-Mer, Quintin, Lamballe-Armor, Guingamp."),
 dict(f="regroupement-credits-saint-malo.html", ville="Saint-Malo", zone="Saint-Malo et la Côte d'Émeraude", local="courtier-saint-malo.html",
  seo=("Regroupement de crédits à Saint-Malo · Courtier KAIRN",
       "Regroupement de crédits à Saint-Malo, Dinard, Cancale, Dinan et sur la Côte d'Émeraude : une seule mensualité, avec ou sans garantie. Étude gratuite, à distance."),
  lead="Saint-Malo, Dinard, Cancale, Dinan : sur la Côte d'Émeraude, nous montons votre regroupement de crédits à distance, avec un conseiller dédié.",
  h="Logement cher, activité saisonnière : un budget à réorganiser",
  p="<p>Sur la Côte d'Émeraude, le logement coûte cher et une partie de l'activité suit la saison touristique. Quand un prêt immobilier, un crédit auto et un crédit renouvelable s'additionnent, la fin de mois devient serrée, surtout l'hiver.</p><p>Le regroupement de crédits réunit ces prêts en <strong>une seule mensualité</strong>, calculée sur vos revenus de l'année. Si vous êtes propriétaire, à Saint-Malo ou ailleurs, votre bien peut servir de garantie pour obtenir une durée plus longue.</p><p>Nous chiffrons plusieurs scénarios côte à côte, avec le coût total, avant de solliciter les établissements.</p>",
  cas=[("Activité saisonnière","Une mensualité calculée sur l'année."),("Propriétaire sur la côte","Regroupement avec garantie sur le bien."),("Résidence secondaire","Reprendre le prêt d'un second bien."),("Retraite","Alléger le budget au départ en retraite.")],
  faq_local=[("Mes revenus baissent l'hiver, est-ce un problème ?","Non, si le dossier montre vos revenus sur une année complète. Nous présentons les justificatifs adaptés pour que la mensualité soit calculée sur une base réaliste."),
             ("Intervenez-vous à Dinard et Dinan ?","Oui, sur toute la Côte d'Émeraude et le pays de Dinan. Tout se fait à distance et la signature a lieu en ligne ou chez un notaire proche de chez vous.")],
  communes="Saint-Malo, Dinard, Cancale, Saint-Briac-sur-Mer, Saint-Lunaire, Pleurtuit, Saint-Jouan-des-Guérets, Châteauneuf-d'Ille-et-Vilaine, Dol-de-Bretagne, Dinan."),
 dict(f="regroupement-credits-pontivy.html", ville="Pontivy", zone="Pontivy et le centre Bretagne", local="courtier-pontivy.html",
  seo=("Regroupement de crédits à Pontivy · Courtier KAIRN",
       "Regroupement de crédits à Pontivy, Loudéac, Baud, Locminé et en centre Bretagne : une seule mensualité, avec ou sans garantie. Courtier morbihannais, étude gratuite."),
  lead="Pontivy, Loudéac, Baud, Locminé : en centre Bretagne, nous réunissons vos crédits en une seule mensualité, sans perdre de vue le coût total.",
  h="En centre Bretagne, la voiture et la maison pèsent lourd",
  p="<p>En centre Bretagne, on achète souvent une maison avec du terrain, et la voiture est indispensable, parfois deux. Un prêt immobilier, un ou deux crédits auto et un crédit renouvelable : le budget se tend vite.</p><p>Le regroupement de crédits remplace tout cela par <strong>un seul prêt</strong>. Pour un propriétaire, la maison peut servir de garantie pour allonger la durée et obtenir de meilleures conditions. Pour un locataire, un regroupement sans garantie reste possible.</p><p>Notre agence est à Lorient, dans le Morbihan : nous connaissons bien les établissements qui financent le secteur.</p>",
  cas=[("Plusieurs crédits auto","Les réunir avec les autres prêts."),("Propriétaire d'une maison","Regroupement avec garantie sur le bien."),("Locataire","Regroupement sans garantie."),("Un projet à ajouter","Travaux, véhicule, imprévu.")],
  faq_local=[("Peut-on vous rencontrer depuis Pontivy ?","Oui, à notre agence de Lorient, ou à distance par téléphone et en visio. Les documents se déposent dans un espace client sécurisé et la signature se fait en ligne ou chez un notaire du secteur."),
             ("Peut-on inclure un crédit renouvelable ?","Oui, et c'est souvent le premier à regrouper : son coût est en général élevé. Le regroupement le solde et le remplace par une mensualité fixe, sur une durée connue.")],
  communes="Pontivy, Noyal-Pontivy, Le Sourn, Cléguérec, Baud, Locminé, Rohan, Loudéac, Guémené-sur-Scorff, Josselin, Ploërmel."),
 dict(f="regroupement-credits-concarneau.html", ville="Concarneau", zone="Concarneau et le sud Finistère", local="courtier-concarneau.html",
  seo=("Regroupement de crédits à Concarneau · Courtier KAIRN",
       "Regroupement de crédits à Concarneau, Trégunc, Fouesnant, Pont-Aven, Rosporden : une seule mensualité, avec ou sans garantie. Étude gratuite, courtier basé à Lorient."),
  lead="Concarneau, Trégunc, Fouesnant, Pont-Aven : nous montons votre regroupement de crédits avec plusieurs scénarios chiffrés, en présentiel à Lorient ou à distance.",
  h="Pêche, chantiers, tourisme : des budgets qui bougent",
  p="<p>À Concarneau, entre le port, les chantiers navals et le tourisme, les revenus ne sont pas toujours les mêmes d'une année sur l'autre. Des crédits pris à un bon moment peuvent devenir lourds après un changement de situation.</p><p>Le regroupement de crédits réunit vos prêts en <strong>une seule mensualité</strong>, adaptée à vos revenus actuels. Pour un propriétaire, une garantie sur le bien permet souvent une durée plus longue et de meilleures conditions.</p><p>Notre agence de Lorient est à moins d'une heure : vous venez nous voir, ou tout se fait à distance.</p>",
  cas=[("Revenus qui varient","Une mensualité calculée sur une base réaliste."),("Propriétaire","Regroupement avec garantie sur le bien."),("Séparation","Reprendre seul les crédits du couple."),("Trésorerie","Ajouter un projet au regroupement.")],
  faq_local=[("Votre agence est-elle loin de Concarneau ?","Notre agence est à Lorient, à moins d'une heure. Beaucoup de clients du sud Finistère préfèrent pourtant tout faire à distance, jusqu'à la signature en ligne ou chez un notaire du secteur."),
             ("Je travaille dans la pêche, est-ce un frein ?","Non. Nous présentons vos revenus sur plusieurs années, avec les justificatifs adaptés, aux établissements qui connaissent ces métiers.")],
  communes="Concarneau, Trégunc, Névez, Pont-Aven, Rosporden, Melgven, Elliant, Saint-Yvi, Fouesnant, La Forêt-Fouesnant, Bannalec."),
 dict(f="regroupement-credits-lannion.html", ville="Lannion", zone="Lannion et le Trégor", local="courtier-lannion.html",
  seo=("Regroupement de crédits à Lannion · Courtier KAIRN",
       "Regroupement de crédits à Lannion, Perros-Guirec, Trégastel, Ploumanac'h et dans le Trégor : une seule mensualité, avec ou sans garantie. Étude gratuite, à distance."),
  lead="Lannion, Perros-Guirec, Trégastel, Pleumeur-Bodou : dans le Trégor, nous réunissons vos crédits en une seule mensualité, avec un conseiller dédié à distance.",
  h="Salariés, retraités, propriétaires du Trégor",
  p="<p>Dans le Trégor, on trouve à la fois des salariés des entreprises du numérique et des télécoms, des retraités installés sur la côte de Granit rose et des familles propriétaires d'une maison avec jardin. Les besoins sont différents, mais le principe est le même.</p><p>Le regroupement de crédits remplace vos prêts par <strong>un seul crédit</strong> et une seule mensualité adaptée à vos revenus. Pour un propriétaire, la valeur du bien peut servir de garantie.</p><p>Nous accompagnons nos clients du Trégor entièrement à distance, du bilan à la signature.</p>",
  cas=[("Changement de poste","Adapter les mensualités à la nouvelle situation."),("Retraite sur la côte","Alléger le budget au départ en retraite."),("Propriétaire","Regroupement avec garantie sur le bien."),("Locataire","Regroupement sans garantie.")],
  faq_local=[("Tout peut-il se faire à distance depuis Lannion ?","Oui. Bilan par téléphone ou en visio, documents dans l'espace client sécurisé, signature en ligne ou chez un notaire du Trégor."),
             ("Je suis retraité, est-ce possible ?","Oui. La durée et l'assurance doivent être bien choisies selon l'âge. Le regroupement peut alléger les mensualités au moment où les revenus baissent.")],
  communes="Lannion, Perros-Guirec, Trégastel, Pleumeur-Bodou, Ploumilliau, Louannec, Trébeurden, Plestin-les-Grèves, Tréguier, Paimpol."),
]

PRO_VILLES = [
 dict(f="pret-professionnel-vannes.html", ville="Vannes", zone="Vannes et le golfe du Morbihan", local="courtier-vannes.html",
  seo=("Prêt professionnel à Vannes · Courtier KAIRN",
       "Prêt professionnel à Vannes et autour du golfe : création, reprise de commerce, murs, matériel, professions libérales. Dossier préparé et présenté à plusieurs banques."),
  lead="Commerce du centre historique, activité liée au tourisme du golfe, cabinet libéral : nous préparons votre dossier de financement et le présentons aux banques qui financent votre secteur.",
  h="Créer ou reprendre autour du golfe",
  p="<p>À Vannes, le centre historique et le port concentrent commerces, restaurants et services, tandis que le golfe fait vivre de nombreuses activités saisonnières. Une banque n'analyse pas de la même façon une boutique à l'année et une activité qui réalise l'essentiel de son chiffre d'affaires en été.</p><p>Nous vous aidons à bâtir un <strong>prévisionnel réaliste</strong>, à présenter votre expérience et à proposer les bonnes garanties. Puis nous sollicitons plusieurs établissements, y compris ceux que vous n'auriez pas contactés seul.</p>",
  cas=[("Reprise de commerce","Fonds de commerce dans le centre ou en périphérie."),("Activité saisonnière","Un plan de trésorerie qui tient compte de la saison."),("Professions libérales","Installation, rachat de patientèle, cabinet."),("Murs professionnels","Achat en direct ou via une SCI.")],
  faq_local=[("Avez-vous une agence à Vannes ?","Non, notre agence est à Lorient, à moins d'une heure. Nous rencontrons nos clients vannetais à l'agence, en visio ou par téléphone, et nous pouvons échanger avec votre expert-comptable pour préparer le dossier."),
             ("Mon activité est saisonnière, comment convaincre la banque ?","Avec un prévisionnel mois par mois et un plan de trésorerie qui montre comment l'activité couvre les échéances hors saison. Nous préparons ces éléments avec vous avant de solliciter les banques.")],
  communes="Vannes, Séné, Saint-Avé, Theix-Noyalo, Arradon, Ploeren, Plescop, Elven, Sarzeau, Arzon, Grand-Champ, Questembert, Muzillac."),
 dict(f="pret-professionnel-quimper.html", ville="Quimper", zone="Quimper et la Cornouaille", local="courtier-quimper.html",
  seo=("Prêt professionnel à Quimper · Courtier KAIRN",
       "Prêt professionnel à Quimper et en Cornouaille : création, reprise d'entreprise, artisans, commerces, locaux et matériel. Dossier argumenté, plusieurs banques sollicitées."),
  lead="Artisans, commerçants, créateurs et repreneurs de Cornouaille : nous montons votre dossier de financement et le défendons auprès de plusieurs banques.",
  h="Artisans, commerces et reprises en Cornouaille",
  p="<p>Autour de Quimper, une grande partie du tissu économique est faite d'artisans, de commerces et de PME familiales. Beaucoup d'entre elles changent de mains dans les années à venir : la reprise est souvent la voie la plus sûre pour s'installer.</p><p>Nous analysons avec vous les bilans de l'entreprise reprise, le prix et le montage : fonds de commerce, parts sociales, murs. Nous préparons ensuite un dossier complet et le présentons à <strong>plusieurs établissements</strong>, avec les garanties adaptées.</p>",
  cas=[("Reprise d'entreprise","Fonds de commerce ou parts sociales."),("Artisans","Matériel, véhicules, atelier."),("Création","Démarrage avec un prévisionnel solide."),("Locaux","Achat des murs en direct ou via une SCI.")],
  faq_local=[("Intervenez-vous à Quimper ?","Oui. Depuis Lorient, nous accompagnons les créateurs, repreneurs et professions libérales de Quimper et de toute la Cornouaille. Les rendez-vous se font à l'agence, en visio ou par téléphone."),
             ("Faut-il un apport pour reprendre une entreprise ?","Les banques attendent souvent un apport significatif sur une reprise. Des prêts d'honneur ou un crédit vendeur peuvent compléter. Nous regardons avec vous le montage le plus réaliste.")],
  communes="Quimper, Ergué-Gabéric, Briec, Fouesnant, Bénodet, Concarneau, Rosporden, Douarnenez, Pont-l'Abbé, Châteaulin, Quimperlé."),
 dict(f="pret-professionnel-brest.html", ville="Brest", zone="Brest et le Finistère nord", local="courtier-brest.html",
  seo=("Prêt professionnel à Brest · Courtier KAIRN",
       "Prêt professionnel à Brest et dans le Finistère nord : création, reprise, professions libérales et de santé, murs, matériel. Dossier préparé et présenté à plusieurs banques."),
  lead="Professions de santé, activités maritimes, commerces, créateurs : nous préparons votre financement professionnel et le présentons aux banques qui connaissent votre métier.",
  h="Santé, maritime, commerce : chaque secteur a ses codes",
  p="<p>Brest réunit un grand pôle hospitalier et universitaire, des activités maritimes et de recherche, et un commerce de centre-ville très présent. Chaque secteur a ses codes : une installation de médecin ne se présente pas comme une reprise de restaurant ou l'achat de matériel pour une entreprise du port.</p><p>Nous préparons un dossier adapté à votre activité, avec le prévisionnel, les garanties et les bons interlocuteurs bancaires. Pour nos clients brestois, tout se fait à distance, en lien avec votre expert-comptable.</p>",
  cas=[("Professions de santé","Installation, rachat de patientèle, matériel."),("Commerce","Reprise de fonds, travaux, stock."),("Activités maritimes","Matériel, atelier, développement."),("Murs professionnels","Achat en direct ou via une SCI.")],
  faq_local=[("Tout peut-il se faire à distance depuis Brest ?","Oui. Nous échangeons par téléphone et en visio, les documents se déposent dans un espace client sécurisé et nous travaillons directement avec votre expert-comptable."),
             ("Financez-vous l'installation des professions de santé ?","Oui : installation en libéral, rachat de patientèle, achat ou aménagement d'un cabinet, matériel médical ou paramédical. Les banques connaissent bien ces métiers, à condition que le dossier soit complet.")],
  communes="Brest, Guipavas, Le Relecq-Kerhuon, Plougastel-Daoulas, Gouesnou, Plouzané, Saint-Renan, Landerneau, Lesneven, Morlaix, Crozon."),
 dict(f="pret-professionnel-rennes.html", ville="Rennes", zone="Rennes et l'Ille-et-Vilaine", local="courtier-rennes.html",
  seo=("Prêt professionnel à Rennes · Courtier KAIRN",
       "Prêt professionnel à Rennes : création, reprise d'entreprise, professions libérales, achat de murs via une SCI, matériel. Dossier préparé et présenté à plusieurs banques."),
  lead="Créateurs, repreneurs, professions libérales de la métropole rennaise : nous construisons votre dossier de financement et mettons plusieurs banques en concurrence.",
  h="Une métropole d'entrepreneurs",
  p="<p>Rennes compte beaucoup de créateurs d'entreprise, de professions libérales et de sociétés de services. Les projets vont de l'ouverture d'un cabinet à la reprise d'une PME, en passant par l'achat de bureaux via une SCI.</p><p>Nous vous aidons à structurer le projet : apport, prévisionnel, garanties, montage entre la société d'exploitation et la SCI. Puis nous présentons le dossier à <strong>plusieurs établissements</strong> pour obtenir les meilleures conditions.</p>",
  cas=[("Création","Démarrage, avec un prévisionnel défendable."),("Reprise","Parts sociales ou fonds de commerce."),("Professions libérales","Cabinet, patientèle, clientèle."),("Bureaux et locaux","Achat via une SCI, loué à votre société.")],
  faq_local=[("Pourquoi un courtier de Lorient pour Rennes ?","Le financement professionnel se monte très bien à distance. Vous gardez un seul interlocuteur, qui échange avec votre expert-comptable et présente votre dossier à plusieurs banques."),
             ("Faut-il acheter ses bureaux en direct ou via une SCI ?","Cela dépend de votre fiscalité, de votre projet patrimonial et de la transmission envisagée. La SCI est souvent retenue : elle achète les murs et les loue à votre société. Nous voyons le montage avec votre expert-comptable.")],
  communes="Rennes, Cesson-Sévigné, Saint-Grégoire, Bruz, Chantepie, Saint-Jacques-de-la-Lande, Pacé, Betton, Vitré, Fougères, Saint-Malo, Redon."),
]

CONS_VILLES = [
 dict(f="faire-construire-lorient.html", ville="Lorient", zone="Le pays de Lorient", local="courtier-lorient.html",
  seo=("Faire construire à Lorient : prêt terrain + maison · KAIRN",
       "Acheter un terrain et faire construire dans le pays de Lorient : budget complet, PTZ, prêt débloqué au fil du chantier. Courtier lorientais, étude gratuite sous 24 h."),
  lead="Guidel, Quéven, Caudan, Plouay, Inzinzac-Lochrist : vous avez repéré un terrain dans le pays de Lorient ? Nous chiffrons le budget complet et négocions un prêt adapté au chantier.",
  h="Un terrain dans le pays de Lorient, un budget à bâtir",
  p="<p>Autour de Lorient, les terrains à bâtir se trouvent surtout en lotissement dans les communes de la deuxième couronne, et plus rarement en diffus près du littoral, où les règles d'urbanisme sont plus strictes. Le prix du terrain, sa viabilisation et les contraintes du lotissement pèsent dans le budget autant que la maison elle-même.</p><p>Nous construisons avec vous un <strong>plan de financement complet</strong> : terrain, frais de notaire, maison, raccordements, taxe d'aménagement, extérieurs. Nous vérifions vos droits au PTZ, puis nous mettons les banques en concurrence sur le taux, l'assurance et le différé pendant le chantier.</p><p>Vous nous rencontrez à l'agence, au 8 mail Jeanne Villepreux-Power, ou tout se fait à distance.</p>",
  cas=[("Terrain en lotissement","Viabilisé, avec un cahier des charges à respecter."),("Terrain en diffus","Prévoir viabilisation et études de sol."),("Primo-accédants","PTZ construction et budget sécurisé."),("Contrat de construction","Appels de fonds suivis jusqu'à la réception.")],
  faq_local=[("Peut-on vous rencontrer à Lorient pour un projet de construction ?","Oui, à notre agence près de la gare de Lorient, sur rendez-vous. Venez avec l'annonce du terrain et, si vous l'avez, le devis du constructeur : nous chiffrons le budget complet dès le premier rendez-vous."),
             ("Le terrain est près de la côte, qu'est-ce que ça change ?","Les règles d'urbanisme peuvent être plus strictes près du littoral. Avant de vous engager, vérifiez le certificat d'urbanisme et prévoyez une condition suspensive d'obtention du permis de construire dans le compromis.")],
  communes="Lorient, Lanester, Ploemeur, Quéven, Guidel, Caudan, Hennebont, Inzinzac-Lochrist, Plouay, Pont-Scorff, Kervignac, Riantec, Languidic, Brandérion."),
 dict(f="faire-construire-vannes.html", ville="Vannes", zone="Vannes et le golfe du Morbihan", local="courtier-vannes.html",
  seo=("Faire construire à Vannes : prêt terrain + maison · KAIRN",
       "Acheter un terrain et faire construire autour de Vannes et du golfe : budget complet, PTZ, déblocage des fonds pendant le chantier. Étude gratuite sous 24 h."),
  lead="Elven, Grand-Champ, Plescop, Theix-Noyalo, Questembert : autour de Vannes, faire construire demande souvent d'élargir sa recherche. Nous calculons le budget complet avant que vous signiez.",
  h="Autour du golfe, chaque terrain se négocie",
  p="<p>Près de Vannes et du golfe, les terrains à bâtir sont recherchés et souvent chers. Beaucoup de projets se font dans les communes plus à l'intérieur des terres, où les lotissements restent plus accessibles. Le budget du terrain conditionne celui de la maison : il faut raisonner sur l'enveloppe totale.</p><p>Nous chiffrons avec vous le terrain, la maison, les frais et les extérieurs, nous calculons vos droits au PTZ et nous vous remettons une <strong>attestation de financement</strong> qui rassure le lotisseur ou le vendeur. Puis nous négocions le prêt et le différé pendant le chantier.</p>",
  cas=[("Terrain recherché","Attestation de financement pour réserver vite."),("Communes rétro-littorales","Des lotissements plus accessibles."),("PTZ construction","Calcul des droits selon vos revenus."),("Construction sur un terrain déjà détenu","Financer la maison seule.")],
  faq_local=[("Avez-vous une agence à Vannes ?","Non, notre agence est à Lorient, à moins d'une heure. Nous recevons nos clients vannetais à l'agence, en visio ou par téléphone, et suivons le dossier jusqu'à la signature."),
             ("Je possède déjà le terrain, comment financer la maison ?","Le prêt ne finance alors que la construction et les frais. Le terrain déjà détenu peut renforcer votre dossier, et il peut compter pour le PTZ s'il a été acheté il y a moins de deux ans.")],
  communes="Vannes, Saint-Avé, Plescop, Ploeren, Theix-Noyalo, Séné, Elven, Grand-Champ, Saint-Nolff, Monterblanc, Surzur, Questembert, Muzillac."),
 dict(f="faire-construire-quimper.html", ville="Quimper", zone="Quimper et la Cornouaille", local="courtier-quimper.html",
  seo=("Faire construire à Quimper : prêt terrain + maison · KAIRN",
       "Acheter un terrain et faire construire à Quimper et en Cornouaille : budget complet, PTZ, prêt adapté aux appels de fonds du constructeur. Étude gratuite sous 24 h."),
  lead="Ergué-Gabéric, Pluguffan, Briec, Plomelin, Fouesnant : vous voulez faire construire en Cornouaille ? Nous bâtissons votre plan de financement et le défendons auprès de plusieurs banques.",
  h="Faire construire en Cornouaille",
  p="<p>Autour de Quimper, les lotissements des communes voisines permettent souvent de faire construire une maison avec jardin à quelques minutes de la ville. Plus près de la côte, vers Fouesnant ou Bénodet, les terrains sont plus rares et les budgets plus élevés.</p><p>Nous chiffrons avec vous l'ensemble du projet, nous intégrons le PTZ si vous y avez droit, et nous négocions un prêt qui suit le calendrier du chantier : le terrain payé chez le notaire, puis la maison au fil des appels de fonds.</p>",
  cas=[("Lotissement près de Quimper","Maison avec jardin à quelques minutes."),("Projet près de la côte","Budget et règles d'urbanisme à anticiper."),("PTZ construction","Intégré au plan de financement."),("Suivi du chantier","Appels de fonds et réception.")],
  faq_local=[("Intervenez-vous à Quimper depuis Lorient ?","Oui. Quimper est à moins d'une heure de notre agence, et l'essentiel se fait à distance : téléphone, visio, espace client sécurisé."),
             ("Faut-il un apport pour faire construire ?","Un apport couvre au moins les frais de notaire et de garantie dans la plupart des banques. Le PTZ peut compléter le financement. Nous regardons avec vous le montage le plus solide.")],
  communes="Quimper, Ergué-Gabéric, Pluguffan, Briec, Plomelin, Plogonnec, Landrévarzec, Fouesnant, Bénodet, Concarneau, Rosporden, Pont-l'Abbé."),
 dict(f="faire-construire-pontivy.html", ville="Pontivy", zone="Pontivy et le centre Bretagne", local="courtier-pontivy.html",
  seo=("Faire construire à Pontivy : prêt terrain + maison · KAIRN",
       "Acheter un terrain et faire construire à Pontivy, Noyal-Pontivy, Loudéac et en centre Bretagne : budget complet, PTZ, prêt adapté au chantier. Étude gratuite."),
  lead="Pontivy, Noyal-Pontivy, Le Sourn, Cléguérec, Loudéac : en centre Bretagne, les terrains plus accessibles rendent la construction possible pour de nombreux primo-accédants.",
  h="En centre Bretagne, la construction reste accessible",
  p="<p>En centre Bretagne, les terrains à bâtir sont en général plus grands et plus accessibles que sur la côte. Faire construire une maison neuve y reste une vraie option pour un premier achat, souvent avec l'aide du PTZ.</p><p>Nous construisons votre budget complet, terrain, maison, frais et extérieurs, puis nous négocions le prêt et le différé pendant le chantier. Notre agence est à Lorient, dans le Morbihan, et nous connaissons les établissements qui financent le secteur.</p>",
  cas=[("Premier achat","PTZ construction et budget sécurisé."),("Grand terrain","Viabilisation et assainissement à chiffrer."),("Contrat de construction","Prix et délais garantis."),("Différé pendant le chantier","Des mensualités allégées jusqu'à l'emménagement.")],
  faq_local=[("Le terrain n'est pas raccordé au tout-à-l'égout, que prévoir ?","Un assainissement individuel, à chiffrer dès le départ avec une étude de sol. Nous l'intégrons au plan de financement pour éviter une mauvaise surprise en fin de chantier."),
             ("Peut-on vous rencontrer depuis Pontivy ?","Oui, à notre agence de Lorient, ou à distance par téléphone et en visio. La signature de l'offre se fait en ligne et l'acte chez un notaire du secteur.")],
  communes="Pontivy, Noyal-Pontivy, Le Sourn, Saint-Thuriau, Cléguérec, Kerfourn, Moustoir-Ac, Baud, Locminé, Rohan, Loudéac, Guémené-sur-Scorff."),
]

# Liens internes : depuis chaque page locale « courtier-<ville> » vers les pages métier de la ville
SERVICES_VILLE = {}
for _v in RAC_VILLES: SERVICES_VILLE.setdefault(_v["local"],[]).append((_v["f"],"Regroupement de crédits à "+_v["ville"]))
for _v in PRO_VILLES: SERVICES_VILLE.setdefault(_v["local"],[]).append((_v["f"],"Prêt professionnel à "+_v["ville"]))
for _v in CONS_VILLES: SERVICES_VILLE.setdefault(_v["local"],[]).append((_v["f"],"Faire construire à "+_v["ville"]))
# Pages prêt hypothécaire bretonnes (contenu dans hypo_villes.py)
for _l,_f,_n in [("courtier-lorient.html","pret-hypothecaire-lorient.html","Lorient"),("courtier-vannes.html","pret-hypothecaire-vannes.html","Vannes"),("courtier-rennes.html","pret-hypothecaire-rennes.html","Rennes"),("courtier-brest.html","pret-hypothecaire-brest.html","Brest"),("courtier-quimper.html","pret-hypothecaire-quimper.html","Quimper")]:
    SERVICES_VILLE.setdefault(_l,[]).append((_f,"Prêt hypothécaire à "+_n))

SERVICES_VILLE.setdefault("courtier-bretagne.html",[]).append(("pret-hypothecaire-bretagne.html","Prêt hypothécaire en Bretagne"))

def villes_chips(liste, exclude=None):
    return "".join(f'<a class="chip" href="{v["f"]}">{v["ville"]}</a>' for v in liste if v["f"]!=exclude)

def metier_ville_schema(v, faqs, service, parent, parent_nom):
    import json as _j, re as _r
    url="https://kairn-finance.com/"+v["f"]
    d={"@context":"https://schema.org","@graph":[
      {"@type":"Service","@id":url+"#service","name":service+" à "+v["ville"],"serviceType":"Courtage en "+service.lower(),"url":url,
       "provider":{"@id":"https://kairn-finance.com/#kairn"},
       "areaServed":[c.strip().rstrip(".") for c in v["communes"].split(",")][:12]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":"https://kairn-finance.com/"},{"@type":"ListItem","position":2,"name":parent_nom,"item":"https://kairn-finance.com/"+parent},{"@type":"ListItem","position":3,"name":v["ville"],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":_r.sub("<[^>]+>","",q),"acceptedAnswer":{"@type":"Answer","text":_r.sub("<[^>]+>","",a)}} for q,a in faqs]}]}
    return '<script type="application/ld+json">'+_j.dumps(d,ensure_ascii=False)+'</script>'

def _metier_ville_page(v, liste, service, parent, parent_nom, sim_html, sim_titre, methode_h, methode_p, guide, guide_lien, specialistes, faqs_fin, autres_h, warning, cta=None):
    faqs=[*v["faq_local"], *faqs_fin]
    body = page_hero(f'<a href="{parent}">{parent_nom}</a> / {v["ville"]}', f'{service} · {v["ville"]}', f"{service} <span class='u'>à {v['ville']}</span>", v["lead"]) + f'''
<section class="section"><div class="wrap split">
<div class="prose"><span class="eyebrow">{v["zone"]}</span><h2 style="color:var(--text)">{v["h"]}</h2>{v["p"]}</div>
<div class="panel">{ticks(v["cas"])}</div></div></section>
<section class="section white"><div class="wrap">
<div class="section-head"><span class="eyebrow">Simulateur</span><h2>{sim_titre}</h2></div>{sim_html}</div></section>
<section class="section"><div class="wrap split">
<div class="section-head"><span class="eyebrow">Notre méthode</span><h2>{methode_h}</h2><p class="lead">{methode_p}</p><p style="margin-top:12px">{specialistes}</p>
<div><a class="btn btn-outline" href="{guide_lien}">{guide} {I["arrow"]}</a></div></div>
<div class="panel"><h3 style="font-size:1rem;letter-spacing:.06em">Secteur couvert</h3><p style="margin-top:10px;color:var(--muted)">{v["communes"]}</p>
<h3 style="font-size:1rem;letter-spacing:.06em;margin-top:22px">{autres_h}</h3><div class="chips" style="margin-top:10px">{villes_chips(liste, v["f"])}</div>
<h3 style="font-size:1rem;letter-spacing:.06em;margin-top:22px">À {v["ville"]}, aussi</h3><div class="chips" style="margin-top:10px"><a class="chip" href="{v["local"]}">Courtier immobilier</a>{"".join(f'<a class="chip" href="{f}">{t.split(" à ")[0]}</a>' for f,t in SERVICES_VILLE.get(v["local"],[]) if f!=v["f"])}</div></div>
</div></section>
<section class="section white"><div class="wrap split"><div class="section-head"><span class="eyebrow">Questions fréquentes</span><h2>Vos questions à {v["ville"]}</h2></div>{faq(faqs)}</div></section>
{warning}{cta_band(cta or f"Un projet de {service.lower()} à {v['ville']} ?")}'''
    page(v["f"], v["seo"][0], v["seo"][1], body, active=parent, extra_head=metier_ville_schema(v, faqs, service, parent, parent_nom))

for _v in RAC_VILLES:
    EN_BREF[_v["f"]]=f"KAIRN, courtier en regroupement de crédits basé à Lorient, accompagne les ménages à {_v['ville']} et aux alentours : bilan des crédits, scénarios chiffrés avec ou sans garantie, dossier présenté aux établissements spécialisés. Étude gratuite, honoraires dus seulement si le regroupement est obtenu."
for _v in PRO_VILLES:
    EN_BREF[_v["f"]]=f"KAIRN, courtier en prêt professionnel basé à Lorient, finance les créateurs, repreneurs et professions libérales à {_v['ville']} et aux alentours : prévisionnel, garanties, dossier présenté à plusieurs banques."

_RAC_FIN=[("Le regroupement de crédits coûte-t-il plus cher ?","Il baisse la mensualité en allongeant en général la durée, ce qui peut augmenter le coût total. Nous vous présentons toujours les deux chiffres, mensualité et coût total, pour décider en connaissance de cause."),
          ("Faut-il changer de banque ?","Non, vous gardez votre compte courant. Seuls les crédits sont remboursés et remplacés par le nouveau prêt."),
          ("Quels sont vos honoraires ?","L'étude est gratuite. Nos honoraires ne sont dus qu'une fois le regroupement obtenu, et ils sont annoncés dès le départ. Aucun versement ne peut être exigé avant.")]
_PRO_FIN=[("Combien de temps pour obtenir un accord ?","Comptez généralement 3 à 6 semaines selon la taille du projet et la qualité du prévisionnel. Un dossier complet dès le départ réduit nettement ce délai."),
          ("Quels sont vos honoraires ?","Le premier échange est gratuit. Nos honoraires sont annoncés dès le départ et ne sont dus qu'une fois le financement obtenu.")]
_WARN='<section class="section" style="padding-block:0 8px"><div class="wrap"><p class="warning">Un crédit vous engage et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager.</p></div></section>\n'

for v in RAC_VILLES:
    _metier_ville_page(v, RAC_VILLES, "Regroupement de crédits", "rachat-de-credits.html", "Regroupement de crédits",
        sim_rachat("r"+v["f"][21:-5].replace("-","")), "Votre mensualité avant et après",
        "Plusieurs scénarios, avant toute décision",
        "Bilan de vos crédits et de votre budget, scénarios chiffrés côte à côte (mensualité, durée, coût total, frais), puis dossier présenté aux établissements qui correspondent à votre profil.",
        "Lire notre guide du regroupement de crédits", "guide-regroupement-credits.html",
        'Vos dossiers sont suivis par <a href="conseiller-laetitia-bernard.html">Laëtitia Bernard</a> et <a href="conseiller-tifenn-le-bouedec.html">Tifenn Le Bouëdec</a>, nos spécialistes du regroupement de crédits.',
        _RAC_FIN, "Ailleurs en Bretagne", _WARN)

for v in PRO_VILLES:
    _metier_ville_page(v, PRO_VILLES, "Prêt professionnel", "pret-professionnel.html", "Prêt professionnel",
        sim_pro("p"+v["f"][19:-5].replace("-","")), "Estimez votre mensualité",
        "Un dossier argumenté, plusieurs banques",
        "Analyse du projet, prévisionnel et garanties préparés avec vous et votre expert-comptable, puis présentation du dossier à plusieurs établissements et négociation des conditions.",
        "Lire notre guide du prêt de création d'entreprise", "guide-pret-creation-entreprise.html",
        'Vos dossiers sont suivis par <a href="conseiller-valerie-le-barber.html">Valérie Le Barber</a> et <a href="conseiller-laetitia-leven.html">Laëtitia Leven</a>, nos expertes en prêt professionnel.',
        _PRO_FIN, "Ailleurs en Bretagne", "")

def villes_section(fname):
    liste={"pret-terrain-construction.html":(CONS_VILLES,"Faire construire"),"rachat-de-credits.html":(RAC_VILLES,"Regroupement de crédits"),"pret-professionnel.html":(PRO_VILLES,"Prêt professionnel")}.get(fname)
    if not liste: return ""
    l,nom=liste
    return f'<section class="section white" id="villes"><div class="wrap"><div class="section-head"><span class="eyebrow">Près de chez vous</span><h2>{nom} en Bretagne</h2><p class="lead">Notre agence est à Lorient. Nous accompagnons aussi, sur place ou à distance :</p></div><div class="chips">{"".join(f"<a class=\'chip\' href=\'{v["f"]}\'>{nom} à {v["ville"]}</a>" for v in l)}</div></div></section>\n'

def services_chips(zone_f):
    s=SERVICES_VILLE.get(zone_f)
    if not s: return ""
    return '<h3 style="font-size:1rem;letter-spacing:.06em;margin-top:22px">Nos autres métiers ici</h3><div class="chips" style="margin-top:10px">'+"".join(f'<a class="chip" href="{f}">{t}</a>' for f,t in s)+'</div>'


_CONS_FIN=[("Le PTZ est-il possible pour faire construire ?","Oui. Depuis avril 2025, le prêt à taux zéro finance la construction d'une maison neuve partout en France, terrain compris s'il est acheté avec la construction, sous conditions de revenus et si vous n'avez pas été propriétaire de votre résidence principale ces deux dernières années."),
           ("Quels sont vos honoraires ?","L'étude est gratuite. Nos honoraires ne sont dus qu'une fois votre financement obtenu, et ils sont annoncés dès le départ. Aucun versement ne peut être exigé avant.")]
for _v in CONS_VILLES:
    EN_BREF[_v["f"]]=f"KAIRN, courtier en crédit immobilier basé à Lorient, finance les projets terrain + construction à {_v['ville']} et aux alentours : budget complet, PTZ, prêt débloqué au fil du chantier, plus de 20 banques mises en concurrence."
for v in CONS_VILLES:
    _metier_ville_page(v, CONS_VILLES, "Faire construire", "pret-terrain-construction.html", "Terrain + construction",
        sim_capacite("c"+v["f"][17:-5].replace("-","")), "Combien pouvez-vous emprunter pour faire construire ?",
        "Du terrain aux clés, un seul interlocuteur",
        "Budget complet et droit au PTZ, attestation de financement, banques mises en concurrence sur le taux, l'assurance et le différé, puis suivi des appels de fonds jusqu'à la réception.",
        "Lire notre guide des étapes du financement", "guide-etapes-financement-construction.html",
        'Vos projets de construction sont suivis par nos experts en prêt immobilier, dont <a href="conseiller-maxime-hellec-duval.html">Maxime Hellec-Duval</a> et <a href="conseiller-solen-rojouant.html">Solen Rojouant</a>.',
        _CONS_FIN, "Ailleurs en Bretagne", "", cta=f"Un terrain en vue à {v['ville']} ?")
