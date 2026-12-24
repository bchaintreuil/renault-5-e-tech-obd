# Architecture en schémas

English version: [../en/10-architecture.md](../en/10-architecture.md)

Ces schémas montrent les adresses qui répondent au diagnostic et les valeurs que nous avons comparées. Ce n'est pas un plan de câblage : ni les réseaux de données internes, ni la place des calculateurs dans la voiture n'ont été relevés. Une seule voiture a été étudiée (année-modèle 2026, 52 kWh), à un seul niveau de logiciel, et un calculateur muet pendant nos sondages n'apparaît pas ici.

Mots utiles : un calculateur se joint par une adresse, de format 29 ou 11 bits. Le Mode 01 pose des questions normalisées, le service 22 des questions propres au constructeur. Un PID ou un DID est le numéro d'une lecture.

## Sur la voiture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/car-dark.svg">
  <img alt="Petite voiture vue de côté : dix organes numérotés et les adresses des calculateurs liés, listées dans l'inventaire." src="figures/car-light.svg" width="400">
</picture>

Le dessin est un schéma de principe. Les batteries, le moteur, la prise de charge, le radar et la caméra sont placés comme sur les images de la notice d'utilisation, le reste selon l'usage courant. L'inventaire complet est dans [02-ecus.md](02-ecus.md).

## Les calculateurs par fonction

```mermaid
block
  columns 3
  h1["<b>Traction et recharge</b>"]:3
  DA["<b>DA</b><br/>superviseur"] DB["<b>DB</b><br/>batterie"] DC["<b>DC</b><br/>isolement"]
  DF["<b>DF</b><br/>onduleur"] DD["<b>DD</b><br/>recharge, 12 V"] E7D8["<b>7D8</b><br/>modem charge"]
  h2["<b>Freinage et direction</b>"]:3
  E2D["<b>2D</b><br/>freinage"] E742["<b>742</b><br/>direction"] E70C["<b>70C</b><br/>châssis"]
  h3["<b>Équipements</b>"]:3
  E743["<b>743</b><br/>tableau de bord"] E714["<b>714</b><br/>multimédia"] E7AA["<b>7AA</b><br/>chargeur tél."]
  E745["<b>745</b><br/>habitacle"] E799["<b>799</b><br/>accès sans clé"] E74D["<b>74D</b><br/>réseau 12 V"]
  h4["<b>Thermique</b>"]:3
  E744["<b>744</b><br/>climatisation"] E98["<b>98</b><br/>second, rôle à établir"]:2
  h5["<b>Communication</b>"]:2 h6["<b>Non identifié</b>"]
  D4["<b>D4</b><br/>passerelle"] E7CA["<b>7CA</b><br/>télématique"] E7F1["<b>7F1</b>"]
  h7["<b>Aides à la conduite et sécurité</b>"]:3
  E723["<b>723</b><br/>radar avant"] E7DC["<b>7DC</b><br/>caméra avant"] E74E["<b>74E</b><br/>aide parking"]
  E752["<b>752</b><br/>airbags"] E73F["<b>73F</b><br/>bruiteur piétons"] space
  v1["&nbsp;"]:3
  v2["&nbsp;"]:3
  classDef titre fill:none,stroke:none
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef b11 fill:#007d5f,stroke:#007d5f,color:#ffffff
  classDef d29 fill:#1f6feb,stroke:#f0b429,stroke-width:3px,stroke-dasharray:6 4,color:#ffffff
  classDef d11 fill:#007d5f,stroke:#f0b429,stroke-width:3px,stroke-dasharray:6 4,color:#ffffff
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  class h1,h2,h3,h4,h5,h6,h7,v1,v2 titre
  class DA,DB,DD,DF,E2D,D4 b29
  class DC,E98 d29
  class E7D8,E742,E7DC,E74E,E752,E73F,E743,E714,E7AA,E745,E799,E74D,E744,E7CA b11
  class E723,E70C d11
  class E7F1 gris
```

Bleu : adresse 29 bits. Vert : adresse 11 bits. Gris : adresse 11 bits qui répond sans se nommer. Bordure jaune en pointillés : fonction déduite (indice 3 ou 4) ; les autres se nomment elles-mêmes (indice 5). `DB` et `DC` sont deux adresses d'un même boîtier ; `DC` n'a rien à voir avec le courant continu. Le classement par fonction est le nôtre.

## Ce qui répond, selon la question

```mermaid
block
  columns 3
  P["<b>Prise OBD</b><br/>téléphone et adaptateur"]:3
  a1["▼"] a2["▼"] a3["▼"]
  M["<b>Mode 01</b><br/>question à tous"] A["<b>Service 22</b><br/>adresse 29 bits"] B["<b>Service 22</b><br/>adresse 11 bits"]
  b1["▼"] b2["▼"] b3["▼"]
  M1["<b>3 répondent</b><br/>DA, DB, DD"] A1["<b>8 adresses</b><br/>2 761 DIDs"] B1["<b>17 adresses</b><br/>liste non publiée"]
  v1["&nbsp;"]:3
  N["<b>Aucun calculateur trouvé pour</b><br/>sélecteur, commodos, caméra de recul"]:2 space
  v2["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef b11 fill:#007d5f,stroke:#007d5f,color:#ffffff
  classDef manque fill:none,stroke:#8b949e,stroke-width:2px,stroke-dasharray:3 4
  class P gris
  class a1,a2,a3,b1,b2,b3 fleche
  class M,A,M1,A1 b29
  class B,B1 b11
  class N manque
  class v1,v2 vide
```

