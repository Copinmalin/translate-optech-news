---
title: 'Bulletin Hebdomadaire Bitcoin Optech #49'
permalink: /fr/newsletters/2019/06/05/
name: 2019-06-05-newsletter-fr
slug: 2019-06-05-newsletter-fr
type: newsletter
layout: newsletter
lang: fr
---
Le bulletin de cette semaine décrit le protocole Erlay proposé qui pourrait réduire significativement la surcharge liée au relais des
transactions non confirmées entre les nœuds, résume un briefing exécutif de Sergej Kotliar, PDG de Bitrefill, à propos de LN, et liste
quelques changements récents à la proposition COSHV décrite la semaine dernière. Sont également incluses nos sections habituelles sur la
prise en charge de l'envoi vers des adresses bech32 et sur les changements notables dans le code de projets populaires d'infrastructure
Bitcoin.

{% comment %}<!-- include references.md below the fold but above any Jekyll/Liquid variables-->{% endcomment %}
{% include references.md %}

## Mesures à prendre

*Aucune cette semaine.*

## Nouvelles

- **Erlay proposé :** un nouvel article de Gleb Naumenko, Pieter Wuille, Gregory Maxwell, Sasha Fedorova et Ivan Beschastnikh décrit un
  protocole alternatif de relais des transactions, [Erlay][]. Actuellement, lorsqu'un nœud apprend l'existence d'une nouvelle transaction
  qui respecte sa politique de relais, il annonce le txid de cette transaction à tous ses pairs (sauf à ceux qui l'avaient déjà annoncée
  auparavant). Il s'agit d'une politique très simple et efficace, mais elle n'est pas efficiente---la plupart des annonces qu'un nœud reçoit
  concernent des transactions dont il a déjà appris l'existence via un pair différent quelques instants plus tôt, une redondance qui
  gaspille environ 44 % de toute la bande passante des nœuds selon l'article.

L'article tente de réduire cette redondance à l'aide du protocole Erlay des auteurs, qui sépare le relais en deux phases, une phase de
diffusion et une phase de réconciliation. Dans la phase de diffusion, un nœud n'annonce directement les nouvelles transactions dont il a
appris l'existence qu'à un maximum de huit pairs sélectionnés parmi ses pairs sortants.

Dans la phase de réconciliation, un nœud demandera périodiquement à chacun de ses pairs sortants une *esquisse* d'identifiants courts de
transaction (short txids) pour toutes les nouvelles transactions que ce pair annoncerait normalement au nœud. Les esquisses sont créées à
l'aide de la bibliothèque [libminisketch][] décrite dans le [Bulletin #26][le bulletin #26] qui implémente une technique de réconciliation d'ensembles très
efficace en bande passante, fondée sur des codes correcteurs d'erreurs. À la réception d'une esquisse demandée, le nœud génère lui aussi une
esquisse de toutes les nouvelles transactions qu'il annoncerait normalement à son pair. Le nœud combine son esquisse avec celle du pair pour
produire une liste de toutes les différences entre les esquisses. Cette différence contient les short txids de toute transaction présente
dans un ensemble de nouvelles transactions mais pas dans l'autre. Le nœud peut alors demander à ce pair toute transaction qu'il ne possède
pas et continuer en interrogeant son pair suivant pour obtenir son esquisse. Cela est répété pour un nouveau pair une fois par seconde,
permettant au nœud de recevoir rapidement toute transaction qu'il n'a pas reçue via une annonce de diffusion. Ce simple protocole en deux
étapes, diffusion puis réconciliation, décrit le fonctionnement principal d'Erlay ; les autres parties du protocole décrites et analysées
dans l'article couvrent les paramètres optimaux à utiliser pour les esquisses et une série d'étapes de repli à suivre si une tentative
particulière de réconciliation d'ensembles échoue.

