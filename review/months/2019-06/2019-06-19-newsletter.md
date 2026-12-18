---
title: 'Bulletin Hebdomadaire Bitcoin Optech #51'
permalink: /fr/newsletters/2019/06/19/
name: 2019-06-19-newsletter-fr
slug: 2019-06-19-newsletter-fr
type: newsletter
layout: newsletter
lang: fr
---
Le bulletin de cette semaine demande des tests sur les RCs de LND et de C-Lightning, décrit l'utilisation d'ECDH pour des paiements LN non
coordonnés, résume une proposition visant à ajouter des informations sur les délais aux réponses de routage LN, et inclut des résumés de
certaines conférences intéressantes de la récente conférence « Breaking Bitcoin » à Amsterdam. Sont également incluses nos sections
régulières sur la prise en charge de l'envoi vers bech32 et les changements notables dans les projets populaires de l'infrastructure
Bitcoin.

{% comment %}<!-- include references.md below the fold but above any Jekyll/Liquid variables-->{% endcomment %}
{% include references.md %}

## Mesures à prendre

- **Aidez à tester les RCs de C-Lightning et LND :** [C-Lightning][cl rc] et [LND][lnd rc] sont tous deux en train de tester des Release
  Candidates (RC) pour leurs prochaines versions. Les utilisateurs expérimentés de l'un ou l'autre programme sont encouragés à aider à
  tester les RCs afin que les bogues restants puissent être identifiés et corrigés avant la version finale.

## Nouvelles

