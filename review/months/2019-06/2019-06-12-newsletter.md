---
title: 'Bulletin Hebdomadaire Bitcoin Optech #50'
permalink: /fr/newsletters/2019/06/12/
name: 2019-06-12-newsletter-fr
slug: 2019-06-12-newsletter-fr
type: newsletter
layout: newsletter
lang: fr
---
Le bulletin de cette semaine résume les réunions de l'événement CoreDev.tech, décrit un amendement proposé à la politique BIP125 de
replace-by-fee, renvoie vers une vidéo de briefing exécutif d'Optech à propos de Schnorr/Taproot, et célèbre brièvement le 50ème numéro
hebdomadaire du bulletin Optech. Sont également incluses nos sections habituelles sur la prise en charge de l'envoi vers bech32 et les
changements notables apportés aux projets populaires d'infrastructure Bitcoin.

{% comment %}<!-- include references.md below the fold but above any Jekyll/Liquid variables-->{% endcomment %}
{% include references.md %}
{% include specials/2019-exec-briefing/softfork.md %}

## Mesures à prendre

*Aucune cette semaine.*

## Nouvelles

- **Réunions des contributeurs de Bitcoin Core :** de nombreux contributeurs se sont rencontrés en personne la semaine dernière pour un
  événement périodique [CoreDev.tech][], avec des [transcriptions][coredev.tech transcripts] en temps réel fournies par le contributeur
  Bryan Bishop :

  - 5 juin : une session sur la [revue de code][xs review] a discuté d'une enquête envoyée aux contributeurs actifs de Bitcoin Core et a
    élaboré plusieurs suggestions pour rationaliser les revues.

    Les participants ont discuté de la modification de l'[architecture du portefeuille][xs wallet arch] afin d'utiliser des [descripteurs de
    scripts de sortie][output script descriptors][] pour générer des adresses, suivre quand elles ont été payées, et trouver ou dériver les
    clés privées particulières nécessaires pour dépenser.

  - 6 juin : la discussion sur le [soft fork de nettoyage du consensus][xs cleanup sf] a inclus son interaction avec [bip-taproot][], la
    question de savoir si certaines parties devaient être abandonnées, et si quelque chose devait être ajouté. ([Plus de contexte][bg
    consensus cleanup]) {:#cleanup-discussion}

    Le groupe a demandé ce qu'il pouvait faire pour faciliter le travail des [mainteneurs][xs maint]. Entre autres considérations, les
    mainteneurs ont noté leur appréciation pour la gestion des issues et des PR assurée par le contributeur de longue date Michael Ford. Les
    participants à la réunion ont répondu à cela en accordant le statut de mainteneur à Ford afin qu'il puisse être encore plus efficace.

    {:#potential-script-changes} Des [changements potentiels au Script][xs script change] ont été discutés. La discussion sur les sighashes
    [BIP118][] et [bip-anyprevout][] a tourné autour du marquage des sorties (voir [Bulletin #34][]) et des signatures chaperon
    ([#47][Bulletin #47]). L'opcode renommé [bip-coshv][] a été examiné (voir [#48][Bulletin #48]) et `OP_CHECKSIGFROMSTACK` a été envisagé
    comme alternative générique.

    {:#taproot-accumulator-quantum} Un sujet sur [Taproot][xs taproot] a inclus une discussion sur l'utilisation d'un arbre de Merkle au
    lieu d'un accumulateur et sur les risques liés aux ordinateurs quantiques rapides. ([Plus de contexte][bg taproot])

    {:#utreexo} Une [session de questions-réponses][xs utreexo] sur l'accumulateur [Utreexo][] pour l'ensemble UTXO a mis en lumière
    quelques détails intéressants de cette proposition en développement visant à réduire au minimum les besoins de stockage des nœuds
    complets.

  - 7 juin : du code pour la proposition [assumeutxo][xs assumeutxo] a été démontré et discuté, y compris la manière de rendre la
    proposition compatible avec d'autres idées. ([Plus de contexte][bg assumeutxo]) {:#assume-utxo-demo}

    {:#hwi} Les contributeurs ont discuté de l'intégration directe dans Bitcoin Core de la prise en charge des [portefeuilles matériels][xs
    hwi] via [HWI][]. Une préoccupation particulière concernait la séparation du code---garantir que le code propre à des appareils
    matériels spécifiques soit maintenu par le fabricant et non par Bitcoin Core. ([Plus de contexte][bg hwi])

    {:#v2-p2p} Le [protocole de transport P2P version 2][xs v2 p2p] et le protocole countersign associé (voir [#27][countersign blurb]) ont
    été discutés. Plusieurs améliorations possibles ont été mentionnées durant la discussion. ([Plus de contexte][bg v2 p2p])

    {:#signet} Un examen de l'idée de [signet][xs signet] pour une chaîne de type testnet où tous les blocs sont signés par une partie de
    confiance s'est concentré sur les différentes façons de distribuer les signatures. ([Plus de contexte][bg signet])

    Bien qu'annoncés seulement cette semaine sur la liste de diffusion Bitcoin-Dev, les [blind statechains][xs blind state] ont également
    été discutés.

- **Proposition de passer outre certaines conditions RBF de BIP125 :** le Replace-By-Fee (RBF) opt-in de [BIP125][] n'autorise le
  remplacement d'une transaction par une alternative avec un taux de frais plus élevé que si le remplacement augmente le montant total des
  frais de transaction payés dans l'ensemble du mempool. Cela empêche une attaque par déni de service (DoS) bon marché gaspillant la bande
  passante contre les nœuds complets, mais rend possible une attaque DoS par [épinglage de transaction][transaction pinning] relativement
  peu coûteuse contre certaines utilisations de RBF, comme dans les protocoles sensibles au temps tels que LN.

  Plusieurs développeurs ont déjà tenté de résoudre ce dilemme, avec une proposition de Matt Corallo en fin d'année dernière contenant une
  solution possible utilisant l'augmentation de frais par CPFP ([CPFP carve out][], voir [Bulletin #24][]) et suggérant une solution de
  contournement alternative qui ajuste RBF. Rusty Russell a auparavant [discuté][russell-corallo rbf] de ce changement RBF avec Corallo, l'a
  davantage affiné, et l'a maintenant [proposé][rbf rule 6] sur la liste de diffusion Bitcoin-Dev comme ajout d'une seule règle à l'ensemble
  de règles BIP125. La nouvelle règle permet à toute transaction remplaçable selon BIP125 présente dans le mempool de voir ses frais
  augmentés sous deux conditions :

  1. La version actuellement dans le mempool est en dessous des 1 000 000 vbytes les plus profitables (la zone du prochain bloc)

  2. La version de remplacement paie des frais suffisamment élevés pour se trouver dans la zone du prochain bloc

  Cela permettrait à n'importe quelle transaction de voir ses frais augmentés sans tenir compte des descendants de cette transaction,
  éliminant le problème d'épinglage. Cependant, toute personne utilisant cette règle pourrait réduire le montant global des frais dans le
  mempool et pourrait peut-être l'utiliser pour gaspiller excessivement la bande passante des nœuds. Plusieurs personnes ont répondu à la
  proposition en posant des questions et en proposant des analyses de ces risques.

- **Présentation : Le prochain soft fork :** le contributeur de Bitcoin Optech Steve Lee a donné une présentation lors des briefings
  exécutifs d'Optech du mois dernier à propos de possibles futurs soft forks Bitcoin. La [vidéo][next sf vid] est maintenant disponible.
  {{the-next-softfork}}

- **Optech célèbre le Bulletin n°50 :** au début du mois de juin de l'année dernière, John Newbery a envoyé un courriel à Dave Harding à
  propos de certains plans qu'il avait pour l'organisation Optech nouvellement formée---y compris cette simple phrase : « Nous produirons
  également du contenu écrit [tel que] des résumés d'actualités hebdomadaires ou mensuels. » S'ennuyant un peu ce jour-là, Harding a répondu
  avec un [bulletin preuve de concept][proof-of-concept le bulletin] non sollicité. Newbery et d'autres premiers contributeurs d'Optech
  l'ont apprécié, donc quelques détails ont été réglés et la publication hebdomadaire régulière de ce bulletin a commencé.

  Cinquante numéros plus tard, le bulletin compte désormais plus de 2 500 abonnés par email et un nombre inconnu d'abonnés uniques
  supplémentaires via [RSS][le bulletin rss], [Twitter][optech twitter], et les [lectures][hillebrand optech] de Max Hillebrand. Nous avons
  publié au total plus de 85 000 mots---soit environ 250 pages imprimées <!-- 350 words per page --> de contenu---les versions préliminaires
  des bulletins ayant reçu jusqu'à présent un total de 948 commentaires de la part d'une incroyable équipe de relecteurs qui aide à garantir
  l'exactitude technique et une prose lisible. Les annonces des nouveaux bulletins ont accumulé plus de 1 300 retweets <!-- 1,359 --> et 3
  000 likes, <!-- 3,087 --> plus de nombreux votes positifs sur [Reddit][optech reddit]. Plus important encore, beaucoup de nos lecteurs
  nous ont dit directement qu'ils trouvent le bulletin particulièrement utile.

  Nous sommes étonnés, reconnaissants et humbles qu'un bulletin purement technique consacré uniquement à Bitcoin ait reçu un accueil aussi
  incroyable durant sa première année de publication. Nous savons que vous avez tous de grandes attentes envers nous pour la suite, et nous
  espérons pouvoir être à la hauteur de ces aspirations dans nos cinquante prochains numéros. Comme toujours, nous remercions nos [sponsors
  fondateurs][founding sponsors], nos [entreprises membres][member companies], toutes les personnes ayant contribué au bulletin, et tous
  ceux qui ont contribué au développement de Bitcoin en général---sans vous, nous écririons sur quelque chose de bien moins passionnant que
  l'avenir de la monnaie.

## Prise en charge de l'envoi vers Bech32

*Semaine 13 sur 24 d'une [série][bech32 series] sur la manière de permettre aux personnes que vous payez d'accéder à tous les avantages de
segwit.*

{% comment %}<!-- weekly reminder for harding: check Bech32 Adoption
wiki page for changes -->{% endcomment %}

{% include specials/bech32/13-adoption-speed.md %}

## Changements notables dans le code et la documentation

*Changements notables cette semaine dans [Bitcoin Core][bitcoin core repo], [LND][lnd repo], [C-Lightning][c-lightning repo],
[Eclair][eclair repo], [libsecp256k1][libsecp256k1 repo], et [Bitcoin Improvement Proposals (BIPs)][bips repo].*

- [LND #2802][] permet à LND de calculer la probabilité qu'une route particulière réussisse. Il utilise ensuite cette probabilité pour
  choisir la meilleure route en combinaison avec les calculs existants du coût total en frais et du délai maximal de HTLC pour le chemin.
  Plusieurs nouvelles options de configuration sont ajoutées et permettent à l'utilisateur d'ajuster les valeurs constantes utilisées dans
  le calcul de probabilité, comme la « probabilité de succès supposée d'un saut dans une route lorsqu'aucune autre information n'est
  disponible ». L'auteur de la PR a également discuté de la [probabilité de succès du routage][routing success probability] dans sa
  présentation le week-end dernier à la conférence Breaking Bitcoin.

- [C-Lightning #2644][] modifie la manière dont C-Lightning garde la trace des mises à jour de canaux qu'il a diffusées à ses pairs.
  Auparavant, une table était conservée pour chaque pair afin de suivre quelles mises à jour avaient été envoyées et lesquelles étaient en
  attente d'envoi. Désormais, une seule liste ordonnée des mises à jour est conservée par l'ensemble du programme et chaque connexion pair
  suit simplement jusqu'où elle en est dans l'envoi de toutes les entrées de cette liste. Lorsqu'une connexion atteint la fin de la liste,
  sa position est marquée afin qu'elle puisse envoyer toute nouvelle entrée ajoutée ultérieurement à la liste. Lorsqu'une mise à jour
  ultérieure rend une mise à jour précédente sans objet, la mise à jour précédente est retirée de la liste globale et toute connexion
  n'ayant pas envoyé cette mise à jour ne la verra jamais. En test (vraisemblablement dans le cadre du [projet million de canaux][million
  channels project]), cela a réduit l'utilisation globale de mémoire de 35 % (environ 150 Mo) et accéléré l'envoi de toutes les annonces de
  gossip à tous les pairs de 62 % (environ 11 secondes).

{% include linkers/issues.md issues="2802,2644" %}
[bech32 series]: /en/bech32-sending-support/
[million channels project]: https://github.com/rustyrussell/million-channels-project
[optech reddit]: https://old.reddit.com/domain/bitcoinops.org/
[coredev.tech transcripts]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/
[xs review]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-05-code-review/
[xs wallet arch]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-05-wallet-architecture/
[xs cleanup sf]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-06-great-consensus-cleanup/
[bg consensus cleanup]: /fr/newsletters/2019/03/05/#proposition-de-soft-fork-de-nettoyage
[xs maint]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-06-maintainers/
[xs script change]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-06-noinput-etc/
[xs taproot]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-06-taproot/
[bg taproot]: /en/newsletters/2019/05/14/#overview-of-the-taproot--tapscript-proposed-bips
[xs utreexo]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-06-utreexo/
[xs assumeutxo]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-07-assumeutxo/
[bg assumeutxo]: /fr/newsletters/2019/04/09/#discussion-a-propos-d-un-mecanisme-assumed-valid-pour-les-instantanes-utxo
[xs hwi]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-07-hardware-wallets/
[bg hwi]: /fr/newsletters/2019/02/19/#support-preliminaire-des-portefeuilles-materiels-dans-bitcoin-core
[xs v2 p2p]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-07-p2p-encryption/
[bg v2 p2p]: /fr/newsletters/2019/03/26/#proposition-de-transport-p2p-version-2
[xs signet]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-07-signet/
[bg signet]: /fr/newsletters/2019/03/12/#retours-demandes-sur-signet
[xs blind state]: https://diyhpl.us/wiki/transcripts/bitcoin-core-dev-tech/2019-06-07-statechains/
[coredev.tech]: https://coredev.tech/
[transaction pinning]: https://bitcoin.stackexchange.com/questions/80803/what-is-meant-by-transaction-pinning
[rbf rule 6]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2019-June/016998.html
[next sf vid]: https://youtu.be/fDJRy6K_3yo
[proof-of-concept le bulletin]: /fr/newsletters/2018/06/08/
[le bulletin rss]: /feed.xml
[optech twitter]: https://www.twitter.com/bitcoinoptech
[founding sponsors]: /en/about/#founding-sponsors
[member companies]: /#members
[countersign blurb]: /fr/newsletters/2018/12/28/#août
[cpfp carve out]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2018-November/016518.html
[russell-corallo rbf]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2018-December/016530.html
[hillebrand optech]: https://www.youtube.com/playlist?list=PLPj3KCksGbSY9pV6EI5zkHcut5UTCs1cp
[routing success probability]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/lightning-network-routing-security/
[utreexo]: https://eprint.iacr.org/2019/611
[le bulletin #34]: /fr/newsletters/2019/02/19/#discussion-sur-le-marquage-des-sorties-pour-activer-des-fonctionnalites-restreintes-lors-de-la-depense
[le bulletin #47]: /en/newsletters/2019/05/21/#proposed-anyprevout-sighash-modes
[le bulletin #48]: /en/newsletters/2019/05/29/#proposed-new-opcode-for-transaction-output-commitments
[le bulletin #24]: /fr/newsletters/2018/12/04/#exception-cpfp
[output script descriptors]: https://github.com/bitcoin/bitcoin/blob/master/doc/descriptors.md
[hwi]: https://github.com/bitcoin-core/HWI
[eltoo]: https://blockstream.com/eltoo.pdf
[musig]: https://eprint.iacr.org/2018/068
