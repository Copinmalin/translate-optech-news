---
title: 'Bulletin Hebdomadaire Bitcoin Optech #52'
permalink: /fr/newsletters/2019/06/26/
name: 2019-06-26-newsletter-fr
slug: 2019-06-26-newsletter-fr
type: newsletter
layout: newsletter
lang: fr
---
Le bulletin de cette semaine annonce une divulgation prochaine de vulnérabilités mineures pour les anciennes versions de Bitcoin Core,
suggère de poursuivre les tests des RC pour les logiciels LN, et décrit une technique proposée pour rendre les nœuds Bitcoin Core un peu
plus résistants aux attaques par eclipse. Sont également inclus nos sections habituelles sur la prise en charge de l'envoi vers bech32, les
sujets populaires de Stack Exchange, et les changements notables apportés aux projets d'infrastructure Bitcoin populaires.

{% comment %}<!-- include references.md below the fold but above any Jekyll/Liquid variables-->{% endcomment %}
{% include references.md %}

## Mesures à prendre

- **Mettre à jour Bitcoin Core au moins vers la version 0.17.1 :** deux vulnérabilités mineures qui affectent les anciennes versions de
  Bitcoin Core doivent être [divulguées][vulnerabilities announce] aux alentours du 1er août. Aucune de ces vulnérabilités n'affecte la
  version 0.17.1 (publiée le 25 décembre 2018) ni les versions ultérieures. Nous exprimons notre gratitude au contributeur de Bitcoin Core
  practicalswift pour avoir signalé ces vulnérabilités.

- **Aider à tester les RC de C-Lightning et LND :** [C-Lightning][cl rc] et [LND][lnd rc] sont tous deux en cours de test de versions
  candidates (RC) pour leurs prochaines versions. Les utilisateurs expérimentés de l'un ou l'autre programme sont encouragés à aider à
  tester les RC afin que les bogues restants puissent être identifiés et corrigés avant leurs versions finales.

## Nouvelles

- **Différencier les pairs selon l'ASN plutôt que le préfixe d'adresse :** une [attaque par eclipse][eclipse attack] empêche un nœud complet
  d'établir ne serait-ce qu'une connexion à un autre nœud honnête, permettant à l'attaquant d'empêcher le nœud d'apprendre quelle chaîne de
  blocs possède la plus grande preuve de travail ou de diffuser des transactions sensibles au facteur temps. Pour aider à prévenir les
  attaques par eclipse, un nœud complet Bitcoin Core répartit normalement ses huit connexions sortantes entre des nœuds dont les adresses IP
  diffèrent sur leurs 16 premiers bits (c.-à-d. /16). De nombreux FAI ne disposent que d'adresses IP dans un petit nombre de différentes
  plages /16 ou attribuent leurs adresses à leurs clients d'une manière qui rend difficile pour ceux-ci de choisir quel préfixe ils
  obtiennent, ce qui rend plus difficile pour un attaquant d'acquérir une grande diversité d'adresses IP à partir desquelles il peut mener
  une attaque par eclipse.

  Cependant, il existe de grands FAI tels que des opérations d'informatique en nuage qui gèrent plusieurs installations utilisant chacune
  des plages IP différentes, ce qui permet aux clients d'acquérir plus facilement des adresses provenant de plusieurs préfixes. Une solution
  possible à ce problème serait de suivre quelles adresses IP sont contrôlées par quels FAI puis de répartir les connexions sortantes du
  nœud entre différents FAI indépendamment des adresses qu'ils utilisent. Par exemple, cela pourrait permettre de regrouper toutes les
  adresses IP d'Amazon AWS, quelle que soit la région utilisée par le client pour ses serveurs.

  Les informations reliant FAI et adresses IP sont disponibles à partir d'une table de routage de l'Internet entier. Malheureusement, ces
  tables dépassent un gigaoctet de taille---trop volumineuses pour être incluses en pratique avec les nœuds complets. Pieter Wuille a
  travaillé sur un encodage compact de seulement l'information nécessaire pour identifier différents FAI par leurs adresses IP (en utilisant
  le numéro de système autonome du FAI, ASN). La table de Wuille réduit les besoins supplémentaires de stockage à environ 1 Mo. Lors de la
  [réunion IRC de cette semaine][core dev meeting] des développeurs de Bitcoin Core, Wuille et Matt Corallo ont demandé si 1 Mo de données
  supplémentaires était suffisamment faible pour être distribué avec Bitcoin Core afin d'améliorer sa capacité à garantir des connexions à
  des pairs sur différents réseaux. Les participants à la réunion ont exprimé leur soutien à l'idée avant de passer du temps à débattre de
  certains détails d'implémentation. Sur la base de ces retours, nous nous attendons à voir davantage de développement de cette idée. <!-- skip-duplicate-words-test -->