Bleu : 29 bits. Vert : 11 bits. Les 2 761 DIDs sont ceux des huit adresses 29 bits, pas de toute la voiture ; en 11 bits, un calculateur a été balayé en entier et un autre en partie. Posée en 11 bits, la question du Mode 01 reste sans réponse. La liste du bas est partielle : ces fonctions sont peut-être dans un autre calculateur, à une adresse muette, hors d'atteinte ou absentes de cette voiture. La passerelle `D4` est sans doute entre la prise et les réseaux internes ; sa place n'a pas été vérifiée.

## Ce que le superviseur recopie

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  DB["<b>DB</b><br/>batterie"] DD["<b>DD</b><br/>recharge, 12 V"] E2D["<b>2D</b><br/>freinage"]
  q1["niveau de charge,<br/>tension, courant,<br/>températures"] q2["secteur,<br/>courant du<br/>réseau 12 V"] q3["vitesse"]
  a1["▼"] a2["▼"] a3["▼"]
  DA["<b>DA superviseur</b><br/>recopie, souvent avec moins de décimales"]:3
  q4["donne aussi des états : prête à rouler, sélecteur,<br/>prise branchée, recharge en cours"]:3
  v1["&nbsp;"]:3
  N["<b>Trop peu suivis pour comparer</b><br/>DF, DC, 98, D4 et le bus 11 bits"]:2 space
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef val fill:none,stroke:#1f6feb
  classDef manque fill:none,stroke:#8b949e,stroke-width:2px,stroke-dasharray:3 4
  class DA,DB,DD,E2D b29
  class q1,q2,q3,q4 val
  class a1,a2,a3 fleche
  class N manque
  class v0,v1 vide
```

Une flèche signifie que la même valeur a été lue des deux côtés. Le sens est déduit du rôle de chaque calculateur et, pour la batterie, des décimales perdues ou d'un retard : aucun message interne n'a été observé. D'autres échanges existent, par exemple l'odomètre que la batterie recopie.

## Le chemin de l'énergie

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  CH["<b>DD chargeur</b><br/>prise secteur"] BOR["<b>borne rapide</b>"] BAT["<b>DB batterie</b>"]
  a1["▼"] a2["▼"] a3["▲▼"]
  HT["<b>réseau haute tension</b>"]:3
  b1["▲▼"] b2["▼"] b3["▼"]
  OND["<b>DF onduleur</b>"] CONV["<b>DD</b><br/>convertisseur"] CLIM["<b>compresseur</b>,<br/>chauffage batterie"]
  c1["▲▼"] c2["▼"] space
  MOT["<b>moteur</b>"] BT["<b>réseau 12 V</b>"] space
  v1["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef ht fill:#b45309,stroke:#b45309,color:#ffffff
  class CH,BAT,OND,CONV b29
  class BOR,CLIM,MOT,BT gris
  class a1,a2,a3,b1,b2,b3,c1,c2 fleche
  class HT ht
  class v0,v1 vide
```

Bleu : élément dont nous lisons le calculateur. Gris : autre élément du circuit. `DD` apparaît deux fois : le même boîtier recharge la batterie sur le secteur et alimente le réseau 12 V. Une flèche double marque une énergie qui va dans les deux sens.

C'est un schéma de principe, pas un plan électrique. Nos bilans de puissance confirment les grands échanges, pas les points de branchement : la place des contacteurs de la batterie et l'arrivée exacte de la borne rapide ne sont pas établies. L'aller-retour vers le moteur est déduit du couple, du régime et de l'énergie récupérée. Le chauffage de l'habitacle et l'alimentation d'un appareil par la voiture (V2L) n'ont pas été mesurés.

## Une valeur, trois lectures

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  DB["<b>DB batterie</b><br/>produit la charge utilisateur"]:2 DA["<b>DA superviseur</b><br/>la recopie"]
  a1["▼"] a2["▼"] a3["▼"]
  S["<b>Service 22</b><br/>DB 9002"] M["<b>Mode 01</b><br/>PID 5B"] C["<b>Service 22</b><br/>DA 026F"]
  s1["au centième<br/>de point"] m1["jusqu'à 1,3 point<br/>trop bas"] c1["à 0,05 point<br/>près"]
  s2["<b>lecture<br/>conseillée</b>"] m2["jusqu'à 1,25 s<br/>de retard"] c2["jusqu'à 0,5 s<br/>de retard"]
  v1["&nbsp;"]:3
  v2["&nbsp;"]:3
  v3["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef mieux fill:none,stroke:#1f6feb,stroke-width:2px
  classDef val fill:none,stroke:#57606a
  class DB,DA gris
  class S b29
  class M,C gris
  class s1,s2 mieux
  class m1,c1,m2,c2 val
  class a1,a2,a3 fleche
  class v0,v1,v2,v3 vide
```

La lecture conseillée est la colonne de gauche. Le Mode 01 vient du même calculateur, mais il tronque la valeur et arrive plus tard. Les écarts ont été relevés sur une voiture, quand la valeur est stable. La charge utilisateur n'est pas le pourcentage du tableau de bord.