Après avoir décrit le protocole Erlay, l'article analyse ses performances à l'aide à la fois d'un réseau simulé de 60 000 nœuds (similaire
en nombre et en usage au réseau Bitcoin actuel) et d'un ensemble réel de 100 nœuds répartis internationalement dans plusieurs centres de
données. Le résultat le plus notable est qu'Erlay réduit de 84 % la quantité de bande passante utilisée pour annoncer l'existence de
nouvelles transactions. <!-- figure 11, 1 - 0.7 / 4.33 --> Cependant, il faut environ 80 % (2,6 secondes) de plus pour que les transactions
se propagent à l'ensemble des nœuds du réseau. <!-- page 9 --> Il reste néanmoins vrai que les transactions Bitcoin ne peuvent être
confirmées qu'une fois toutes les dix minutes en moyenne ; un ralentissement de trois secondes semble donc être un prix raisonnable à payer
pour une réduction majeure de la bande passante.

Après avoir établi que le protocole constitue une amélioration intéressante de l'efficience, l'article examine le plus important de ses
aspects secondaires : son effet sur la confidentialité. Actuellement, chaque nœud Bitcoin Core retarde légèrement le relais des transactions
vers ses pairs ; cela rend plus difficile pour des nœuds espions d'utiliser des corrélations temporelles pour deviner que le premier pair
duquel ils reçoivent une transaction est le pair qui a créé la transaction. Plusieurs simulations ont été exécutées pour tester l'efficacité
du protocole de relais actuel face à celle d'Erlay avec différentes proportions de nœuds espions parmi les pairs du réseau, de 5 % à 60 % de
nœuds espions. Dans les cas où les nœuds espions étaient des nœuds publics acceptant des connexions entrantes, Erlay a toujours été aussi
performant ou meilleur que le protocole actuel. Dans les cas où les nœuds espions étaient des nœuds privés établissant des connexions vers
des nœuds honnêtes, Erlay s'est parfois montré meilleur et parfois moins bon---mais jamais de plus de 10 % dans le pire cas (et ce pire cas
correspond à une situation peu probable). <!-- tables 2 and 3 --> L'article note également qu'Erlay est compatible avec le protocole
Dandelion [BIP156][] proposé afin d'améliorer encore la résistance du réseau aux nœuds espions.

En considérant de possibles changements futurs de la politique de relais de Bitcoin, l'article note qu'une augmentation du nombre de pairs
sortants de 8 à 32 n'augmenterait que de 32 % la bande passante utilisée par un nœud pour annoncer l'existence de nouvelles transactions
avec Erlay, contre 300 % avec le protocole actuel. <!-- figure 10 --> Comme décrit dans le paragraphe ci-dessus concernant les deux phases
d'Erlay, les nouvelles transactions continueraient à n'être diffusées par annonces directes qu'à 8 pairs, mais les nœuds effectueraient la
réconciliation d'ensembles avec les 32 pairs. Une amélioration par quatre de la connectivité de relais améliore la probabilité que des
transactions sensibles au temps pour des protocoles de contrat comme LN parviennent rapidement aux mineurs.