## Prise en charge de l'envoi vers Bech32

*Semaine 15 sur 24 d'une [série][bech32 series] sur la possibilité de permettre aux personnes que vous payez d'accéder à tous les avantages
de segwit.*

{% comment %}<!-- weekly reminder for harding: check Bech32 Adoption
wiki page for changes -->{% endcomment %}

{% include specials/bech32/fr/15-data-entry.md %}

## Questions et réponses sélectionnées de Bitcoin Stack Exchange

*[Bitcoin Stack Exchange][bitcoin.se] est l'un des premiers endroits où les contributeurs d'Optech cherchent des réponses à leurs
questions---ou quand nous avons quelques moments libres pour aider les utilisateurs curieux ou confus. Dans cette rubrique mensuelle, nous
mettons en lumière certaines des questions et réponses les mieux votées postées depuis notre dernière mise à jour.*

{% comment %}<!-- https://bitcoin.stackexchange.com/search?tab=votes&q=created%3a1m..%20is%3aanswer -->{%
endcomment %}
{% assign bse = "https://bitcoin.stackexchange.com/a/" %}

- [Comment puis-je atténuer les préoccupations concernant la gap limit ?]({{bse}}88128) Enrique s'interroge sur la perte potentielle de
  fonds lors de l'utilisation d'un portefeuille HD et du dépassement de la limite d'écart d'adresses. Andrew Chow et Bitcoin Holder
  expliquent que, bien qu'il n'y ait pas de perte de fonds lors du dépassement de la gap limit, la limite doit être prise en compte lors de
  la restauration à partir d'une sauvegarde ou de la génération d'adresses en dehors du portefeuille.