- **Utilisation d'ECDH pour des paiements LN non coordonnés :** Stephan Snigirev a envoyé deux idées à la liste de diffusion de
  développement LN dans une seule [publication][snigirev post]. La première idée consiste à réutiliser une partie existante du protocole
  pour permettre des *paiements spontanés,* un paiement qu'Alice envoie à Bob sans avoir besoin de lui demander une facture. Comme décrit
  dans le [Bulletin #30][le bulletin #30], ceux-ci sont actuellement proposés pour LND en faisant sélectionner par Alice une préimage, en la chiffrant avec
  la clé de Bob, et en la plaçant dans une partie autrement inutilisée d'un paquet de routage LN lorsque Alice paie le hachage de la
  préimage. Lorsque Bob reçoit la préimage chiffrée, il la déchiffre et la révèle pour réclamer le paiement.

  L'idée de Snigirev élimine la nécessité d'acheminer la préimage chiffrée. Il note que le routage d'un paiement d'Alice vers Bob exige déjà
  qu'ils aient un secret partagé commun (dérivé en utilisant Elliptic Curve Diffie--Hellman ([ECDH][]). Ce secret peut être haché une fois
  pour produire une préimage unique connue d'eux deux, et cette préimage peut être hachée une seconde fois pour être le hachage de paiement.
  Pour utiliser ce système, chaque fois que Bob reçoit un paiement vers un hachage pour lequel il n'a pas créé de facture, il génère
  simplement le double hachage du secret partagé de cette session et vérifie s'il correspond. Si c'est le cas, il génère le hachage simple
  et réclame le paiement. Le développeur C-Lightning Christian Decker a écrit un correctif et un plugin [preuve de concept][decker
  spontaneous] pour C-Lightning qui implémentent cela.

  La deuxième idée de Snigirev permet à un appareil hors ligne, tel qu'un distributeur automatique, de générer une facture LN unique qui
  peut être payée par un utilisateur en ligne à un autre nœud en ligne qui sait comment produire la préimage et réclamer le paiement au nom
  de l'appareil hors ligne. Il en résulte que le payeur reçoit la préimage comme preuve de paiement. Le payeur peut ensuite montrer cette
  preuve à l'appareil hors ligne pour recevoir le bien ou service promis, par exemple de la nourriture d'un distributeur automatique. Là
  encore, cela utilise un secret partagé dérivé avec ECDH---mais dans ce cas le secret est partagé entre l'appareil hors ligne qui génère la
  facture et le nœud en ligne qui reçoit finalement le paiement. Voir la publication de Snigirev pour les détails du protocole.

- **Authentification des messages concernant les délais LN :** lorsqu'un paiement échoue dans LN, il est souvent possible pour le nœud qui
  tente le paiement de recevoir un message authentifié de l'un des deux nœuds impliqués dans l'échec du paiement. Cela permet au nœud payeur
  de marquer le canal entre ces deux nœuds comme non fiable et de choisir d'autres canaux pour les paiements futurs. Mais le développeur LND
  Joost Jager [note][jager delays] sur la liste de diffusion de développement LN que « des tentatives de paiement non idéales [peuvent aussi
  être] des paiements réussis pour lesquels il a fallu longtemps pour recevoir le message de [succès] ». Il propose que chaque nœud relayant
  un message de retour vers le nœud payeur ajoute deux horodatages au message, un horodatage lorsque le nœud a proposé d'acheminer un
  paiement et un horodatage lorsqu'il a appris soit que le paiement avait échoué, soit qu'il avait réussi. Cela permettrait au nœud payeur
  de déterminer où les délais se sont produits pendant le routage du paiement et d'éviter ces canaux à l'avenir.

  Pour empêcher certains nœuds sur le chemin de mentir à propos d'autres nœuds, il propose que les messages d'erreur et les horodatages
  soient protégés par un code d'authentification de message. Cela pourrait aussi empêcher les nœuds intermédiaires de corrompre les messages
  d'erreur chiffrés des nœuds terminaux.

  La proposition de Jager discute également de la manière dont ce type de système pourrait être implémenté dans le protocole de routage
  actuel et de la manière dont il pourrait répondre aux préoccupations liées à la confidentialité du routage. La proposition a reçu jusqu'à
  présent une quantité modérée de discussions positives sur la liste de diffusion.

## Breaking Bitcoin

[Breaking Bitcoin][bb website] était une conférence sur la technologie Bitcoin qui a eu lieu à Amsterdam le week-end dernier. Elle a été
bien fréquentée à la fois par des développeurs du protocole Bitcoin et des ingénieurs d'applications. Les vidéos du [samedi][bb sat video]
et du [dimanche][bb sun video] sont disponibles, ainsi que plusieurs [transcriptions][bb transcripts] par le développeur Bitcoin Bryan
Bishop (kanzure).

Les conférences suivantes peuvent présenter un intérêt particulier pour les lecteurs du bulletin Bitcoin Optech :

- [**Confidentialité de Breaking Bitcoin**][bb belcher video] - [Chris Belcher][], créateur de l'implémentation coinjoin Joinmarket, a donné
  une vue d'ensemble de la confidentialité dans Bitcoin. Belcher avait précédemment écrit une [revue de la littérature sur la
  confidentialité][belcher privacy review], et cette conférence très accessible a abordé de nombreux sujets de cette revue. Il a commencé
  par expliquer pourquoi la confidentialité est importante dans Bitcoin, a décrit certaines heuristiques couramment utilisées par les
  sociétés d'analyse de chaîne pour lier les adresses Bitcoin et les transactions, et a démontré comment les coinjoins et les payjoins
  peuvent être utilisés pour briser ces heuristiques et contrer l'analyse de chaîne. Il a terminé en parlant de la manière dont les
  technologies de couche 2 telles que LN ont le potentiel d'améliorer la confidentialité puisqu'elles retirent de la blockchain des données
  qui la compromettent. ([transcription][bb belcher transcript]).