En plus de libminisketch, les changements de code nécessaires pour implémenter Erlay dans Bitcoin Core ne représentent que 584 lignes de
code, et la partie intensive en CPU de la réconciliation d'ensembles a été mesurée comme prenant moins d'une milliseconde dans des
conditions pires que celles attendues en pratique. <!-- page 8: 1 millisecond, figure 13: expected set difference size --> Si aucune
objection n'est soulevée à propos de l'article, Naumenko a annoncé son intention d'écrire une BIP et de travailler à faire inclure Erlay
dans une version ultérieure de Bitcoin Core. La méthode utilisée pour le relais des transactions fait partie du protocole réseau P2P (et non
d'une règle de consensus), de sorte que le changement pourrait commencer à fonctionner dès que plusieurs utilisateurs auront effectué la
mise à niveau, bien que nous nous attendions à ce que les nœuds incluent également un mode rétrocompatible pour prendre en charge les pairs <!-- skip-duplicate-words-test -->
qui n'ont pas encore été mis à niveau.

- **Présentation : Opérer sur Lightning :** Sergej Kotliar, PDG de Bitrefill, a donné une présentation à propos de LN lors du briefing
  exécutif d'Optech le mois dernier. La [vidéo][kotliar ln] est maintenant disponible. Kotliar commence par expliquer que les frais de
  transaction élevés des années précédentes ont fortement pesé sur l’activité de Bitrefill. L’entreprise a donc consacré beaucoup
  d’efforts à réduire ces frais au minimum. Accepter les paiements sur le réseau Lightning (LN) allait dans ce sens. Selon Kotliar,
  Bitrefill aurait été le premier service à vendre de véritables produits contre des paiements LN sur le réseau principal.
  Ces paiements représentent aujourd’hui environ 5 % des ventes de Bitrefill, une proportion comparable à celle des paiements
  en Ethereum.

  À ses yeux, il est important que les entreprises commencent dès maintenant à travailler sur LN. « Dans le monde de Bitcoin,
  nous avons pris l’habitude d’attendre […] mais quand on fait attendre un client sans pouvoir lui dire combien de temps,
  on risque de le voir partir. » Par exemple, le temps qu’une plateforme d’échange crédite un dépôt, le client peut avoir
  renoncé à l’opération qui aurait rapporté une commission à la plateforme. Bitrefill a aussi constaté que le système de
  facturation de LN évite de nombreux problèmes rencontrés avec les paiements en bitcoins sur la chaîne, tels que les
  versements trop élevés ou insuffisants, les transactions bloquées et les erreurs de copier-coller. Recevoir des paiements
  via LN dispense également de consolider les UTXO et limite les transferts de fonds entre portefeuilles chauds et froids.
  Résoudre tous ces problèmes pourrait réduire considérablement les coûts d’assistance à la clientèle et d’exploitation
  de l’infrastructure technique.

  Dans un passage particulièrement intéressant de sa présentation, Kotliar montre que les transferts de fonds entre
  plateformes d’échange, voire entre utilisateurs d’une même plateforme, pourraient représenter jusqu’à 70 % des paiements
  actuellement effectués sur la chaîne. Si tous ces transferts se faisaient hors chaîne via LN, les plateformes et leurs
  utilisateurs pourraient réaliser des économies considérables et tous les utilisateurs de Bitcoin bénéficieraient de
  l’espace ainsi libéré dans les blocs.

  Pour conclure, Kotliar aborde brièvement plusieurs sujets. Il décrit les logiciels et services que les utilisateurs de LN
  emploient aujourd’hui d’après les observations de Bitrefill, puis ceux qu’il s’attend à les voir adopter prochainement.
  Il présente ensuite deux services de Bitrefill destinés aux utilisateurs de LN, entreprises comprises, [Thor][] et
  [Thor Turbo][]. Enfin, il évoque plusieurs améliorations prévues pour LN, dont les adresses réutilisables (voir le
  [bulletin n° 30][newsletter #30 spon]), l’ajout et le retrait de fonds dans un canal par *splicing* (voir le
  [n° 22][newsletter #22 splice]) et les canaux de plus grande capacité (également dans le [n° 22][newsletter #22 wumbo]).

  Dans l’ensemble, Kotliar avance des arguments convaincants. Compte tenu de la rapidité des paiements LN, de leurs frais
  réduits et des améliorations apportées à la facturation, les entreprises qui souhaitent rester compétitives auprès
  des utilisateurs de Bitcoin dans un avenir proche devraient commencer dès aujourd’hui à intégrer LN.

- **Proposition COSHV remplacée :** l'auteur de la proposition COSHV que nous avons décrite [la semaine dernière][news48 coshv] l'a
  remplacée par une [proposition similaire][alt-coshv] sous un nom différent. La nouvelle proposition vérifie plus que simplement le hachage
  des sorties d'une transaction---désormais, le hachage inclut aussi le numéro de version de la transaction, le nombre d'entrées, les
  numéros de séquence et le locktime. Ce changement élimine les préoccupations liées à la malléabilité des transactions qui auraient affecté
  l'utilisation de l'opcode avec certains types de protocoles de contrat (comme LN). De plus, en hachant le nombre d'entrées autorisées dans
  la transaction, la restriction de la proposition originale à une seule entrée est levée---cependant, la proposition avertit que
  n'autoriser qu'une seule entrée reste recommandé afin d'éviter des interactions indésirables. (Note : à l'exception du nouveau nom, ces
  changements n'affectent pas le résumé de COSHV que nous avons écrit la semaine dernière.)

## Optech recommande

À l'heure où nous écrivons ces lignes, le projet Bitcoin Core compte actuellement [plus de 300 pull requests (PR) ouvertes.][core prs]
Certaines sont des travaux en cours, mais la plupart des autres attendent que des développeurs les examinent et identifient soit les
problèmes devant être corrigés, soit reconnaissent qu'elles sont prêtes à être fusionnées.

Si vous souhaitez aider à améliorer Bitcoin Core en examinant des PR mais ne savez pas bien comment commencer, nous vous recommandons de
consulter le [Bitcoin Core PR Review Club][]. Lors d'une réunion hebdomadaire sur IRC, un contributeur expérimenté de Bitcoin Core fournit
des informations de contexte sur une PR sélectionnée, puis répond en direct aux questions de nouveaux contributeurs. Il est souvent assisté
par d'autres contributeurs confirmés de Bitcoin Core, y compris parfois par les auteurs des PR discutées.

Optech recommande d'y assister à tout ingénieur souhaitant s'impliquer davantage dans le processus Bitcoin Core. Les réunions IRC ont lieu à
17:00 UTC les mercredis.

## Prise en charge de l'envoi vers bech32

*Semaine 12 sur 24 d'une [série][bech32 series] sur la manière de permettre aux personnes que vous payez d'accéder à tous les avantages de
segwit.*

{% comment %}<!-- weekly reminder for harding: check Bech32 Adoption
wiki page for changes -->{% endcomment %}

{% include specials/bech32/fr/12-midway.md %}

## Changements notables dans le code et la documentation

*Changements notables cette semaine dans [Bitcoin Core][bitcoin core repo], [LND][lnd repo], [C-Lightning][c-lightning repo],
[Eclair][eclair repo], [libsecp256k1][libsecp256k1 repo], et [Bitcoin Improvement Proposals (BIPs)][bips repo].*

- [Bitcoin Core #15741][] accélère l'importation de clés, d'adresses et d'autres informations dans le portefeuille à l'aide du RPC
  `importmulti` en regroupant les mises à jour de la base de données au lieu de les effectuer séquentiellement. Dans un test réalisé par
  l'auteur de la PR, cela a réduit le temps nécessaire pour importer 10 000 adresses de 465 secondes à 4 secondes.

- [LND #2985][] attend avant de relayer les annonces de gossip jusqu'à ce qu'il y en ait au moins dix à envoyer et que cinq secondes se
  soient écoulées depuis le lot précédent, réduisant ainsi la surcharge de bande passante. Cela poursuit le travail effectué par LND et
  d'autres implémentations pour réduire la surcharge du protocole de gossip compte tenu de la croissance importante de la taille du réseau
  LN au cours de l'année passée.

- [LND #2761][] passe à l'utilisation d'une machine à états persistante pour les paiements routés et au stockage de certaines données d'état
  supplémentaires pour cette machine, améliorant la capacité du programme à gérer correctement les HTLC qui n'étaient pas résolus lorsque le
  démon a été redémarré.

{% include linkers/issues.md issues="15741,2985,2761" %}
[bech32 series]: /fr/bech32-sending-support/
[news48 coshv]: /en/newsletters/2019/05/29/#proposed-transaction-output-commitments
[alt-coshv]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2019-June/016997.html
[kotliar ln]: https://www.youtube.com/watch?v=1UDD9PMFTds
[Bitcoin Core PR Review Club]:https://bitcoin-core-review-club.github.io/
[core prs]: https://github.com/bitcoin/bitcoin/pulls
[le bulletin #26]: /fr/newsletters/2018/12/18/#bibliotheque-minisketch-publiee
[erlay]: https://arxiv.org/pdf/1905.10518.pdf

[thor]: https://www.bitrefill.com/thor-lightning-network-channels/?hl=en
[thor turbo]: https://www.bitrefill.com/thor-turbo-channels/?hl=en
[newsletter #30 spon]: /fr/newsletters/2019/01/22/#pr-ouverte-pour-les-paiements-ln-spontanes
[newsletter #22 splice]: /fr/newsletters/2018/11/20/#splicing
[newsletter #22 wumbo]: /fr/newsletters/2018/11/20/#wumbo