- [Comment les nœuds bitcoin mettent-ils à jour l'ensemble UTXO lorsque leurs derniers blocs sont remplacés ?]({{bse}}87991) Pieter Wuille
  décrit comment les "[fichiers undo][undo files]" sont utilisés pour mettre à jour l'ensemble UTXO après une réorganisation de bloc.

- [Y a-t-il une raison pour laquelle Bitcoin Core n'implémente pas BIP39 ?]({{bse}}88237) Andrew Chow explique comment la structure actuelle
  du portefeuille de Bitcoin Core, ainsi que les préoccupations de sécurité concernant l'utilisation de PBKDF2 par [BIP39][], créent des
  obstacles à son implémentation.

- [Une signature/clé privée est-elle requise pour accepter un paiement sur le Lightning Network ?]({{bse}}88201) Yuya Ogawa pose une
  question sur la possibilité d'accepter des paiements Lightning sans avoir à conserver une clé privée en ligne. Rene Pickhardt souligne que
  non seulement [BOLT11][] exige des factures signées, mais que la mise à jour des canaux nécessite également des signatures et donc des
  clés privées.

## Changements notables dans le code et la documentation

*Changements notables cette semaine dans [Bitcoin Core][bitcoin core repo], [LND][lnd repo], [C-Lightning][c-lightning repo],
[Eclair][eclair repo], [libsecp256k1][libsecp256k1 repo], et [Bitcoin Improvement Proposals (BIPs)][bips repo].*

- [Bitcoin Core #13756][] ajoute une RPC `setwalletflag` qui peut être utilisée pour activer ou désactiver des indicateurs pour le
  portefeuille, y compris un nouvel indicateur `avoid_reuse` qui (lorsqu'il est activé) empêchera le portefeuille de dépenser des bitcoins
  reçus sur une adresse que le portefeuille a déjà utilisée pour dépenser. Cela empêche les analystes de la chaîne de blocs de pouvoir
  associer plusieurs dépenses au même portefeuille via la réutilisation d'adresse de dépense---une attaque contre la confidentialité souvent
  exploitée à l'aide d'[attaques dust][dust attacks]. Ce nouvel indicateur est désactivé par défaut mais, lorsqu'il est activé, il peut être combiné
  avec l'option de configuration `avoidpartialspends` décrite dans le [Bulletin #6][le bulletin #6] afin de s'assurer que tous les bitcoins reçus jusqu'à présent sur la même adresse
  sont dépensés en même temps, garantissant qu'il n'en reste aucun dans un solde qui nécessite de passer une option spéciale pour être
  dépensé.

- [Bitcoin Core #15651][] fait en sorte que Bitcoin Core se lie toujours au port par défaut lorsqu'il écoute sur Tor (par ex. le port 8333
  pour le mainnet), même s'il est configuré pour écouter sur un autre port pour le trafic clearnet normal. Le comportement précédent où il
  écoutait sur le port personnalisé sur toutes les interfaces rendait facile la découverte de l'identité clearnet de tout nœud Tor utilisant
  un port Bitcoin personnalisé.

- [Bitcoin Core #16171][] supprime l'option de configuration `mempoolreplacement`. Cette option configurait si oui ou non le nœud
  accepterait des remplacements de transactions dans son mempool selon les règles opt-in Replace-by-Fee (RBF) de [BIP125][]. Cette option a
  été ajoutée au [dernier moment][Bitcoin Core #7386] pendant le cycle de publication de la version 0.12 et des développeurs ont [fait
  valoir][sdaftuar rbf] qu'elle n'est presque jamais ce que les mineurs ou les opérateurs de nœuds veulent---les mineurs parce qu'elle
  réduit leur rentabilité et les opérateurs de nœuds parce que, même si l'opérateur n'aime pas l'opt-in RBF, désactiver cette option les
  empêche de recevoir des avertissements sur les remplacements. Les utilisateurs qui n'aiment pas RBF feraient mieux d'ignorer les
  transactions qui utilisent l'opt-in RBF jusqu'à ce qu'elles aient été confirmées (comme [décrit dans BIP125][bip125 recv wallet policy]).
  On pense que presque tous les nœuds utilisent actuellement l'option par défaut et le seul mineur connu pour avoir récemment utilisé
  l'option a confirmé qu'il s'agissait d'une mauvaise configuration de leur part, donc l'option est supprimée par manque d'utilisation et
  parce qu'il n'y a aucune raison de recommander à quiconque de l'utiliser.

- [Bitcoin Core #16026][] fait en sorte que les RPC `createmultisig` et `addmultisigaddress` renvoient toujours une adresse multisig P2SH
  héritée si l'une des clés publiques utilisées est une [clé publique non compressée][uncompressed pubkeys]. Conformément à [BIP143][], les
  clés publiques non compressées ne doivent pas être utilisées avec la version actuelle de segwit (version 0). Bitcoin Core ne relayera pas
  les dépenses depuis des sorties segwit qui utilisent des clés publiques non compressées et il est possible qu'un futur soft fork les rende
  définitivement impossibles à dépenser.

{% include linkers/issues.md issues="13756,15651,16171,7386,16026" %}
[bech32 series]: /fr/bech32-sending-support/
[bip125 recv wallet policy]: https://github.com/bitcoin/bips/blob/master/bip-0125.mediawiki#receiving-wallet-policy
[dust attacks]: {{bse}}81509
[cl rc]: https://github.com/ElementsProject/lightning/tags
[lnd rc]: https://github.com/LightningNetwork/lnd/releases
[sdaftuar rbf]: https://github.com/bitcoin/bitcoin/pull/16171#issuecomment-500393271
[uncompressed pubkeys]: https://btcinformation.org/en/developer-guide#public-key-formats
[undo files]: https://en.bitcoin.it/wiki/Data_directory#locks_subdirectory
[vulnerabilities announce]: https://gnusha.org/url/https://lists.linuxfoundation.org/pipermail/bitcoin-dev/2019-June/017040.html
[eclipse attack]: https://eprint.iacr.org/2015/263.pdf
[core dev meeting]: http://www.erisian.com.au/meetbot/bitcoin-core-dev/2019/bitcoin-core-dev.2019-06-20-19.01.log.html#l-36
[le bulletin #6]: /fr/newsletters/2018/07/31/#bitcoin-core-12257
