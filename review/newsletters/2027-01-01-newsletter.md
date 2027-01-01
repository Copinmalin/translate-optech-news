---
title: 'Bulletin Hebdomadaire Bitcoin Optech #437'
permalink: /fr/newsletters/2027/01/01/
name: 2027-01-01-newsletter-fr
slug: 2027-01-01-newsletter-fr
type: newsletter
layout: newsletter
lang: fr
---
Le bulletin de cette semaine annonce un atelier d'Optech sur la prise en charge, par les portefeuilles, d'une mise à niveau cryptographique,
décrit un projet de BIP pour des champs de signature FROST dans les PSBT, résume une conception d'ecash avec une sortie unilatérale vers
Bitcoin, examine une méthode pour protéger les dépenses contre les ordinateurs quantiques sans soft fork, et renvoie vers un projet de BIP
pour prouver qu'une transaction et son witness se trouvent dans un bloc. Sont également incluses nos rubriques régulières résumant les
propositions et discussions sur la modification des règles de consensus de Bitcoin, annonçant de nouvelles versions et versions candidates,
et décrivant des changements notables dans des logiciels d'infrastructure Bitcoin populaires.

## Nouvelles

- **Atelier Optech sur la prise en charge, par les portefeuilles, d'une mise à niveau cryptographique :** Bitcoin Optech organisera un
  [atelier][qr workshop] en présentiel au [Bitcoin Park][] à Nashville les 26 et 27 janvier 2027. Il s'adresse aux ingénieurs travaillant
  sur des portefeuilles, des dispositifs matériels de signature, des systèmes de conservation, et les bibliothèques sur lesquelles les
  portefeuilles se construisent. Il y sera question d'un type de sortie pay-to-merkle-root (P2MR) proposé avec prise en charge de signatures
  secp521r1 (une courbe elliptique plus grande) et SHRINCS (basées sur le hachage), et il fait suite à de récentes discussions sur plusieurs
  propositions de mise à niveau cryptographique (voir [ci-dessous](#finding-consensus-on-a-cryptography-upgrade)). Les sujets possibles
  incluent la recommandation d'un arbre de scripts par défaut, la dérivation de clés et les sauvegardes, la signature sur des dispositifs
  contraints, les modifications des [PSBT][topic psbt] et des [descripteurs][topic descriptors], le multisig, et la migration des fonds des
  utilisateurs. En raison de la capacité limitée, seuls quelques ingénieurs de chaque entreprise ou projet pourront assister, et les
  supports seront rendus publics par la suite pour ceux qui ne le peuvent pas. Les ingénieurs qui souhaitent assister devraient remplir le
  [formulaire d'inscription][qr workshop form].

- **Projet de BIP pour des champs de signature FROST dans les PSBT :** Jean Pablo a [publié][jp frost ml] sur la liste de diffusion
  Bitcoin-Dev et sur [Delving Bitcoin][jp frost delving] un [projet de BIP][jp frost bip] qui propose trois champs [PSBT][topic psbt] par
  entrée pour la [signature à seuil][topic threshold signature] FROST afin que différentes implémentations puissent signer le même PSBT.
  [BIP445][] spécifie la signature FROST (voir le [Bulletin #435][news435 frost]) mais ne définit aucun champ PSBT. Le projet indique que
  les champs [MuSig2][topic musig] de [BIP373][] ne peuvent pas transporter une session de signature FROST parce que chaque participant
  MuSig2 signe et est identifié par une clé publique, tandis que dans FROST un sous-ensemble de participants signe et que chacun est
  identifié par un entier.

  Les champs du nonce public et de la signature partielle suivent BIP373. Le troisième champ liste les signataires sélectionnés pour une
  entrée, puisque BIP445 permet à un coordinateur de collecter des nonces auprès d'un plus grand nombre de participants que ceux qui
  signeront. Le projet n'a pas d'équivalent au champ de BIP373 pour les clés publiques des participants parce que les signataires FROST
  doivent récupérer le seuil, le nombre de participants et les parts publiques des participants depuis leur propre stockage. Il spécifie la
  signature uniquement pour les dépenses keypath taproot et inclut des vecteurs de test ainsi qu'une implémentation de référence en Python.

- **Ecash avec une sortie unilatérale vers Bitcoin :** m0wer a [publié][licash del] sur Delving Bitcoin un [article][licash paper] et du
  [code][licash repo] pour Licash, une conception d'[ecash][topic ecash] développée avec Adam Gibson. Un émetteur d'ecash, appelé mint,
  donne aux utilisateurs des jetons appelés notes en échange de bitcoin. Les utilisateurs peuvent se payer mutuellement de manière privée
  avec des notes mais doivent normalement faire confiance au mint pour les reconvertir en bitcoin. Licash vise à permettre aux utilisateurs
  de retirer leurs bitcoins même si le mint refuse de coopérer.

  Pour obtenir cette protection, un utilisateur verrouille des bitcoins avec le mint dans un contrat onchain. Le contrat fixe une limite
  supérieure à ce que l'utilisateur peut retirer sans la coopération du mint, et l'utilisateur continue à faire confiance au mint pour tout
  solde au-dessus de cette limite. Il autorise un tel retrait, qui doit se terminer avant l'expiration du contrat.

  Pour retirer de cette manière, l'utilisateur publie onchain une réclamation qui identifie les notes et le montant demandé. Le contrat paie
  ce montant à moins que le mint ne réponde à temps avec un montant inférieur, par exemple parce que certaines notes ont déjà été dépensées.
  L'utilisateur peut accepter le montant inférieur ou le contester. En cas de contestation, le mint doit prouver onchain qu'il ne doit pas
  davantage, ou bien le contrat paie la totalité de la réclamation plus un dépôt du mint. Le portefeuille de l'utilisateur doit être en
  ligne à chaque échéance.

  Licash s'appuie sur Lichen de Gibson (voir le [Bulletin #428][news428 lichen]) et vérifie la preuve du mint à l'aide de [BABE][babe del],
  sans soft fork. Le logiciel fonctionne sur le [signet][topic signet] Mutinynet, et m0wer a demandé des retours.

- **Dépense résistante au quantique sans soft fork :** Benedikt Bünz a [publié][pqsb del] sur Delving Bitcoin un [article][pqsb paper] et du
  [code][pqsb repo] pour _Practical Quantum Safe Bitcoin_ (PQSB), développé avec Ben Fisch et le chercheur pseudonyme gets. On pense que les
  signatures basées sur le hachage (voir le [Bulletin #386][news386 hash sigs]) restent sûres si la cryptographie à courbe elliptique est
  cassée, par exemple par un [ordinateur quantique][topic quantum resistance]. Cependant, un script ne peut pas voir la transaction qu'il
  autorise, de sorte qu'un voleur pourrait copier les secrets révélés dans une dépense en attente vers une transaction différente.

  Des travaux antérieurs comme Binohash (voir le [Bulletin #396][news396 binohash]) ont montré comment lier de tels secrets à une
  transaction spécifique en utilisant l'opcode de vérification de signature de Bitcoin, `OP_CHECKSIG`, dont le résultat dépend du contenu de
  la transaction. Un script PQSB contient les hachages de nombreux nombres secrets. Pour dépenser, le logiciel du propriétaire essaie de
  nombreuses versions de la transaction, en modifiant des détails comme son locktime et son numéro de séquence mais pas le bénéficiaire du
  paiement. Ce processus, appelé _grinding_, s'arrête lorsque des valeurs calculées à partir d'une version tombent près de quelques-uns des
  nombres secrets, et seuls ces quelques-uns sont publiés. D'après l'analyse des auteurs, un voleur qui les verrait devrait essayer bien
  plus de versions pour les faire correspondre à une transaction différente.

  Les auteurs estiment que le grinding prend environ 24 secondes sur un ordinateur portable (contre des heures ou plus de temps GPU pour les
  schémas antérieurs) en utilisant une version de PQSB qui place un script de près de 10 000 octets directement dans une sortie. Les nœuds
  ne relaient pas de telles sorties non standard par défaut, donc ses transactions doivent être envoyées directement à un mineur. Une
  seconde version utilise une sortie P2WSH standard et se relaie normalement, mais elle est plus facile à falsifier tant qu'une dépense
  n'est pas confirmée.

  Chaque adresse ne devrait recevoir qu'un seul paiement, puisque chaque dépense révèle certains de ses secrets. Les dépenses occupent aussi
  plus de 1 000 vbytes. Bünz a [décrit][pqsb stopgap] PQSB comme « une solution provisoire, pas une solution à long terme ».

- **Projet de BIP pour des preuves d'inclusion de transactions witness :** Jean Pablo a [publié][witproof ml] sur la liste de diffusion
  Bitcoin-Dev un [projet de BIP][witproof bip] pour prouver qu'une transaction, y compris son witness, se trouve dans un bloc. Les preuves
  merkle ordinaires ne vérifient que le txid, qui exclut les données witness [segwit][topic segwit] telles que les signatures. Un serveur
  pourrait donc fournir à un client léger un witness modifié et la preuve réussirait quand même. Le projet prouve à la place l'identifiant
  de transaction witness (wtxid), qui change si le witness change. Un développeur Electrum a demandé de telles preuves pour la prise en
  charge LN du portefeuille, et plusieurs projets ont conçu leurs propres formats.

  Jean Pablo a ensuite [proposé][witproof del] de ne conserver qu'un seul des deux formats du projet. Lors de tests sur des blocs du
  mainnet, il avait à peu près la même taille que l'autre pour une transaction et était généralement 30 % plus petit pour dix.

## Changing consensus

_Une nouvelle section mensuelle résumant les propositions et discussions sur la modification des règles de consensus de Bitcoin._

_Remarque : les auteurs et relecteurs de cette section peuvent avoir travaillé sur certaines des propositions qu'elle décrit._

- **Trouver un consensus sur une mise à niveau cryptographique :** Plusieurs propositions prépareraient Bitcoin à une possible compromission
  de secp256k1 (voir *L'urgence d'abandonner secp256k1* ci-dessous) en ajoutant un nouveau type de sortie segwit version 2 et de nouveaux
  schémas de signature. Deux d'entre elles, Waystone et Hashstone, utilisent toutes deux des sorties pay-to-merkle-root (P2MR), ajoutent des
  signatures de P-521 (une plus grande courbe elliptique) et de SHRINCS (un schéma basé sur le hachage), et autorisent des clés uniquement
  secp256k1. Cependant, elles définissent la version de feuille `0xc2` avec des règles différentes pour la manière dont les clés sont typées
  et combinées et pour la limitation de la taille des éléments de pile.

  - **Projets de BIP Waystone :** Les développeurs derrière Waystone ont d'abord [publié][waystone updates] des premiers projets de BIP pour
    [Waystone][waystone draft], [Wayscript][wayscript draft], et les [signatures schnorr sur secp521r1][p521 draft] (P-521). En raison d'un
    désaccord sur la question d'éviter entièrement secp256k1, la proposition permet maintenant aussi des clés qui utilisent uniquement
    secp256k1, ce que sa version précédente omettait. Elle recommande encore fortement que chaque chemin de dépense exige une signature
    P-521 ou SHRINCS. Le projet Waystone propose de remplacer [BIP360][], tout en conservant sa construction de sortie P2MR. Wayscript
    définit les règles pour la version de feuille `0xc2`, utilisée uniquement dans le nouveau type de sortie, et inclut la validation des
    signatures pour [BIP363][bip363] SHRINCS et le projet P-521 décrit ci-dessous. Comme il s'agit de premiers projets, la spécification
    P-521 peut encore changer de manière incompatible, et les vecteurs de test, implémentations de référence, et détails de déploiement pour
    Waystone et Wayscript restent à venir.

    - *Sortie P2MR :* Waystone utilise des sorties [segwit][topic segwit] version 2 qui engagent la racine merkle d'un arbre de scripts,
      sans [keypath][topic taproot], afin que quelqu'un qui casse secp256k1 ne puisse pas contourner les scripts. [Tapscript][topic
      tapscript] (version de feuille `0xc0`) n'est pas inclus car la fonctionnalité de Wayscript en est un sur-ensemble. Les tapscripts
      existants ne peuvent pas être réutilisés tels quels en toute sécurité : une feuille `0xc0` peut être dépensée sans exécuter son
      script, et les clés Wayscript ont besoin de l'octet de type de clé décrit ci-dessous.

    - *Types de clés :* Dans Wayscript, chaque clé publique commence par un octet de type de clé qui indique lequel de secp256k1, P-521, et
      SHRINCS elle utilise, seul ou dans n'importe quelle combinaison, de manière similaire à ce qui est proposé dans
      [CHECKSIGMUX][checksigmux]. Des valeurs non définies sont laissées pour que de futurs soft forks ajoutent des schémas de signature.

    - *Clés hybrides :* Une clé hybride combine deux ou trois clés composantes, exige une signature valide pour chacune, et compte quand
      même comme une seule clé dans les scripts à seuil. Les clés hybrides sont destinées à un signataire unique.

    - *Grands éléments de pile :* Les éléments de pile initiaux peuvent aller jusqu'à 6 000 octets pour accueillir les signatures SHRINCS et
      hybrides, mais seuls `OP_SIZE` et les vérifications de signature peuvent lire des éléments de plus de 520 octets.

    - *Proposition antérieure :* Environ deux semaines avant les projets de BIP, Pieter Wuille a [publié][waystone post] la proposition
      Waystone originale, une version révisée de la conception résumée dans le [Bulletin #435][news435 design], pour le groupe à l'origine
      de cette conception. Elle abandonnait le tripwire obligatoire de cette conception, qui aurait désactivé les chemins de dépense
      utilisant uniquement des courbes elliptiques dès que quelqu'un aurait signé pour une clé publique nothing-up-my-sleeve (NUMS) (une clé
      dont personne n'est connu pour posséder la clé privée), après des critiques, le groupe [notant][waystone tripwire] qu'une migration
      nécessite un consensus et une adoption. Elle ne fournissait pas non plus de type de clé utilisant uniquement secp256k1. Antoine
      Poinsot, l'un des auteurs, a [écrit][poinsot sham] qu'en autoriser un risquait une « migration factice », où les utilisateurs
      passeraient au nouveau type de sortie mais conserveraient un chemin uniquement secp256k1 parce que c'est le plus simple. Anthony Towns
      a [suggéré][towns wallets] de poursuivre le même objectif au moyen de standards de portefeuille, tels que des [descripteurs][topic
      descriptors] pour les vérifications de signatures hybrides mais pas secp256k1 seul. Poinsot a aussi [écrit][poinsot p521] que la
      critique la plus forte de la proposition était que la plus grande partie de l'économie choisirait probablement des clés P-521
      autonomes, faisant de P-521 un risque systémique comme l'est secp256k1 aujourd'hui.

  - **Projet de BIP Hashstone :** James O'Beirne et d'autres avaient précédemment proposé [Hashcover][hashcover del] pour ajouter P2MR et
    SHRINCS, et, deux jours après la proposition Waystone originale, ont [publié][hashstone del] Hashstone, ajoutant P-521 après des
    demandes pour une courbe elliptique plus grande. O'Beirne a [décrit][hashstone philosophy] Hashstone comme le changement minimal
    répondant à une possible défaillance de secp256k1, en soutenant qu'un secp256k1 affaibli pourrait encore être utile, que P2MR était
    utile en soi, et que l'utilisation de SHRINCS ou d'une plus grande courbe ne devrait pas imposer à l'utilisateur des règles sans
    rapport.

    Brandon Black, Eric Voskuil, et O'Beirne ont ensuite publié un [projet][bip c2] qui unifiait Hashstone avec le Post-AI Newly Integrated
    Crypto de libbitcoin ([PANIC][panic news]) en ajoutant une nouvelle version de feuille (`0xc2`) disponible à la fois dans P2TR et P2MR.
    Dans ce projet, les signatures secp256k1, P-521, et SHRINCS partagent un ensemble unique d'opcodes de vérification de signature, la
    feuille `0xc0` reste disponible sans modification dans P2MR, la longueur de clé détermine le type de clé, et un script peut exiger
    n'importe quelle combinaison de clés sans types de clés hybrides explicites, ce qu'O'Beirne a [qualifié][hashstone hybrid] de «
    inutilement compliqué et contraint » dans la proposition Waystone originale. Le projet est accompagné de vecteurs de test et d'une
    implémentation Bitcoin Core.

    Une grande partie de la discussion comparant les deux a eu lieu avant que Waystone n'autorise des clés uniquement secp256k1. 7d5x9 a
    [présenté][fog waystone] la division entre les propositions, en écrivant que si une soudaine et importante perte de sécurité de
    secp256k1 est assez plausible pour qu'on s'y prépare, omettre un chemin uniquement secp256k1 est logique ; le postulat de Hashstone, tel
    que 7d5x9 l'a [décrit][fog hashstone], était qu'aucune faiblesse n'est connue, donc de nouveaux schémas de signature devraient être
    ajoutés tandis que le schéma déjà digne de confiance dans Bitcoin reste disponible même dans de nouvelles sorties. Tim Ruffing, l'un des
    auteurs du projet P-521, a [répondu][fog reply] en faveur de Waystone, écrivant que compter sur le fait que de petits montants soient
    non rentables à attaquer reporte la complexité sur les utilisateurs au lieu de laisser la cryptographie s'en charger.

    - *secp256k1 autonome et choix au moment de la dépense :* O'Beirne a [écrit][hashstone k1] que conserver secp256k1 autonome dans le
      nouveau type de sortie permettait aux protocoles de seconde couche et aux portefeuilles existants d'y migrer tout en ajoutant des
      feuilles de secours. Le mode économique d'O'Beirne consistait en une feuille uniquement secp256k1 plus une autre feuille utilisant
      P-521, SHRINCS, ou les deux. Tant que l'adresse n'est pas réutilisée et que ses clés publiques ne sont pas autrement révélées, les
      dépenses ordinaires peuvent utiliser une signature secp256k1 compacte, l'autre feuille restant disponible si secp256k1 est cassé. Le
      projet Waystone permet maintenant cela aussi, mais le déconseille. Greg Maxwell a [écrit][gm risk] qu'un risque qu'un utilisateur
      comprend et choisit n'est pas un risque systémique, et que restreindre le protocole est la mauvaise manière de résoudre un problème
      d'éducation. Maxwell a aussi [écrit][gm spend] que les portefeuilles ne dépendant pas du partage d'une clé publique étendue pourraient
      détenir plusieurs schémas et en choisir un lors de la dépense selon le risque et le taux de frais du moment. Matt Corallo, l'un des
      auteurs des projets Waystone, a [soutenu][mc keys] que les utilisateurs pourraient se mettre à niveau et se voir dire qu'ils sont en
      sécurité sans prendre les précautions nécessaires pour garder leurs clés publiques privées.

    - *Paramètres par défaut des portefeuilles :* Hugo Nguyen, fondateur de Nunchuk, a [décrit][hugo hs] une maquette précoce avec trois
      niveaux de sécurité. Le paramètre par défaut recommandé exigeait secp256k1 et P-521 pour les dépenses courantes, soit un coût
      d'environ 30 % supérieur à une dépense courante uniquement secp256k1, avec un secours SHRINCS. Un niveau à frais plus faibles
      n'utilisait que secp256k1 pour les dépenses courantes, lui aussi avec un secours SHRINCS, et un niveau à frais plus élevés plaçait les
      trois signatures sur chaque dépense, pour un coût d'environ dix fois supérieur. Les deux premiers dépendaient de l'absence de
      réutilisation d'adresse et du maintien privé de la configuration du portefeuille. Nguyen a noté que P-521 reste une courbe elliptique,
      donc qu'une compromission classique des courbes elliptiques, ou un ordinateur quantique pratique, casse à la fois secp256k1 et P-521.

    - *Clés publiques cachées :* Jordi a [listé][jordi del] les façons dont les clés publiques des portefeuilles, qui sont hachées onchain,
      finissent quand même par devenir connues : clés étendues en watch-only, coordinateurs de dispositifs matériels de signature, exports
      de conservation et de comptabilité, [coinjoin][topic coinjoin], Lightning, et swaps. Les protocoles qui agrègent des clés, s'accordent
      sur des clés partagées, ou vérifient des signatures à l'avance nécessitent une refonte pour garder les clés publiques secrètes.
      Shinobi a [écrit][shinobi del] que les portefeuilles ont besoin d'un moyen d'apprendre les soldes sans clés publiques dans l'une ou
      l'autre proposition, et a publié un projet généré par LLM, basé sur une version antérieure de Hashstone, pour l'export d'adresses
      watch-only et la signature [PSBT][topic psbt] indexée par adresse. Le projet Waystone pointe vers une exposition similaire des clés
      publiques lorsqu'il recommande fortement de ne pas compter sur la dissimulation des clés publiques comme mécanisme de sécurité
      principal.

    - *Limites des éléments de pile :* Le [projet Hashstone][bip c2 assume] permet à la plupart des opcodes d'utiliser des éléments de pile
      allant jusqu'à 6 000 octets, et compte sur les implémentations pour maintenir un faible coût. Sur du matériel sans accélération
      SHA256, un bloc pourrait prendre environ 22 secondes à valider sans ces optimisations, contre [0,31 seconde][bip c2 ref] avec elles.
      Towns a [préféré][towns stack] limiter quels opcodes peuvent utiliser de grands éléments, comme le fait Wayscript. Voskuil a
      [répondu][ev gh] qu'examiner une implémentation pour empêcher le ralentissement est plus simple que maintenir des règles de consensus
      sur de nombreux opcodes.

  - **Tripwires avec adhésion volontaire :** Au lieu d'un tripwire obligatoire, plusieurs propositions permettraient aux utilisateurs d'en
    choisir un. Dans [Hashcover and beyond][bb beyond], Brandon Black a proposé trois soft forks distincts ; le troisième ajoutait un
    tripwire auquel des clés individuelles pouvaient adhérer. Dépenser une feuille NUMS pour un type de clé déclenchait ce type, après quoi
    les clés de ce type ayant adhéré ne vérifieraient plus jamais. Miguel Medeiros a [publié][freestone del] Freestone, qui ajoute un
    tripwire optionnel à Hashstone, et [Stonehedge][stonehedge del] de shafemtol a ajouté secp256k1 autonome à la proposition Waystone
    originale avec un tripwire qui pouvait être contourné au moment de la dépense.

    Jeremy Rubin a [proposé][utxo del] `OP_UTXOEXISTS`, qui permettrait à un script de vérifier qu'une sortie particulière n'a toujours pas
    été dépensée. En l'utilisant, quelqu'un pourrait créer une sortie, appelée _canary_, qui ne peut être dépensée qu'en cassant un schéma
    de signature particulier. Les utilisateurs qui adhèrent ajouteraient une vérification du canary à leur chemin de dépense correspondant,
    lequel cesserait de fonctionner une fois le canary dépensé. Le [SCRAM][scram del] de Towns fonctionne de manière similaire mais liste
    les sorties dans la transaction elle-même, rendant les dépendances visibles sans exécuter de scripts. Avec l'une ou l'autre approche,
    une transaction valide [pourrait plus tard devenir invalide][utxo reply], bien que Rubin ait [soutenu][utxo rubin] que, si les
    dépendances sont rendues explicites, ce ne serait pas pire qu'une réorganisation.

  - **Langage RegScript :** Jeremy Rubin a [publié][reg del] une alpha de RegScript, un langage basé sur des registres avec une mémoire de
    travail fixe, comme nouvelle version de feuille P2MR, et a publié le même design sur la [liste de diffusion][reg ml]. Rubin a cité
    [Great Script Restoration][news434 gsr] et [Simplicity][topic simplicity] comme inspirations, et recherche des retours et de la
    relecture.

  - **Soft fork Golditree :** Maxim Orlovsky a [publié][gold del] un ensemble de projets de BIP, appelé [Golditree][gold site], pour un type
    de sortie segwit version 2 alternatif. Comme P2MR, ses sorties n'engagent que vers un arbre de scripts. Au lieu de P-521, il ajoute des
    signatures schnorr sur Decaf448, qui est construit sur une grande courbe elliptique différente. Les signatures basées sur le hachage
    sont laissées à un soft fork ultérieur, en partant de l'hypothèse que des ordinateurs quantiques capables de casser les courbes
    elliptiques n'arriveront pas à court terme.

- **Signatures P-521 :** Olaoluwa Osuntokun a [publié][p521 del] sur Delving Bitcoin une bibliothèque expérimentale, libp521, pour les
  signatures schnorr, la dérivation de style [BIP32][topic bip32], et [MuSig2][topic musig] sur la courbe NIST secp521r1 (P-521). Tim
  Ruffing, Pieter Wuille, et Osuntokun ont maintenant publié un [projet de BIP][p521 draft] pour les signatures schnorr P-521 en parallèle
  des projets Waystone. Il spécifie des clés publiques de 66 octets et des signatures de 131 octets, plutôt que le format de 132 octets
  utilisé par libp521 et le projet Hashstone. Contrairement à [BIP340][], il n'utilise pas d'encodages [x-only][topic x-only public keys] :
  les clés publiques et le point de nonce incluent un bit de parité pour identifier le point complet.

  Le challenge de signature est la sortie 256 bits de SHA256, beaucoup plus courte que les scalaires de 521 bits. L'une des deux
  multiplications scalaires dans la vérification peut donc utiliser un nombre de 256 bits, et le schéma spécifie aussi la vérification par
  lot, ce qui améliore les performances. Le BIP vise 128 bits de sécurité classique comme BIP340 ; la plus grande courbe fournit une marge
  face aux progrès de la cryptanalyse des courbes elliptiques plutôt qu'un niveau de sécurité plus élevé. Il inclut des vecteurs de test,
  une implémentation de référence en Python, et des spécifications formelles qui n'ont pas été relues manuellement.

  Le message d'Osuntokun notait que parce que la sortie HMAC de 64 octets de [BIP32][] est trop petite pour contenir un scalaire de 66
  octets, la dérivation de style BIP32 doit changer. Le projet indique que des protocoles multipartites tels que MuSig2 et FROST peuvent
  être adaptés, mais note que leurs preuves de sécurité peuvent supposer un hachage de challenge qui se projette sur l'ensemble du groupe
  scalaire et doivent être réexaminées ; aucune attaque concrète exploitant cette différence n'est connue.

  Sur la liste de diffusion Bitcoin-Dev, Osuntokun a [soutenu][p521 ml] le passage à une plus grande courbe elliptique en parallèle d'une
  signature [post-quantique][topic quantum resistance], afin que MuSig2, la [signature à seuil][topic threshold signature], et les
  [signatures adaptatrices][topic adaptor signatures] puissent continuer à être utilisées.

  Dans Wayscript, une vérification P-521 coûte 131 unités du budget d'opérations de signature par entrée (contre 50 pour secp256k1),
  conformément à la taille de sa signature en octets. Sans vérification par lot, la vérification de signature dans un bloc rempli de
  vérifications P-521 prend plus de temps que dans le pire cas actuel. Le projet Wayscript accepte cette augmentation afin que chaque
  signature P-521 paie sa propre vérification, et note que la vérification par lot peut ramener le pire cas de vérification de signature au
  niveau actuel sans modification du consensus.

- **Signatures SHRINCS et portefeuilles :** La discussion sur SHRINCS, le schéma basé sur le hachage de [BIP363][bip363] (voir le [Bulletin
  #421][news421 shrincs] et l'analyse de sécurité dans le [Bulletin #434][news434 shrincs]), s'est poursuivie au sujet de la taille de ses
  signatures et de la question de savoir si un chemin avec état a sa place dans le consensus. Une signature avec état peut être aussi petite
  que 548 octets lorsque le signataire peut stocker et mettre à jour de manière fiable un compteur. Les signatures sans état sous la même
  clé publique font 5 777 octets et n'ont besoin d'aucun compteur. Le chemin avec état peut permettre des falsifications lorsqu'une même clé
  à usage unique signe deux messages différents.

  Dustin Ray, d'Anchorage, a [soutenu][stateful ml] que s'appuyer sur un compteur convient mal aux signataires Bitcoin. Les signataires
  copient et restaurent routinièrement leur état : une deuxième machine, une restauration cloud, une machine virtuelle clonée, la même seed
  sur deux appareils, ou un crash entre la signature et la sauvegarde du compteur. Le secours sans état ne résout cela que lorsque le
  portefeuille sait que son état manque ou est erroné. Un portefeuille cloné a un état, mais il pourrait être le mauvais. Parce que la
  signature avec état est moins chère, Ray s'attend à ce que les portefeuilles l'utilisent, y compris des logiciels qui ne le devraient pas.
  Ray préférerait voir les efforts se porter sur des signatures sans état plus petites, mais a ensuite [écrit][ray stateful] que les nœuds
  LN qui traitent déjà un rollback comme fatal sont les bons utilisateurs pour la signature avec état. Dans une discussion précédente,
  Pieter Wuille a [écrit][wuille backup] que la signature avec état est inadaptée à la très grande majorité des portefeuilles, a décrit la
  conception du [Bulletin #435][news435 design] comme une « migration vers secp521r1, avec sauvegardes SHRINCS », et ne s'est pas opposé à
  supprimer le chemin avec état tout en considérant aussi qu'il est défendable de le conserver.

  Jonas Nick a [répondu][nick stateful] à Ray que le chemin avec état pourrait rendre la [signature à seuil][topic threshold signature]
  beaucoup plus pratique. Un [prototype][shrincs mpc] de Paul Gerhart a produit une signature sans état conjointement entre quatre parties
  en 152 secondes, en supposant qu'au moins trois soient honnêtes. Nick n'a pas vu de protocole pratique sans état offrant une sécurité
  contre une majorité malhonnête à la fois pour la génération de clés et la signature.

  arbedout a [décrit][crabs del] CRABS, une conception qui permet à des groupes choisis de signataires de produire une signature SHRINCS
  ordinaire sous une seule clé publique, sans changement dans la vérification. Elle s'appuie sur un schéma antérieur qui nécessite un dealer
  de confiance pour distribuer le matériel de clé, et remplace le dealer par un calcul multipartite lors de l'initialisation de la clé, de
  sorte que la signature avec état courante reste relativement peu coûteuse. Le travail actuel suppose une majorité honnête durant cette
  initialisation, et le message ne considère pas comme résolue la récupération sans état. Un schéma [connexe][prawns reply] de signature à
  seuil pour des signatures basées sur le hachage, [PRAWNS][prawns paper], permet à tout quorum autorisé de signer en utilisant le même
  ensemble de clés à usage unique au lieu de préparer des clés séparées pour chaque groupe, mais exige que deux quorums quelconques
  partagent au moins un signataire honnête pour empêcher la réutilisation de clé.

  Faycal a [décrit][faycal del] une réorganisation de la structure interne des signatures sans état de SHRINCS afin de les rendre environ 11
  % plus petites (5 131 octets au lieu de 5 777), tout en réduisant légèrement le travail nécessaire pour générer les clés, signer, et
  vérifier. Une analyse complète de sécurité de ce changement n'a pas encore été menée à bien.

  Une clé SHRINCS restaurée depuis une sauvegarde ne peut [produire que][fruits del] les signatures sans état plus grandes de 5 777 octets,
  puisque son compteur de signature ne doit pas être sauvegardé. Sjors Provoost a [publié][sjors sub] un projet pour des sous-comptes de
  récupération, afin qu'une seule seed puisse conserver un chemin avec état après une restauration. Un appareil restauré ne signe avec état
  que dans un nouveau sous-compte qui lui est propre, et signe sans état partout ailleurs.

- **Descripteurs `mr()` pour pay-to-merkle-root :** Jean Pablo a [publié][mr ml] un [projet de BIP][mr bip] pour un [descripteur de script
  de sortie][topic descriptors] `mr()` pour le P2MR de [BIP360][]. Il prend un arbre de scripts [BIP386][] et aucune clé interne, et la
  racine merkle est le programme de witness. Un arbre peut être une feuille unique, parce que BIP360 ne fait plus d'un arbre de profondeur
  zéro une sortie que n'importe qui peut dépenser. BIP386 n'a pas de syntaxe pour les versions de feuille autres que celle par défaut
  (`0xc0`), donc décrire les feuilles `0xc2` dans les projets Waystone ou Hashstone nécessitera une extension. José Airosa a
  [répondu][airosa mr] avec un projet dans lequel les types de clés dans une feuille déterminent sa version, de sorte qu'une feuille
  contenant une clé SHRINCS utilise une version différente de celle n'ayant que des clés secp256k1.

  Jean Pablo a aussi [publié][p2mr psbt del] un [projet de BIP][p2mr psbt bip] séparé qui ajoute des champs [PSBT][topic psbt] pour les
  scripts de feuille et les signatures P2MR, après avoir constaté que plusieurs analyseurs existants rejettent certaines entrées P2MR
  transportées dans les champs taproot. Le projet ne couvre que les clés x-only de 32 octets.

- **L'urgence d'abandonner secp256k1 :** Tim Ruffing a [publié][ruffing urgent] sur Delving Bitcoin un argument en faveur d'un abandon
  rapide de secp256k1 par Bitcoin, après que deux laboratoires d'IA ont affirmé avoir trouvé des faiblesses dans une cryptographie largement
  utilisée sans publier de détails (voir le [Bulletin
  #435][news435 design]). Ruffing
  considère plausible qu'il existe une attaque grave ne nécessitant pas d'ordinateur quantique, qu'elle puisse s'améliorer, et qu'elle ne
  nécessite un grand calcul qu'une seule fois, après quoi casser chaque clé serait peu coûteux. Si casser une clé est aussi rapide, cacher
  une clé publique derrière un hachage pourrait ne pas aider, parce qu'un attaquant pourrait dériver la clé privée avant qu'une dépense ne
  soit confirmée. Ruffing a également écrit que la première preuve publique d'une telle attaque pourrait être son utilisation contre de
  vraies clés. Pieter Wuille a [approuvé][wuille urgent], soulignant que toute attaque plus rapide que les meilleures attaques génériques
  signifierait que les courbes elliptiques ont une structure exploitable, donc que de meilleures attaques suivraient probablement. Sjors
  Provoost n'était [pas convaincu][provoost urgent] que les déclarations publiques exigent d'agir rapidement.

- **Délégation inter-entrées, compression de scripts, et `SIGHASH_NOFEE` :** Jeremy Rubin a formulé plusieurs propositions supplémentaires
  destinées à améliorer l'espace de bloc et la gestion des frais avec des schémas de signature plus grands.

  - *Délégation d'entrée :* Rubin a [proposé][cisa ml] dans un [projet de BIP][cisa bip] de permettre à une entrée P2MR d'en autoriser
    d'autres dans la même transaction, afin qu'une grande signature post-quantique n'ait pas à être répétée pour chaque entrée. Rubin a
    ensuite [nommé][rubin cigar] cette technique Cross Input Grouped Authentication Reuse (CIGAR). Des entrées sans rapport, comme celles
    d'un coinjoin, ne peuvent pas partager une signature. Abubakar Sadiq Ismail a [répondu][ismail cisa] que, dans sa forme la plus simple,
    dépenser de cette manière peut permettre à d'autres de lier les sorties d'un portefeuille, y compris celles qui ne sont pas encore
    dépensées, et Rubin a esquissé une version spéculative qui utiliserait des preuves à divulgation nulle de connaissance pour cacher
    quelle entrée en autorise une autre.

  - *Compression :* Rubin a [proposé][compress ml] une compression LZ4 optionnelle des scripts tapleaf dans un witness P2MR, en la proposant
    maintenant parce qu'elle est plus efficace comme partie d'un changement de type de sortie que comme version de feuille ultérieure.

  - *NOFEE :* Rubin a également [proposé][nofee del] que les signatures engagent explicitement les frais de transaction par défaut, avec un
    indicateur de hachage de signature (sighash) `SIGHASH_NOFEE` pour conserver le comportement actuel. Rubin a soutenu que cela rend à la
    fois les signatures anyone-can-pay et la gestion des frais par les portefeuilles plus sûres et fonctionne avec les [ancres
    éphémères][topic ephemeral anchors].

## Mises à jour et versions candidates

_Nouvelles versions et versions candidates pour des projets d'infrastructure Bitcoin populaires. Veuillez envisager de mettre à niveau vers
les nouvelles versions ou d'aider à tester les versions candidates._

- [Bitcoin Core 32.2][], [31.4][Bitcoin Core 31.4], et [30.6][Bitcoin Core 30.6] sont des versions de maintenance de l'implémentation de
  nœud complet prédominante. Toutes trois incluent un correctif complémentaire au correctif de la vulnérabilité d'épuisement mémoire décrite
  dans le [Bulletin
  #429][news429 tcp]. Sur certaines plateformes, des données urgentes TCP d'un pair
  pouvaient encore amener un nœud à vérifier de manière répétée une connexion inactive. La version 32.2 corrige également un bogue qui
  pouvait exiger une réindexation complète sur des nœuds élagués utilisant [assumeUTXO][topic assumeutxo] avec `-blockfilterindex` ou
  `-coinstatsindex` (voir le [Bulletin #435][news435 index]). Elle réduit l'utilisation de mémoire pour les witnesses de transaction (voir
  le [Bulletin
  #434][news434 witness]) et rétablit [PSBT][topic psbt]v0 pour les
  transactions non signées et les augmentations de frais exportées depuis l'interface graphique. Les logiciels de signature externes
  configurés avec `-signer` doivent toujours prendre en charge PSBTv2 (voir le [Bulletin
  #430][news430 psbt]).

- [Core Lightning 26.12][] est une version majeure de cette implémentation populaire de nœud LN. Elle ajoute la commande `lightning-hsmtool
  recoverhtlc` pour aider les utilisateurs à récupérer des sorties [HTLC][topic htlc] après la perte de l'état d'un canal (voir le [Bulletin
  #432][news432 recoverhtlc]). Un nouveau paramètre `maxparts` pour `xpay` limite le nombre de parties d'un [paiement multipath][topic
  multipath payments] pouvant être en vol simultanément. La version corrige également des vulnérabilités dans le [splicing][topic splicing],
  le [dual funding][topic dual funding], et les contrôles d'accès. La version 26.06.11 a été la première de la série 26.06 à inclure les
  mêmes correctifs de sécurité ; la 26.06.12, décrite ci-dessous, est maintenant la plus récente. Le projet recommande fortement la mise à
  niveau.

- [Core Lightning 26.12.1][] et [26.06.12][Core Lightning 26.06.12] sont des versions de maintenance qui corrigent deux problèmes liés au
  redémarrage d'un nœud. Si un canal fermé était encore en cours de résolution onchain, le nœud pouvait consommer une quantité excessive de
  mémoire et de temps CPU et cesser de répondre. Un canal ouvert à l'aide du protocole original à financeur unique pouvait rester
  inutilisable si le premier message `channel_ready` du pair arrivait après le redémarrage et que la transaction de financement était trop
  ancienne pour le rescan de démarrage. Les deux problèmes sont résolus au premier redémarrage après mise à niveau, sans modification
  manuelle de la base de données.

- [Eclair v0.14.10][] est une version de sécurité de cette implémentation de nœud LN. Un pair chargé de payer les frais de la transaction
  d'engagement pouvait exploiter un dépassement d'entier pour faire accepter à Eclair un HTLC d'une valeur supérieure à la capacité du
  canal. Une fois qu'Eclair avait révoqué son engagement précédent, il ne disposait d'aucune transaction d'engagement valide avec laquelle
  réclamer son solde onchain. Le solde négatif enregistré dans la base de données du canal empêchait aussi Eclair de redémarrer. Un autre
  dépassement pouvait amener un [nœud trampoline][topic trampoline payments] à ouvrir ou [splice][topic splicing] un canal avec un
  portefeuille en aval pour un paiement qu'il ne pouvait pas relayer, laissant les HTLC entrants en attente jusqu'à ce que le pair en amont
  ferme le canal de force. La version corrige également un dépassement dans la construction interactive de transaction. Le projet recommande
  fortement la mise à niveau.

- [LND v0.22.0-beta][] est une version majeure de cette implémentation populaire de nœud LN. Les nœuds utilisant le backend SQL natif de LND
  peuvent désormais choisir de recevoir des paiements via des [offres BOLT12][topic offers] (voir le [Bulletin
  #435][news435 offers]). LND ne peut pas encore payer les offres. Tous les
  nœuds SQL natifs ont besoin de deux nouvelles tables, `offers` et `bolt12_invoices`, même si les offres sont désactivées. Les opérateurs
  qui ignorent les migrations automatiques doivent créer les deux tables avant de démarrer LND. Les nœuds SQL natifs [ne peuvent pas
  rétrograder en toute sécurité][lnd 0.22 database] vers 0.21.x. Séparément, de nouveaux portefeuilles onchain peuvent utiliser directement
  SQLite ou PostgreSQL. LND ne peut pas convertir automatiquement les portefeuilles clé-valeur existants vers ce format. Les deux pairs
  doivent maintenant prendre en charge les [sorties d'ancre][topic anchor outputs] pour ouvrir un canal (voir le [Bulletin #434][news434
  anchors]). Les canaux existants static remote key et legacy restent utilisables.

- [Rust Bitcoin 0.32.103][] est une version de maintenance de cette bibliothèque pour manipuler les structures de données Bitcoin.
  Lorsqu'une transaction coinbase inclut un engagement witness, la bibliothèque vérifie désormais la valeur réservée witness de 32 octets
  exigée par [BIP141][] même si aucune autre transaction du bloc n'utilise [segwit][topic segwit] (voir Le [Bulletin #408][news408
  witness]). Elle corrige aussi le calcul de la difficulté lorsque le dernier bloc d'une période d'ajustement a un horodatage antérieur à
  celui du premier.

- [BTCPay Server 2.5.1][] est une version de maintenance de ce processeur de paiement auto-hébergé. Pour exécuter un rapport intégré, les
  utilisateurs et les clés API ont maintenant besoin d'une permission sur les données sous-jacentes ainsi que d'une permission pour
  consulter les rapports. Les commerçants devraient revoir les rôles et clés API qu'ils utilisent pour les rapports. L'API Greenfield
  retient la préimage de chaque facture LN jusqu'à ce que cette facture soit payée. Lors de la création de factures, BTCPay Server ignore
  désormais les URL de notification fournies par les Pay Buttons ou les requêtes non authentifiées vers son API compatible BitPay. Les
  commerçants qui dépendent de ces notifications devraient utiliser les webhooks de magasin ou authentifier leurs requêtes à l'API BitPay.

## Changements notables dans le code et la documentation

_Changements récents notables dans [Bitcoin Core][bitcoin core repo], [Core Lightning][core lightning repo], [Eclair][eclair repo],
[LDK][ldk repo], [LND][lnd repo], [libsecp256k1][libsecp256k1 repo], [Hardware Wallet Interface (HWI)][hwi repo], [Rust Bitcoin][rust
bitcoin repo], [BTCPay Server][btcpay server repo], [BDK][bdk repo], [Bitcoin Improvement Proposals (BIPs)][bips repo], [Lightning
BOLTs][bolts repo], [Lightning BLIPs][blips repo], [Bitcoin Inquisition][bitcoin inquisition repo], et [BINANAs][binana repo]._

- [Bitcoin Core #37036][] corrige un bogue qui pouvait amener des phrases de passe de portefeuille et des clés privées à être écrites dans
  `debug.log`. Depuis Bitcoin Core 32.1, `bitcoin-cli` utilise par défaut la communication inter-processus (IPC) lorsque le nœud est démarré
  avec `-ipcbind` (voir Le [Bulletin #399][news399 ipc]). Auparavant, activer la journalisation trace pour l'IPC enregistrait le contenu de
  chaque requête et réponse, y compris les phrases de passe passées au RPC `walletpassphrase` et les clés privées passées au RPC
  `signrawtransactionwithkey`. Bitcoin Core n'enregistre désormais plus que le type de chaque appel IPC. Des paramètres génériques de
  dépannage tels que `-debug=1 -loglevel=trace` activaient aussi cette journalisation, de sorte que les utilisateurs qui ont exécuté
  `bitcoin-cli` via IPC avec eux devraient vérifier `debug.log` à la recherche de secrets avant de le partager.

- [Bitcoin Core #36481][] ajoute un RPC `rebroadcastwallettx` qui permet aux utilisateurs de rediffuser manuellement une transaction non
  confirmée du portefeuille en spécifiant son txid. Les utilisateurs peuvent aussi faire un clic droit sur une transaction dans l'interface
  graphique et sélectionner *Rediffuser la transaction*. Auparavant, rediffuser manuellement une transaction exigeait de récupérer sa
  représentation hexadécimale brute et de la passer au RPC `sendrawtransaction`. La rediffusion peut [révéler][topic transaction origin
  privacy] à des pairs que le nœud appartient soit au dépensier, soit au destinataire de la transaction (voir le [Bulletin #434][news434
  rebroadcast]).

- [BIPs #2389][] met à jour [BIP375][], qui spécifie comment envoyer des [silent payments][topic silent payments] à l'aide de [PSBT][topic
  psbt] (voir le [Bulletin
  #337][news337 bip375]), afin d'autoriser `SIGHASH_DEFAULT` pour les entrées
  [taproot][topic taproot]. Auparavant, BIP375 exigeait que toutes les entrées utilisent `SIGHASH_ALL` pour empêcher des modifications
  ultérieures des entrées ou des sorties de la transaction qui pourraient invalider les scripts de sortie de silent payment calculés. Le
  `SIGHASH_DEFAULT` de taproot fournit les mêmes garanties tout en économisant un octet par signature. La spécification précise également
  que les signataires doivent vérifier le type de sighash des signatures existantes en plus du champ `PSBT_IN_SIGHASH_TYPE`.

- [Core Lightning #9846][] reporte des dizaines de correctifs des versions 26.12 et 26.06.11 vers la branche master, dont deux liés à
  l'application onchain. L'un corrige un bogue qui amenait CLN à fournir à des [watchtowers][topic watchtowers] des [transactions de
  pénalité][topic ln-penalty] invalides lorsque les contreparties d'un canal spécifiaient des valeurs `to_self_delay` différentes. Un autre
  garantit que CLN continue à surveiller les sorties [HTLC][topic htlc] sortantes lors de la fermeture unilatérale d'un pair même lorsque
  leur récupération coûterait davantage en frais que leur valeur. Si le pair réclame une telle sortie, CLN peut extraire la préimage et
  l'utiliser pour régler le HTLC entrant correspondant.

- [LDK #5847][] corrige une fuite de confidentialité qui permettait à un pair de déterminer si un nœud possédait un [canal non
  annoncé][topic unannounced channels] particulier. Auparavant, lorsqu'un pair envoyait un message `channel_update` contenant un identifiant
  court de canal (SCID) inconnu, LDK l'ignorait silencieusement. Cependant, si le SCID correspondait à un canal non annoncé et que
  l'expéditeur n'était pas sa contrepartie, LDK renvoyait un message d'erreur contenant l'identifiant complet du canal. LDK ignore
  maintenant silencieusement les deux cas. LDK avait précédemment corrigé une fuite de confidentialité similaire impliquant le relais de
  [messages onion][topic onion messages] (voir le [Bulletin
  #429][news429 ldk5314]).

- [LDK #5248][] et [LND #11778][] améliorent la gestion des sauts factices sur les [chemins de paiement aveuglés][topic rv routing]. Les
  destinataires peuvent ajouter des sauts factices pour masquer leur distance au nœud d'introduction (voir le [Bulletin #389][news389
  dummy]). LDK remplit désormais les charges utiles de tous les sauts intermédiaires à la même longueur avant de les chiffrer, empêchant les
  payeurs d'utiliser des différences de longueur de charge utile pour distinguer les sauts factices des vrais. LDK a précédemment corrigé
  une fuite de confidentialité similaire affectant les [messages onion][topic onion messages] (voir le [Bulletin #427][news427 dummy]).
  Séparément, LND fixe désormais à zéro les frais de transfert des sauts factices. Auparavant, les payeurs payaient des frais
  supplémentaires pour ces sauts, que les destinataires conservaient comme trop-perçu.

- [LND #11739][] ajoute une option de configuration `invoices.usestatuspendingsettle` pour exposer le nouvel état de facture et
  d'[HTLC][topic htlc] `PENDING_SETTLE` ainsi que l'état HTLC `FAILED` via l'interface RPC (voir le [Bulletin #432][news432 settle]). Afin
  de maintenir la compatibilité avec les applications existantes, l'option est désactivée par défaut. À la place, LND signale les factures
  et HTLC en attente de règlement comme `ACCEPTED` et les HTLC échoués comme `CANCELED`. Le RPC `SubscribeSingleInvoice` ignore aussi les
  mises à jour intermédiaires d'attente de règlement sauf si l'option est activée.

- [LND #10889][] supprime l'indicateur `--sat_per_byte` de `lncli`, qui était obsolète depuis la version 0.13.0 au profit de
  `--sat_per_vbyte`. Les RPC `SendCoins`, `SendMany`, `OpenChannel`, `OpenChannelSync`, `CloseChannel`, et `BumpFee` renvoient maintenant
  une erreur si le champ `sat_per_byte` est défini à une valeur non nulle. Les applications devraient utiliser `sat_per_vbyte` à la place.
  Les deux champs exprimaient déjà des taux de frais en sat/vbyte, donc aucune conversion numérique n'est nécessaire.

- [LND #10584][] et [#11786][lnd #11786] améliorent l'interopérabilité [PSBT][topic psbt]. Le premier permet au RPC `FinalizePsbt`
  d'utiliser des chemins de dérivation [BIP32][] pour signer des entrées dépensant des sorties qui ne sont pas suivies dans la base de
  données UTXO du portefeuille, comme des sorties [multisig][topic multisignature] P2WSH. Le RPC `SignPsbt` vérifie désormais tous les
  chemins de dérivation associés à chaque entrée et évite d'ajouter des signatures en double. Le second corrige un bogue dans LND
  v0.22.0-beta où le RPC `FundPsbt` inversait l'ordre des octets de l'empreinte de la clé maître pour les sorties de monnaie taproot
  nouvellement créées, ce qui pouvait empêcher des signataires externes de les reconnaître comme monnaie.

- [LND #11883][] corrige un bogue où un pair qui cessait de répondre aux requêtes gossip sans se déconnecter pouvait bloquer la
  synchronisation initiale des [annonces de canaux][topic channel announcements]. En attendant l'achèvement de la synchronisation, LND ne
  demandait pas de mises à jour d'informations de routage à d'autres pairs avant la prochaine tentative de synchronisation planifiée,
  jusqu'à une heure plus tard par défaut. LND passe maintenant à un autre pair éligible si une requête ne progresse pas pendant cinq
  minutes. LND avait précédemment corrigé un problème similaire impliquant des réponses invalides ou surdimensionnées (voir le [Bulletin
  #425][news425 gossip]).

{% include snippets/recap-ad.md when="2027-01-05 17:30" %}
{% include references.md %}
{% include linkers/issues.md v=2 issues="37036,36481,2389,9846,5847,5248,11778,11739,10889,10584,11786,11883" %}
[qr workshop]: /en/workshops/#wallet-workshop
[bitcoin park]: https://bitcoinpark.com/
[qr workshop form]: https://docs.google.com/forms/d/e/1FAIpQLSch2rngo9uDuupxGNVKRrQDpESzTjcipPkNXv5dhk0JeKwGPQ/viewform
[jp frost ml]: https://groups.google.com/g/bitcoindev/c/oNNtHhP3X58
[jp frost delving]: https://delvingbitcoin.org/t/bip-draft-psbt-fields-for-bip-445-frost-signing/3720
[jp frost bip]: https://github.com/jeanpablojp/bips/blob/frost-psbt/bip-frost-psbt.mediawiki
[news435 frost]: /fr/newsletters/2026/12/11/#bips-2070
[licash del]: https://delvingbitcoin.org/t/licash-ecash-with-a-unilateral-exit-to-bitcoin/3742
[licash paper]: https://github.com/lichenbtc-org/licash/blob/5c81a14307ae131188163e97e212a219792b5b9e/paper/licash.pdf
[licash repo]: https://github.com/lichenbtc-org/licash
[babe del]: https://delvingbitcoin.org/t/variable-payout-amounts-for-babe-as-applied-to-lichen/2963
[news428 lichen]: /fr/newsletters/2026/10/23/#sorties-a-confiance-minimisee-depuis-une-couche-2-a-emetteur-unique
[pqsb del]: https://delvingbitcoin.org/t/practical-quantum-safe-bitcoin/3228
[pqsb paper]: https://github.com/EspressoSystems/PQSB/blob/main/Paper/introspection-pqsb.pdf
[pqsb repo]: https://github.com/EspressoSystems/PQSB
[pqsb stopgap]: https://delvingbitcoin.org/t/practical-quantum-safe-bitcoin/3228/3
[news386 hash sigs]: /fr/newsletters/2026/01/02/#signatures-basees-sur-le-hachage-pour-le-futur-post-quantique-de-bitcoin
[news396 binohash]: /fr/newsletters/2026/03/13/#fonction-de-hachage-resistante-aux-collisions-pour-le-script-bitcoin
[witproof ml]: https://groups.google.com/g/bitcoindev/c/TRghxgpNc94
[witproof bip]: https://github.com/jeanpablojp/bips/blob/witness-inclusion-proofs/bip-witness-inclusion-proofs.md
[witproof del]: https://delvingbitcoin.org/t/witness-transaction-inclusion-proofs-keeping-one-format/3886

[p521 del]: https://delvingbitcoin.org/t/exploring-p-521-for-bitcoin-bip-32-schnorr-and-musig2/3723
[p521 ml]: https://groups.google.com/g/bitcoindev/c/jDDOx4V9ABo/m/5tt6zdJGCQAJ
[bip c2]: https://github.com/bitcoin-hashstone/bips/blob/hashstone/bip-tapscript-c2.md
[bip c2 assume]: https://github.com/bitcoin-hashstone/bips/blob/hashstone/bip-tapscript-c2.md#implementation-assumption
[bip c2 ref]: https://github.com/bitcoin-hashstone/bips/blob/hashstone/bip-tapscript-c2.md#reference-implementation
[bip363]: https://github.com/bitcoin/bips/pull/2407
[news421 shrincs]: /fr/newsletters/2026/09/04/#bip-preliminaire-shrincs
[news434 gsr]: /fr/newsletters/2026/12/04/#tapleaf-0xc2-et-la-grande-restauration-de-script
[news434 shrincs]: /fr/newsletters/2026/12/04/#analyse-de-securite-de-shrincs
[stateful ml]: https://groups.google.com/g/bitcoindev/c/4jDUWQndNT8/m/gbqnFpM7AAAJ
[ray stateful]: https://groups.google.com/g/bitcoindev/c/4jDUWQndNT8/m/P8TpxbtdAAAJ
[wuille backup]: https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/225
[nick stateful]: https://groups.google.com/g/bitcoindev/c/4jDUWQndNT8/m/5SllAiroAAAJ
[shrincs mpc]: https://github.com/pGerhart/SHRINCS-MPC
[crabs del]: https://delvingbitcoin.org/t/crabs-an-idea-for-dealerless-coalition-signatures-for-shrincs/3754
[prawns reply]: https://delvingbitcoin.org/t/crabs-an-idea-for-dealerless-coalition-signatures-for-shrincs/3754/4
[prawns paper]: https://eprint.iacr.org/2026/2142
[faycal del]: https://delvingbitcoin.org/t/reducing-the-stateless-shrincs-signature-size-constructions-trade-offs-and-open-research/3454#p-9767-h-11-mixed-layers-646-bytes-smaller-and-lower-across-all-measured-costssup2sup-2
[fruits del]: https://delvingbitcoin.org/t/deriving-shrincs-keys-from-a-bip39-seed-phrase/3583
[sjors sub]: https://delvingbitcoin.org/t/shrincs-subaccounts-for-stateful-signatures-after-a-seed-restore/3666
[mr ml]: https://groups.google.com/g/bitcoindev/c/4SIcEyQyOAM/m/ksuWaKLbCAAJ
[airosa mr]: https://groups.google.com/g/bitcoindev/c/4SIcEyQyOAM/m/xqbaWWmZCQAJ
[mr bip]: https://github.com/jeanpablojp/bips/blob/mr-descriptors/bip-mr.mediawiki
[p2mr psbt del]: https://delvingbitcoin.org/t/bip-draft-p2mr-fields-for-psbt/4051
[p2mr psbt bip]: https://github.com/jeanpablojp/bips/blob/00c46952accbf8228766054ecb7c7bf4f3bf8a46/bip-p2mr-psbt.mediawiki
[ruffing urgent]: https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
[wuille urgent]: https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/29
[provoost urgent]: https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/85
[news435 design]: /fr/newsletters/2026/12/11/#conception-d-une-mise-a-niveau-de-la-cryptographie-de-bitcoin
[waystone updates]: https://delvingbitcoin.org/t/waystone-updates/4108
[waystone draft]: https://github.com/BitcoinWaystone/bips/pull/2
[wayscript draft]: https://github.com/BitcoinWaystone/bips/pull/1
[p521 draft]: https://github.com/BitcoinWaystone/bips/pull/3
[checksigmux]: https://github.com/pqc-workgroup/CHECKSIGMUX/blob/ae38afd094107eb123dd9c947f541d47a7c3be413029e9520d0975c62ff2df18/leaf-version-0xc2.mediawiki
[waystone post]: https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789#p-10792-proposal-2
[waystone tripwire]: https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789#p-10792-tripwire-1
[hashstone del]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835
[hashstone philosophy]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835#p-10999-philosophy-1
[hashstone hybrid]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835#p-10999-familiar-verification-opcodes-5
[hashstone k1]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835#p-10999-standalone-secp256k1-4
[fog waystone]: https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980#p-11595-waystone-1
[fog hashstone]: https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980#p-11595-hashstone-2
[poinsot p521]: https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980/37
[poinsot sham]: https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980/35
[towns wallets]: https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/143
[fog reply]: https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980/2
[mc keys]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/103
[gm risk]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/72
[gm spend]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/118
[hugo hs]: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/178
[jordi del]: https://delvingbitcoin.org/t/is-public-key-confidentiality-desirable-important-or-even-possible/3802
[shinobi del]: https://delvingbitcoin.org/t/querying-for-balances-without-public-keys/3858
[bb beyond]: https://delvingbitcoin.org/t/hashcover-and-beyond-a-three-tier-path-with-shrincs-bigger-curves-and-tripwires/3567
[freestone del]: https://delvingbitcoin.org/t/freestone-opt-in-tripwire-per-leaf-on-top-of-hashstone/3953
[stonehedge del]: https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838
[utxo del]: https://delvingbitcoin.org/t/implementing-opt-in-tripwire-via-utxo-existence-op-utxoexists-canary-outpoints/3995
[scram del]: https://delvingbitcoin.org/t/the-need-for-an-expectation-of-ecc-disabling-in-new-output-types/3485/100
[utxo reply]: https://delvingbitcoin.org/t/implementing-opt-in-tripwire-via-utxo-existence-op-utxoexists-canary-outpoints/3995/8
[utxo rubin]: https://delvingbitcoin.org/t/implementing-opt-in-tripwire-via-utxo-existence-op-utxoexists-canary-outpoints/3995/10
[hashcover del]: https://delvingbitcoin.org/t/hashcover-safeguard-ecc-break-with-mimimal-change/3559
[panic news]: https://libbitcoin.org/news/#2026-12-22-panic-and-hashstone-unified
[reg del]: https://delvingbitcoin.org/t/regscript-a-formally-verified-register-based-bitcoin-script-upgrade-for-post-quantum-signatures/4052
[reg ml]: https://groups.google.com/g/bitcoindev/c/KV95p3uu6xY/m/liVW-F8gCgAJ
[cisa ml]: https://groups.google.com/g/bitcoindev/c/56J0xa4Ly20/m/zOA5RVkgCgAJ
[ismail cisa]: https://groups.google.com/g/bitcoindev/c/56J0xa4Ly20/m/LoV7-BbpCAAJ
[cisa bip]: https://github.com/bitcoin/bips/pull/2435
[rubin cigar]: https://groups.google.com/g/bitcoindev/c/56J0xa4Ly20/m/boDIHhcWAwAJ
[gold del]: https://delvingbitcoin.org/t/golditree-a-modular-non-coercive-soft-fork-proposal-for-hardening-bitcoin-cryptography-6-draft-bips-bip-54/3663
[gold site]: https://golditree.org/
[compress ml]: https://groups.google.com/g/bitcoindev/c/hA9Jr9Ak2sk/m/1gaRjOunCgAJ
[towns stack]: https://github.com/bitcoin-hashstone/bips/pull/4#discussion_r5042112927
[ev gh]: https://github.com/bitcoin-hashstone/bips/pull/4#discussion_r5104494375
[nofee del]: https://delvingbitcoin.org/t/sighash-nofee-safer-signatures-in-a-pqai-world/3916
[Bitcoin Core 32.2]: https://bitcoincore.org/bin/bitcoin-core-32.2/
[Bitcoin Core 31.4]: https://bitcoincore.org/bin/bitcoin-core-31.4/
[Bitcoin Core 30.6]: https://bitcoincore.org/bin/bitcoin-core-30.6/
[Core Lightning 26.12]: https://github.com/ElementsProject/lightning/releases/tag/v26.12
[Core Lightning 26.12.1]: https://github.com/ElementsProject/lightning/releases/tag/v26.12.1
[Core Lightning 26.06.12]: https://github.com/ElementsProject/lightning/releases/tag/v26.06.12
[Eclair v0.14.10]: https://github.com/ACINQ/eclair/releases/tag/v0.14.10
[LND v0.22.0-beta]: https://github.com/lightningnetwork/lnd/releases/tag/v0.22.0-beta
[lnd 0.22 database]: https://github.com/lightningnetwork/lnd/blob/v0.22.0-beta/docs/release-notes/release-notes-0.22.0.md#database
[Rust Bitcoin 0.32.103]: https://github.com/rust-bitcoin/rust-bitcoin/blob/bitcoin-0.32.103/bitcoin/CHANGELOG.md
[BTCPay Server 2.5.1]: https://github.com/btcpayserver/btcpayserver/releases/tag/v2.5.1
[news408 witness]: /fr/newsletters/2026/06/05/#rust-bitcoin-6250
[news429 tcp]: /fr/newsletters/2026/10/30/#bitcoin-core-36665
[news430 psbt]: /fr/newsletters/2026/11/06/#bitcoin-core-36539
[news432 recoverhtlc]: /fr/newsletters/2026/11/20/#core-lightning-9730
[news434 anchors]: /fr/newsletters/2026/12/04/#lnd-11422
[news434 rebroadcast]: /fr/newsletters/2026/12/04/#relier-des-adresses-a-des-noeuds-via-la-rediffusion-du-portefeuille
[news434 witness]: /fr/newsletters/2026/12/04/#bitcoin-core-36895
[news435 index]: /fr/newsletters/2026/12/11/#bitcoin-core-36948
[news435 offers]: /fr/newsletters/2026/12/11/#lnd-11713
[LDK #5847]: https://git.rust-bitcoin.org/lightningdevkit/rust-lightning/pulls/5847
[LDK #5248]: https://git.rust-bitcoin.org/lightningdevkit/rust-lightning/pulls/5248
[news399 ipc]: /fr/newsletters/2026/04/03/#bitcoin-core-32297
[news337 bip375]: /fr/newsletters/2025/01/17/#bips-1687
[news429 ldk5314]: /fr/newsletters/2026/10/30/#ldk-5314
[news389 dummy]: /fr/newsletters/2026/01/23/#ldk-4152
[news427 dummy]: /fr/newsletters/2026/10/16/#ldk-5087
[news432 settle]: /fr/newsletters/2026/11/20/#lnd-11555
[news425 gossip]: /fr/newsletters/2026/10/02/#lnd-11173