- [**Sécurité du système de build de Bitcoin**][bb dong video] - l'ingénieur de Chaincode Labs [Carl Dong][] a donné une présentation
  préenregistrée sur la sécurité des builds dans Bitcoin Core puis a répondu aux questions du public via une liaison vidéo. L'exposé de Dong
  abordait la question suivante : « Si je télécharge un exécutable Bitcoin Core depuis bitcoincore.org, comment puis-je savoir quel code
  j'exécute ? » Le projet Bitcoin Core utilise actuellement des builds [gitian][] reproductibles pour s'assurer que le binaire construit
  correspond au code source, mais Dong explique que _la reproductibilité ne suffit pas_---si la chaîne d'outils de build reproductible
  utilise des binaires précompilés, alors ces binaires de la chaîne d'outils pourraient être compromis et servir à insérer de manière
  indétectable du code malveillant dans le binaire compilé. Dong a ensuite décrit des builds _reproductibles_ et _amorçables_, où le nombre
  de binaires précompilés utilisés dans la chaîne d'outils est réduit au minimum, et il a fait un point sur son projet d'intégration des
  builds [guix][] (prononcé « geeks ») dans Bitcoin Core afin de minimiser la confiance accordée à la chaîne d'outils de build.
  ([transcription][bb dong transcript]).

- [**Protocoles sécurisés sur bip-taproot**][bb nick video] - l'ingénieur de Blockstream [Jonas Nick][] a présenté une mise à jour sur
  certains des travaux que lui et ses collègues ont menés pour construire des protocoles sécurisés en utilisant les signatures schnorr et la
  construction taproot. Il a commencé par expliquer le fonctionnement de la proposition [bip-taproot][] ([plus de contexte][bg taproot])
  puis a expliqué quelques considérations pratiques lors de la construction de protocoles avec schnorr/taproot : des signataires externes ne
  pouvant pas divulguer de clés privées via un biais de nonce, l'agrégation de clés et les signatures à seuil avec Musig, et les signatures
  schnorr aveugles. À mesure que la proposition schnorr/taproot se développe et s'approche (peut-être) de l'activation, les entreprises qui
  souhaitent tirer parti des nouvelles fonctionnalités offertes par la proposition doivent prendre en compte ces aspects pratiques de la
  construction de produits et protocoles sécurisés. ([transcription][bb nick transcript]).

- [**Extraction de seeds depuis des portefeuilles matériels**][bb guillemet video] - le CSO de Ledger [Charles Guillemet][] a donné une
  conférence révélatrice sur les problèmes de sécurité de plusieurs portefeuilles matériels sur le marché. Il a parlé d'exploits révélés
  précédemment que lui et son équipe ont découverts, ainsi que de nouveaux exploits pour lesquels il n'a pas donné la méthode afin de
  protéger les utilisateurs. Les attaques décrites utilisaient un mélange d'accès physique, de canaux auxiliaires et d'exploitation
  d'implémentations cryptographiques non sécurisées. C'était une conférence fascinante pour quiconque travaille avec ou utilise des
  portefeuilles matériels pour protéger ses bitcoins. ([transcription][bb guillemet transcript]).

- [**Vulnérabilités cryptographiques dans les portefeuilles à seuil**][bb shlomovits video] - L'un des aspects les plus attendus des
  signatures schnorr est la capacité à implémenter l'agrégation de clés et des schémas de signature à seuil. Des schémas similaires sont
  possibles (bien que beaucoup plus complexes à implémenter) en utilisant l'algorithme de signature ECDSA actuellement utilisé dans Bitcoin.
  Le cofondateur de ZenGo [Omer Shlomovits][] a décrit certains de ces schémas ECDSA d'agrégation de clés et de signatures à seuil, et a
  montré combien d'implémentations de ces schémas contenaient des bogues en raison d'hypothèses erronées lors de l'optimisation des
  algorithmes. (pas de transcription disponible).

## Prise en charge de l'envoi vers Bech32

*Semaine 14 sur 24 d'une [série][bech32 series] sur la manière de permettre aux personnes que vous payez d'accéder à tous les avantages de
segwit.*

{% comment %}<!-- weekly reminder for harding: check Bech32 Adoption
wiki page for changes -->{% endcomment %}

{% include specials/bech32/fr/14-security.md %}

## Changements notables dans le code et la documentation

*Changements notables cette semaine dans [Bitcoin Core][bitcoin core repo], [LND][lnd repo], [C-Lightning][c-lightning repo],
[Eclair][eclair repo], [libsecp256k1][libsecp256k1 repo], et [Bitcoin Improvement Proposals (BIPs)][bips repo].*

- [Bitcoin Core #15024][] permet au RPC `importmulti` de dériver des clés privées spécifiques en utilisant un [descripteur de script de
  sortie][output script descriptors], puis d'importer les clés résultantes.

- [Bitcoin Core #15834][] corrige le bogue de relais de transaction introduit dans [#14897][Bitcoin Core #14897] où un nœud cessait parfois
  de recevoir toute nouvelle transaction du mempool malgré une bonne connexion à d'autres nœuds (voir le [Bulletin #43][news43 merges] pour
  les détails et les atténuations précédentes, ou [#15776][Bitcoin Core #15776] pour une excellente description du bogue et d'une solution
  initialement proposée).

- [LND #3133][] ajoute la prise en charge des clients et watchtowers « altruistes ». Les watchtowers envoient des transactions de remède en
  cas de violation (transactions de justice) au nom de clients actuellement hors ligne afin de garantir que les contreparties de ces clients
  ne puissent voler aucun argent. Le watchtower idéal pour un déploiement général est incité à faire cela en recevant une modeste récompense
  monétaire pour l'envoi de transactions de remède, mais la gestion de cette incitation ajoute de la complexité---ainsi cette version
  initiale du système complet utilise des watchtowers altruistes plus simples qui ne reçoivent aucune récompense via le protocole mais
  fournissent autrement à la fois les composants client et serveur pour une application complète. Vous pouvez configurer un watchtower pour
  vos propres canaux ou utiliser les watchtowers d'amis fiables. Tous les paramètres de configuration nécessaires sont documentés dans
  l'aide d'exécution de LND. Le développeur Will O'Beirne propose également un [tutoriel d'exemple][watchtower tutorial] qui vous aide à
  configurer des watchtowers, à tenter de violer un canal de test, puis à observer le watchtower protéger les fonds de ce canal.

- [LND #3140][] ajoute la prise en charge de l'augmentation de frais par RBF et CPFP lorsque LND envoie des transactions de sweep en
  utilisant un ou plusieurs de ses UTXOs onchain.

- [LND #3134][] permet aux utilisateurs d'intégrer LND avec la solution de supervision [Prometheus][] pour collecter des statistiques et
  envoyer des alertes.

- [C-Lightning #2672][] ajoute de nouveaux RPC qui peuvent être utilisés pour ouvrir un canal en utilisant des fonds d'un portefeuille
  externe. Le RPC `fundchannel_start` commence l'ouverture d'un nouveau canal avec un nœud spécifié et renvoie une adresse bech32 que le
  portefeuille externe doit payer *en utilisant uniquement des entrées segwit et sans diffuser la transaction.* Lorsque cette transaction a
  été créée, sa forme sérialisée peut être fournie au RPC `fundchannel_complete` pour terminer en toute sécurité la négociation du canal et
  diffuser la transaction. Alternativement, le RPC `fundchannel_cancel` peut être appelé pour annuler la configuration du canal avant que
  des fonds ne soient envoyés. Comme la plupart des portefeuilles externes diffusent automatiquement les transactions, ces options doivent
  être activées explicitement à l'aide d'une option de configuration---mais elles rendent possible une meilleure intégration directe des
  portefeuilles externes avec C-Lightning.

- [C-Lightning #2700][] limite la quantité de gossip demandée en ne demandant du gossip qu'à un sous-ensemble des pairs d'un nœud. Cela
  poursuit le travail mené dans toutes les principales implémentations LN pour essayer de réduire la quantité de données envoyées via le
  gossip maintenant que le réseau est passé à des milliers de pairs.

- [C-Lightning #2699][] étend le RPC `fundchannel` avec un nouveau paramètre `utxo` qui permet à l'utilisateur de spécifier lesquels des
  UTXOs du portefeuille intégré de C-Lightning utiliser pour financer un nouveau canal.

- [C-Lightning #2696][] ajoute une nouvelle méthode RPC `listtransactions` qui liste toutes les transactions onchain créées par le programme
  et à quoi elles ont servi (configuration, fermeture unilatérale, fermeture mutuelle, ou anti-triche). D'autres changements dans cette PR
  garantissent que toutes les données nécessaires pour fournir ces résultats sont stockées dans la base de données.

- [Eclair #1009][] permet à Eclair de rechercher parmi les annonces de nœuds propagées par gossip afin de trouver l'adresse IP des pairs de
  canal par leurs pubkeys au cas où un pair serait déconnecté et verrait son adresse IP changer.

- [BIPs #555][] ajoute [BIP136][] pour les positions de transactions encodées en bech32 dans la chaîne de blocs. Par exemple, l'identifiant
  de position de la première transaction de la chaîne (la transaction de génération du bloc Genesis) est `tx1:rqqq-qqqq-qmhu-qhp`. Cette
  idée a d'abord été [proposée][bech32 pos ref] à la liste de diffusion Bitcoin-Dev il y a plus de deux ans avec des [cas d'utilisation
  suggérés][pos ref anchor] incluant l'identification de quelles transactions contiennent des informations utiles à des applications
  tierces, telles que des références d'identité décentralisée horodatées.

{% include linkers/issues.md issues="15024,2696,1009,15834,3133,3140,3134,2700,2699,555,2672,14897,15776" %}
[bech32 series]: /fr/bech32-sending-support/
[bech32 pos ref]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2017-May/014396.html
[news43 merges]: /fr/newsletters/2019/04/23/#changements-notables-dans-le-code-et-la-documentation
[cl rc]: https://github.com/ElementsProject/lightning/tags
[lnd rc]: https://github.com/LightningNetwork/lnd/releases
[snigirev post]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/lightning-dev/2019-June/002009.html
[ecdh]: https://en.wikipedia.org/wiki/Elliptic-curve_Diffie%E2%80%93Hellman
[decker spontaneous]: https://github.com/cdecker/lightning/tree/stepan-pay
[jager delays]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/lightning-dev/2019-June/002015.html
[bb website]: https://breaking-bitcoin.com/
[bb sat video]: https://www.youtube.com/watch?v=DKOG0BQMmmg
[bb sun video]: https://www.youtube.com/watch?v=DqhxPWsJFZE
[bb transcripts]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/
[bb belcher video]: https://youtu.be/DKOG0BQMmmg?t=8266
[Chris Belcher]: https://twitter.com/chris_belcher_
[belcher privacy review]: https://en.bitcoin.it/wiki/Privacy
[bb belcher transcript]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/breaking-bitcoin-privacy/
[bb dong video]: https://youtu.be/DKOG0BQMmmg?t=19828
[Carl Dong]: https://twitter.com/carl_dong
[gitian]: https://gitian.org/
[guix]: https://www.gnu.org/software/guix/
[bb dong transcript]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/bitcoin-build-system/
[bb nick video]: https://youtu.be/DKOG0BQMmmg?t=21860
[Jonas Nick]: https://twitter.com/n1ckler
[bg taproot]: /en/newsletters/2019/05/14/#overview-of-the-taproot--tapscript-proposed-bips
[bb nick transcript]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/secure-protocols-bip-taproot/
[bb guillemet video]: https://youtu.be/DqhxPWsJFZE?t=9534
[Charles Guillemet]: https://twitter.com/p3b7_
[bb guillemet transcript]: http://diyhpl.us/wiki/transcripts/breaking-bitcoin/2019/extracting-seeds-from-hardware-wallets/
[bb shlomovits video]: https://youtu.be/DqhxPWsJFZE?t=15879
[Omer Shlomovits]: https://twitter.com/OmerShlomovits
[watchtower tutorial]: https://github.com/wbobeirne/watchtower-example
[prometheus]: https://prometheus.io/
[pos ref anchor]: https://github.com/bitcoin/bips/pull/555#issuecomment-315517707
[le bulletin #30]: /fr/newsletters/2019/01/22/#pr-ouverte-pour-les-paiements-ln-spontanes
[output script descriptors]: https://github.com/bitcoin/bitcoin/blob/master/doc/descriptors.md
