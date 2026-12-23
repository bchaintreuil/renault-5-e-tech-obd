# ECU 0xDB : BMS de la batterie de traction (LBC)

Requête `18DADBF1`, réponse `18DAF1DB`, service UDS `22`. Nom réseau (`F011`) : `RE2CADBMS3`.

428 DIDs répondent : 307 identifiés, 32 probables, 89 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-db-bms.md](../../en/pids/ecu-db-bms.md)

## Identifiés (307)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 9001 | 2 | 5/5 | Charge réelle du pack, BSOC (%) (CanZE : Battery SOC(Zxx_bsoc_avg) ; Real State of Charge) | (raw - 300) x 0,01 [%] | 0x14B4 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; le décalage de 300 est confirmé par le superviseur, qui publie la même valeur (DADA 223011), dans cinq relevés ; reste entre ses bornes 2291B9 et 2291BA ; ni la charge utilisateur (229002) ni celle du tableau de bord ; non lue à un niveau de charge élevé |
| 9002 | 2 | 5/5 | Charge utilisateur, USOC (%) (CanZE : Battery USOC(Wxx_usoc_avg)) | raw x 0,01 [%] | 0x1388 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; tronquée par le PID $5B du Mode 01 (22F45B), arrondie par le superviseur (DADA 2201B9) ; ce n'est pas le pourcentage du tableau de bord : charge affichée = (cette valeur - 2,9) / 0,95, arrondie, vérifié jusqu'à 10 % affichés environ ; la voiture garde donc une marge d'environ 3 points en bas et 2 en haut |
| 9005 | 2 | 5/5 | Tension du pack (V) (CanZE : Pack Voltage) | raw/10 [V] | 0x0E10 -> 360 V | CanZE Zoe Ph2, OBDb Renault-Scenic ; égale à la somme des tensions des 92 cellules (229006) à 0,01 % près environ ; le nom « open circuit voltage » et l'échelle /100 du signalset OBDb d'origine ne tiennent pas |
| 9006 | 4 | 5/5 | Somme des tensions des cellules (V) (CanZE : Sum of all Cell Voltage) | raw/1024 [V] | 0x0005A000 -> 360 V | CanZE Zoe Ph2, OBDb Nissan-Ariya ; égale à la somme des 92 cellules lues dans le même cycle à 0,01 % près environ ; l'échelle /69632 du signalset OBDb d'origine (moyenne de 68 cellules) ne convient pas à un pack de 92 cellules |
| 9007 | 2 | 5/5 | Tension de la cellule la plus haute (V) (CanZE : Maximum Cell Voltage(Wxx_cell_v_max)) | raw/1024 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; égale au maximum des 92 cellules lues dans le même cycle, à un pas près |
| 9008 | 1 | 5/5 | Rang de la cellule à la tension la plus haute (CanZE : Number of Maximum Cell Voltage(Wxx_cell_v_max_nr)) | raw, compté à partir de 0 : numéro de cellule = raw + 1 |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; contrôlé contre les 92 cellules lues dans le même cycle |
| 9009 | 2 | 5/5 | Tension de la cellule la plus basse (V) (CanZE : Minimum Cell Voltage(Wxx_cell_v_min)) | raw/1024 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; suit le minimum des 92 cellules lues dans le même cycle, quelques pas au-dessus (les cellules sont lues sur plusieurs secondes) |
| 900A | 1 | 5/5 | Rang de la cellule à la tension la plus basse (CanZE : Number of Minimum Cell Voltage(Wxx_cell_v_min_nr)) | raw, compté à partir de 0 : numéro de cellule = raw + 1 |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; contrôle faible : une seule valeur vue, 0, ce qui exclut un compte à partir de 1 |
| 900D | 4 | 5/5 | Courant du pack, valeur CAN (A) (CanZE : Instant Current of Battery(Wxx_bat_i_10ms_out)) | (raw - 48000) x 0,025 [A], positif en charge | 0x0000BD10 -> 10 A | CanZE Zoe Ph2 ; même grandeur que 229284, de signe opposé, à courant stable dans les deux types de charge ; non tranché en roulant, où le courant change plus vite que les lectures |
| 9011 | 2 | 5/5 | Tension d'alimentation 12 V vue par le BMS (V) (CanZE : Low Voltage Supply(Wxx_raw_14v_mes)) | raw/1024 [V] | 0x3600 -> 13.5 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; suit la tension 12 V du superviseur (DADA 220129) dans les deux types de charge ; l'échelle /1024 vient de la source : la mesure seule n'exclut pas tout à fait /1000 |
| 9012 | 2 | 5/5 | Température moyenne de la batterie (°C) (CanZE : Average Temperature(Wxx_temp_avg)) | (raw - 640) x 0,0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; moyenne des 12 sondes 229131 à 22913C, à un pas près |
| 9013 | 2 | 5/5 | Température la plus basse de la batterie (°C) (CanZE : Minimum Temperature(Wxx_temp_min)) | (raw - 640) x 0,0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, CanZE Zoe Ph2 ; minimum des 12 sondes 229131 à 22913C |
| 9014 | 2 | 5/5 | Température la plus haute de la batterie (°C) (CanZE : Maximum Temperature(Wxx_temp_max)) | (raw - 640) x 0,0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; maximum des 12 sondes 229131 à 22913C |
| 9018 | 2 | 5/5 | Puissance de charge maximale admise par la batterie, après restriction (kW) (CanZE : Maximum Charge Power(Wxx_chg_pw)) | raw x 0,01 [kW] | 0x1388 -> 50 kW | OBDb Renault-Captur, CanZE Zoe Ph2 ; en charge rapide, la puissance réelle s'y cale une fois stable, et la dépasse par moments de quelques kilowatts dans les premières minutes : ce n'est pas un plafond jamais franchi ; rien de conclu en charge alternative ni en roulant, où elle n'est jamais approchée |
| 9021 | 2 | 5/5 | Tension de la cellule n° 1 (CanZE : Cell 1 Voltage(Wtx_cell_v[0]) ; Cell 01 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9022 | 2 | 5/5 | Tension de la cellule n° 2 (CanZE : Cell 2 Voltage(Wtx_cell_v[1]) ; Cell 02 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9023 | 2 | 5/5 | Tension de la cellule n° 3 (CanZE : Cell 3 Voltage(Wtx_cell_v[2]) ; Cell 03 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9024 | 2 | 5/5 | Tension de la cellule n° 4 (CanZE : Cell 4 Voltage(Wtx_cell_v[3]) ; Cell 04 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9025 | 2 | 5/5 | Tension de la cellule n° 5 (CanZE : Cell 5 Voltage(Wtx_cell_v[4]) ; Cell 05 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9026 | 2 | 5/5 | Tension de la cellule n° 6 (CanZE : Cell 6 Voltage(Wtx_cell_v[5]) ; Cell 06 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9027 | 2 | 5/5 | Tension de la cellule n° 7 (CanZE : Cell 7 Voltage(Wtx_cell_v[6]) ; Cell 07 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9028 | 2 | 5/5 | Tension de la cellule n° 8 (CanZE : Cell 8 Voltage(Wtx_cell_v[7]) ; Cell 08 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9029 | 2 | 5/5 | Tension de la cellule n° 9 (CanZE : Cell 9 Voltage(Wtx_cell_v[8]) ; Cell 09 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902A | 2 | 5/5 | Tension de la cellule n° 10 (CanZE : Cell 10 Voltage(Wtx_cell_v[9]) ; Cell 10 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902B | 2 | 5/5 | Tension de la cellule n° 11 (CanZE : Cell 11 Voltage(Wtx_cell_v[10]) ; Cell 11 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902C | 2 | 5/5 | Tension de la cellule n° 12 (CanZE : Cell 12 Voltage(Wtx_cell_v[11]) ; Cell 12 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902D | 2 | 5/5 | Tension de la cellule n° 13 (CanZE : Cell 13 Voltage(Wtx_cell_v[12]) ; Cell 13 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902E | 2 | 5/5 | Tension de la cellule n° 14 (CanZE : Cell 14 Voltage(Wtx_cell_v[13]) ; Cell 14 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 902F | 2 | 5/5 | Tension de la cellule n° 15 (CanZE : Cell 15 Voltage(Wtx_cell_v[14]) ; Cell 15 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9030 | 2 | 5/5 | Tension de la cellule n° 16 (CanZE : Cell 16 Voltage(Wtx_cell_v[15]) ; Cell 16 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9031 | 2 | 5/5 | Tension de la cellule n° 17 (CanZE : Cell 17 Voltage(Wtx_cell_v[16]) ; Cell 17 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9032 | 2 | 5/5 | Tension de la cellule n° 18 (CanZE : Cell 18 Voltage(Wtx_cell_v[17]) ; Cell 18 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9033 | 2 | 5/5 | Tension de la cellule n° 19 (CanZE : Cell 19 Voltage(Wtx_cell_v[18]) ; Cell 19 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9034 | 2 | 5/5 | Tension de la cellule n° 20 (CanZE : Cell 20 Voltage(Wtx_cell_v[19]) ; Cell 20 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9035 | 2 | 5/5 | Tension de la cellule n° 21 (CanZE : Cell 21 Voltage(Wtx_cell_v[20]) ; Cell 21 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9036 | 2 | 5/5 | Tension de la cellule n° 22 (CanZE : Cell 22 Voltage(Wtx_cell_v[21]) ; Cell 22 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9037 | 2 | 5/5 | Tension de la cellule n° 23 (CanZE : Cell 23 Voltage(Wtx_cell_v[22]) ; Cell 23 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9038 | 2 | 5/5 | Tension de la cellule n° 24 (CanZE : Cell 24 Voltage(Wtx_cell_v[23]) ; Cell 24 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9039 | 2 | 5/5 | Tension de la cellule n° 25 (CanZE : Cell 25 Voltage(Wtx_cell_v[24]) ; Cell 25 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903A | 2 | 5/5 | Tension de la cellule n° 26 (CanZE : Cell 26 Voltage(Wtx_cell_v[25]) ; Cell 26 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903B | 2 | 5/5 | Tension de la cellule n° 27 (CanZE : Cell 27 Voltage(Wtx_cell_v[26]) ; Cell 27 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903C | 2 | 5/5 | Tension de la cellule n° 28 (CanZE : Cell 28 Voltage(Wtx_cell_v[27]) ; Cell 28 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903D | 2 | 5/5 | Tension de la cellule n° 29 (CanZE : Cell 29 Voltage(Wtx_cell_v[28]) ; Cell 29 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903E | 2 | 5/5 | Tension de la cellule n° 30 (CanZE : Cell 30 Voltage(Wtx_cell_v[29]) ; Cell 30 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 903F | 2 | 5/5 | Tension de la cellule n° 31 (CanZE : Cell 31 Voltage(Wtx_cell_v[30]) ; Cell 31 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9041 | 2 | 5/5 | Tension de la cellule n° 32 (CanZE : Cell 32 Voltage(Wtx_cell_v[31]) ; Cell 32 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9042 | 2 | 5/5 | Tension de la cellule n° 33 (CanZE : Cell 33 Voltage(Wtx_cell_v[32]) ; Cell 33 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9043 | 2 | 5/5 | Tension de la cellule n° 34 (CanZE : Cell 34 Voltage(Wtx_cell_v[33]) ; Cell 34 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9044 | 2 | 5/5 | Tension de la cellule n° 35 (CanZE : Cell 35 Voltage(Wtx_cell_v[34]) ; Cell 35 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9045 | 2 | 5/5 | Tension de la cellule n° 36 (CanZE : Cell 36 Voltage(Wtx_cell_v[35]) ; Cell 36 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9046 | 2 | 5/5 | Tension de la cellule n° 37 (CanZE : Cell 37 Voltage(Wtx_cell_v[36]) ; Cell 37 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9047 | 2 | 5/5 | Tension de la cellule n° 38 (CanZE : Cell 38 Voltage(Wtx_cell_v[37]) ; Cell 38 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9048 | 2 | 5/5 | Tension de la cellule n° 39 (CanZE : Cell 39 Voltage(Wtx_cell_v[38]) ; Cell 39 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9049 | 2 | 5/5 | Tension de la cellule n° 40 (CanZE : Cell 40 Voltage(Wtx_cell_v[39]) ; Cell 40 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904A | 2 | 5/5 | Tension de la cellule n° 41 (CanZE : Cell 41 Voltage(Wtx_cell_v[40]) ; Cell 41 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904B | 2 | 5/5 | Tension de la cellule n° 42 (CanZE : Cell 42 Voltage(Wtx_cell_v[41]) ; Cell 42 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904C | 2 | 5/5 | Tension de la cellule n° 43 (CanZE : Cell 43 Voltage(Wtx_cell_v[42]) ; Cell 43 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904D | 2 | 5/5 | Tension de la cellule n° 44 (CanZE : Cell 44 Voltage(Wtx_cell_v[43]) ; Cell 44 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904E | 2 | 5/5 | Tension de la cellule n° 45 (CanZE : Cell 45 Voltage(Wtx_cell_v[44]) ; Cell 45 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 904F | 2 | 5/5 | Tension de la cellule n° 46 (CanZE : Cell 46 Voltage(Wtx_cell_v[45]) ; Cell 46 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9050 | 2 | 5/5 | Tension de la cellule n° 47 (CanZE : Cell 47 Voltage(Wtx_cell_v[46]) ; Cell 47 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9051 | 2 | 5/5 | Tension de la cellule n° 48 (CanZE : Cell 48 Voltage(Wtx_cell_v[47]) ; Cell 48 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9052 | 2 | 5/5 | Tension de la cellule n° 49 (CanZE : Cell 49 Voltage(Wtx_cell_v[48]) ; Cell 49 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9053 | 2 | 5/5 | Tension de la cellule n° 50 (CanZE : Cell 50 Voltage(Wtx_cell_v[49]) ; Cell 50 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9054 | 2 | 5/5 | Tension de la cellule n° 51 (CanZE : Cell 51 Voltage(Wtx_cell_v[50]) ; Cell 51 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9055 | 2 | 5/5 | Tension de la cellule n° 52 (CanZE : Cell 52 Voltage(Wtx_cell_v[51]) ; Cell 52 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9056 | 2 | 5/5 | Tension de la cellule n° 53 (CanZE : Cell 53 Voltage(Wtx_cell_v[52]) ; Cell 53 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9057 | 2 | 5/5 | Tension de la cellule n° 54 (CanZE : Cell 54 Voltage(Wtx_cell_v[53]) ; Cell 54 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9058 | 2 | 5/5 | Tension de la cellule n° 55 (CanZE : Cell 55 Voltage(Wtx_cell_v[54]) ; Cell 55 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9059 | 2 | 5/5 | Tension de la cellule n° 56 (CanZE : Cell 56 Voltage(Wtx_cell_v[55]) ; Cell 56 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905A | 2 | 5/5 | Tension de la cellule n° 57 (CanZE : Cell 57 Voltage(Wtx_cell_v[56]) ; Cell 57 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905B | 2 | 5/5 | Tension de la cellule n° 58 (CanZE : Cell 58 Voltage(Wtx_cell_v[57]) ; Cell 58 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905C | 2 | 5/5 | Tension de la cellule n° 59 (CanZE : Cell 59 Voltage(Wtx_cell_v[58]) ; Cell 59 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905D | 2 | 5/5 | Tension de la cellule n° 60 (CanZE : Cell 60 Voltage(Wtx_cell_v[59]) ; Cell 60 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905E | 2 | 5/5 | Tension de la cellule n° 61 (CanZE : Cell 61 Voltage(Wtx_cell_v[60]) ; Cell 61 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 905F | 2 | 5/5 | Tension de la cellule n° 62 (CanZE : Cell 62 Voltage(Wtx_cell_v[61]) ; Cell 62 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9061 | 2 | 5/5 | Tension de la cellule n° 63 (CanZE : Cell 63 Voltage(Wtx_cell_v[62]) ; Cell 63 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9062 | 2 | 5/5 | Tension de la cellule n° 64 (CanZE : Cell 64 Voltage(Wtx_cell_v[63]) ; Cell 64 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9063 | 2 | 5/5 | Tension de la cellule n° 65 (CanZE : Cell 65 Voltage(Wtx_cell_v[64]) ; Cell 65 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9064 | 2 | 5/5 | Tension de la cellule n° 66 (CanZE : Cell 66 Voltage(Wtx_cell_v[65]) ; Cell 66 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9065 | 2 | 5/5 | Tension de la cellule n° 67 (CanZE : Cell 67 Voltage(Wtx_cell_v[66]) ; Cell 67 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9066 | 2 | 5/5 | Tension de la cellule n° 68 (CanZE : Cell 68 Voltage(Wtx_cell_v[67]) ; Cell 68 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9067 | 2 | 5/5 | Tension de la cellule n° 69 (CanZE : Cell 69 Voltage(Wtx_cell_v[68]) ; Cell 69 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9068 | 2 | 5/5 | Tension de la cellule n° 70 (CanZE : Cell 70 Voltage(Wtx_cell_v[69]) ; Cell 70 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9069 | 2 | 5/5 | Tension de la cellule n° 71 (CanZE : Cell 71 Voltage(Wtx_cell_v[70]) ; Cell 71 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906A | 2 | 5/5 | Tension de la cellule n° 72 (CanZE : Cell 72 Voltage(Wtx_cell_v[71]) ; Cell 72 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906B | 2 | 5/5 | Tension de la cellule n° 73 (CanZE : Cell 73 Voltage(Wtx_cell_v[72]) ; Cell 73 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906C | 2 | 5/5 | Tension de la cellule n° 74 (CanZE : Cell 74 Voltage(Wtx_cell_v[73]) ; Cell 74 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906D | 2 | 5/5 | Tension de la cellule n° 75 (CanZE : Cell 75 Voltage(Wtx_cell_v[74]) ; Cell 75 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906E | 2 | 5/5 | Tension de la cellule n° 76 (CanZE : Cell 76 Voltage(Wtx_cell_v[75]) ; Cell 76 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 906F | 2 | 5/5 | Tension de la cellule n° 77 (CanZE : Cell 77 Voltage(Wtx_cell_v[76]) ; Cell 77 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9070 | 2 | 5/5 | Tension de la cellule n° 78 (CanZE : Cell 78 Voltage(Wtx_cell_v[77]) ; Cell 78 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9071 | 2 | 5/5 | Tension de la cellule n° 79 (CanZE : Cell 79 Voltage(Wtx_cell_v[78]) ; Cell 79 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9072 | 2 | 5/5 | Tension de la cellule n° 80 (CanZE : Cell 80 Voltage(Wtx_cell_v[79]) ; Cell 80 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9073 | 2 | 5/5 | Tension de la cellule n° 81 (CanZE : Cell 81 Voltage(Wtx_cell_v[80]) ; Cell 81 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9074 | 2 | 5/5 | Tension de la cellule n° 82 (CanZE : Cell 82 Voltage(Wtx_cell_v[81]) ; Cell 82 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9075 | 2 | 5/5 | Tension de la cellule n° 83 (CanZE : Cell 83 Voltage(Wtx_cell_v[82]) ; Cell 83 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9076 | 2 | 5/5 | Tension de la cellule n° 84 (CanZE : Cell 84 Voltage(Wtx_cell_v[83]) ; Cell 84 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9077 | 2 | 5/5 | Tension de la cellule n° 85 (CanZE : Cell 85 Voltage(Wtx_cell_v[84]) ; Cell 85 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9078 | 2 | 5/5 | Tension de la cellule n° 86 (CanZE : Cell 86 Voltage(Wtx_cell_v[85]) ; Cell 86 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 9079 | 2 | 5/5 | Tension de la cellule n° 87 (CanZE : Cell 87 Voltage(Wtx_cell_v[86]) ; Cell 87 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907A | 2 | 5/5 | Tension de la cellule n° 88 (CanZE : Cell 88 Voltage(Wtx_cell_v[87]) ; Cell 88 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907B | 2 | 5/5 | Tension de la cellule n° 89 (CanZE : Cell 89 Voltage(Wtx_cell_v[88]) ; Cell 89 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907C | 2 | 5/5 | Tension de la cellule n° 90 (CanZE : Cell 90 Voltage(Wtx_cell_v[89]) ; Cell 90 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907D | 2 | 5/5 | Tension de la cellule n° 91 (CanZE : Cell 91 Voltage(Wtx_cell_v[90]) ; Cell 91 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907E | 2 | 5/5 | Tension de la cellule n° 92 (CanZE : Cell 92 Voltage(Wtx_cell_v[91]) ; Cell 92 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans un sondage répété à l'arrêt, les 92 cellules font la tension du pack (229006) et leurs extrêmes égalent 229007 et 229009 |
| 907F | 2 | 5/5 | Emplacement de cellule n° 93, non utilisé (CanZE : Cell 93 Voltage(Wtx_cell_v[92]) ; Cell 93 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zéro à chaque lecture d'un sondage répété : le pack compte 92 cellules |
| 9081 | 2 | 5/5 | Emplacement de cellule n° 94, non utilisé (CanZE : Cell 94 Voltage(Wtx_cell_v[93]) ; Cell 94 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zéro à chaque lecture d'un sondage répété : le pack compte 92 cellules |
| 9082 | 2 | 5/5 | Emplacement de cellule n° 95, non utilisé (CanZE : Cell 95 Voltage(Wtx_cell_v[94]) ; Cell 95 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zéro à chaque lecture d'un sondage répété : le pack compte 92 cellules |
| 9083 | 2 | 5/5 | Emplacement de cellule n° 96, non utilisé (CanZE : Cell 96 Voltage(Wtx_cell_v[95]) ; Cell 96 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zéro à chaque lecture d'un sondage répété : le pack compte 92 cellules |
| 9131 | 2 | 5/5 | Température du module n° 1 (CanZE : Temperature sensor n°1 value.(Wtx_temp[0]) ; Cell 1 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9132 | 2 | 5/5 | Température du module n° 2 (CanZE : Temperature sensor n°2 value.(Wtx_temp[1]) ; Cell 2 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9133 | 2 | 5/5 | Température du module n° 3 (CanZE : Temperature sensor n°3 value.(Wtx_temp[2]) ; Cell 3 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9134 | 2 | 5/5 | Température du module n° 4 (CanZE : Temperature sensor n°4 value.(Wtx_temp[3]) ; Cell 4 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9135 | 2 | 5/5 | Température du module n° 5 (CanZE : Temperature sensor n°5 value.(Wtx_temp[4]) ; Cell 5 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9136 | 2 | 5/5 | Température du module n° 6 (CanZE : Temperature sensor n°6 value.(Wtx_temp[5]) ; Cell 6 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9137 | 2 | 5/5 | Température du module n° 7 (CanZE : Temperature sensor n°7 value.(Wtx_temp[6]) ; Cell 7 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9138 | 2 | 5/5 | Température du module n° 8 (CanZE : Temperature sensor n°8 value.(Wtx_temp[7]) ; Cell 8 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 9139 | 2 | 5/5 | Température du module n° 9 (CanZE : Temperature sensor n°9 value(Wtx_temp[8]) ; Cell 9 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 913A | 2 | 5/5 | Température du module n° 10 (CanZE : Temperature sensor n°10 value[Wtx_temp[9]] ; Cell 10 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 913B | 2 | 5/5 | Température du module n° 11 (CanZE : Temperature sensor n°11 value[Wtx_temp[10]] ; Cell 11 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 913C | 2 | 5/5 | Température du module n° 12 (CanZE : Temperature sensor n°12 value[Wtx_temp[11]] ; Cell 12 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; dans deux relevés de charge, la moyenne des 12 sondes égale 229012, la plus basse 229013 et la plus haute 229014 |
| 91B9 | 2 | 5/5 | Borne basse de la charge réelle (%) (CanZE : Battery SOC min(Zxx_bsoc_min)) | (raw - 300) x 0.01 [%] | 0x14B4 -> 50 % | CanZE Zoe Ph2 ; 229001 ne passe jamais en dessous ; même échelle et même décalage ; ce qu'elle représente (la cellule la plus basse ?) n'est pas établi |
| 91BA | 2 | 5/5 | Borne haute de la charge réelle (%) (CanZE : Battery SOC max(Zxx_bsoc_max)) | (raw - 300) x 0.01 [%] | 0x14B4 -> 50 % | CanZE Zoe Ph2 ; 229001 ne passe jamais au-dessus ; même échelle et même décalage ; ce qu'elle représente (la cellule la plus haute ?) n'est pas établi |
| 91C6 | 2 | 5/5 | Résistance interne du pack, sens de la charge (mOhm) (CanZE : DC resistance(Wxx_dcr_chg)) | raw x 0,25 [mOhm] |  | CanZE Zoe Ph2 ; baisse quand la batterie chauffe, et a l'ordre de grandeur de la chute de tension divisée par le saut de courant ; l'échelle vient de la source, la mesure la tient à 30 % près environ ; le sens vient de la source seule |
| 91C7 | 2 | 5/5 | Résistance interne du pack, sens de la décharge (mOhm) (CanZE : DC resistance(Wxx_dcr_dchg)) | raw x 0,25 [mOhm] |  | CanZE Zoe Ph2 ; baisse quand la batterie chauffe, et a l'ordre de grandeur de la chute de tension divisée par le saut de courant ; l'échelle vient de la source, la mesure la tient à 30 % près environ ; le sens vient de la source seule |
| 91C8 | 3 | 5/5 | Énergie disponible (kWh) (CanZE : Available Energy(Wxx_avl_e)) | raw x 0,001 [kWh] | 0x00C350 -> 50 kWh | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; à peu près proportionnelle à la charge utilisateur 229002 et varie avec l'énergie échangée ; ce n'est pas une capacité, comme l'appellent certains signalsets ; à 0,1 kWh près du niveau d'énergie de la batterie que la voiture communique à une application Android Automotive, en charge rapide et en charge alternative |
| 91CD | 2 | 5/5 | Température du liquide de la batterie, à l'entrée selon la source (°C) (CanZE : Cooling temperature(Wxx_raw_temp_1)) | (raw - 640) x 0,0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; proche de la température moyenne de la batterie à faible courant, nettement au-dessus puis nettement en dessous pendant une charge rapide ; son écart au pack règle la vitesse à laquelle le pack chauffe ou refroidit : c'est un fluide ; l'emplacement de la sonde vient de la source seule |
| 9242 | 1 | 5/5 | Rang de la sonde de température la plus froide (CanZE : Index of thermistor with minimal temperature value(Wxx_temp_min_nr)) | raw, compté à partir de 1 |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; désigne la plus froide des sondes 229131 à 22913C à chaque cycle lu |
| 9243 | 4 | 5/5 | Énergie chargée à la prise, total (kWh) (CanZE : Cumulated energy in charge (Zxx_kwh_chg)) | raw x 0,001 [kWh] |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; compte l'énergie qui entre dans la batterie pendant une charge, alternative ou rapide : suit la tension fois le courant intégrée dans le temps à 2 % près ; l'énergie récupérée en roulant va dans 229247 ; sa hausse vaut environ 98 % de l'énergie comptée par la borne en charge rapide, environ 90 % de celle comptée par un boîtier de charge mobile en charge alternative monophasée |
| 9245 | 4 | 5/5 | Énergie déchargée, total (kWh) (CanZE : Cumulated energy in discharge:CD mode(Zxx_kwh_dch_cd)) | raw x 0,001 [kWh] |  | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; suit la tension fois le courant intégrée dans le temps, à 5 % près environ, à l'arrêt et sur deux trajets |
| 9247 | 4 | 5/5 | Énergie récupérée en roulant, total (kWh) (CanZE : Cumulated energy in regen : CD mode(Zxx_kwh_rgn_cd)) | raw x 0,001 [kWh] |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; n'augmente qu'en roulant, jamais pendant une charge à la prise ; suit l'énergie entrante intégrée à 5 % près environ sur deux trajets |
| 925F | 4 | 5/5 | Odomètre du véhicule recopié par le BMS (km) (CanZE : Distance Totalizer) | raw/100 [km] | 0x0012D644 -> 12345 km | CanZE Zoe Ph2, qui le lit comme signé ; égal à l'odomètre du superviseur (DADA 22F4A6) dans quatre relevés ; plus fin : pas de 10 m au lieu de 100 m |
| 9261 | 3 | 5/5 | Temps absolu du véhicule (min) (CanZE : Absolute Time of Vehicle saved) | raw [min] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; gagne exactement une unité par minute |
| 9284 | 4 | 5/5 | Courant du pack (A) | -(int32)/1000 [A], positif en décharge | 0x00002710 -> -10 A | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya ; la valeur brute, en milliampères, est positive en charge : CanZE et OBDb divergent sur le signe ; signe et échelle tranchés par les compteurs d'énergie 229243, 229245 et 229247, en roulant et dans les deux types de charge |
| 9286 | 4 | 5/5 | Courant du pack, seconde lecture (A) | -(int32)/1000 [A], positif en décharge | 0x00002710 -> -10 A | même valeur que 229284 à courant stable, dans les deux types de charge ; ce qui les sépare (filtrage, instant de mesure) n'est pas établi |
| F182 | 2 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 293A00375R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 293867558R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | e2cad |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 293A03395R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | CL01 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9130 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | systemNameOrEngineType |  |  | DID normalisé ISO 14229 |
| F45B | 1 | 5/5 | PID OBD $5B : charge restante de la batterie hybride/VE (%) | raw/2,55 [%] |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; égal au PID $5B du Mode 01, que seul le BMS sert, dans les relevés ; tronqué deux fois : partie entière de (partie entière de 229002) x 2,55, sa résolution réelle est donc d'un pour cent ; pour une valeur plus fine, prendre 229002 |
| 9000 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9003 | 2 | 4/5 | État de santé du pack, SOH (%) (CanZE : Battery SOH(Zxx_sohe_avg)) | raw x 0,01 [%] | 0x1388 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; constant dans les relevés, comme attendu sur quelques jours ; source seule, non mesuré |
| 900E | 2 | 4/5 | Puissance maximale admise en régénération, après restriction (kW) (CanZE : Maximum Generated Power(Wxx_rgn_pw_lngtrm)) | raw x 0,01 [kW] | 0x1388 -> 50 kW | CanZE Zoe Ph2 ; varie en direct, mais la puissance réelle ne l'a jamais approchée : rien ne montre que c'est une limite ; source seule, non mesuré |
| 900F | 2 | 4/5 | Puissance maximale disponible en décharge, après restriction (kW) (CanZE : Maximum Available Power(Wxx_dchg_pw_lngtrm)) | raw x 0,01 [kW] | 0x1388 -> 50 kW | CanZE Zoe Ph2 ; varie en direct, mais la puissance réelle ne l'a jamais approchée : rien ne montre que c'est une limite ; source seule, non mesuré |
| 9019 | 1 | 4/5 | End Of Charge flag(Wbx_chg_end) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; aucune charge menée à 100 % dans les relevés ; source seule, non mesuré |
| 901B | 25 | 4/5 | Battery Identification Number (BIN).25 ; Battery Identification Number (BIN).24 ; Battery Identification Number (BIN).23 (+22 signaux) |  |  | CanZE Zoe Ph2 ; identifie la batterie : ne jamais publier son contenu ; source seule, non mesuré |
| 901C | 20 | 4/5 | Traceability Identification Number (TIN).19 ; Traceability Identification Number (TIN).18 ; Traceability Identification Number (TIN).17 (+16 signaux) |  |  | CanZE Zoe Ph2 ; réponse plus longue que la référence ; identifie la batterie : ne jamais publier son contenu ; source seule, non mesuré |
| 901D | 8 | 4/5 | Functional Identification Number (FIN).01 ; Functional Identification Number (FIN).02 ; Functional Identification Number (FIN).03 (+5 signaux) |  |  | CanZE Zoe Ph2 ; identifie la batterie : ne jamais publier son contenu ; source seule, non mesuré |
| 9020 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9040 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9060 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9080 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9120 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9130 | 2 | 4/5 | HV CAN current sensor supply voltage(Wxx_bat_i_can_sply_dg) | raw [V] | 0x0168 -> 360 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 913D | 2 | 4/5 | Temperature sensor n°13 value[Wtx_temp[12]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source seule, non mesuré |
| 913E | 2 | 4/5 | Temperature sensor n°14 value[Wtx_temp[13]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source seule, non mesuré |
| 913F | 2 | 4/5 | Temperature sensor n°15 value[Wtx_temp[14]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9140 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9141 | 2 | 4/5 | Temperature sensor n°16 value[Wtx_temp[15]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9160 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9173 | 2 | 4/5 | Cooling temperature(raw voltage) T1_MEA(Wxx_raw_temp_1_v) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; varie entre deux lectures ; varie d'un pas entre les deux lectures du balayage ; source seule, non mesuré |
| 9174 | 2 | 4/5 | Skin temperature(raw voltage) T2_MEA(Wxx_raw_temp_2_v) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9175 | 1 | 4/5 | Temperature sensor n°1 raw AD voltage(Wtx_raw_temp_v[0]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9176 | 1 | 4/5 | Temperature sensor n°2 raw AD voltage(Wtx_raw_temp_v[1]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9177 | 1 | 4/5 | Temperature sensor n°3 raw AD voltage(Wtx_raw_temp_v[2]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9178 | 1 | 4/5 | Temperature sensor n°4 raw AD voltage(Wtx_raw_temp_v[3]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9179 | 1 | 4/5 | Temperature sensor n°5 raw AD voltage(Wtx_raw_temp_v[4]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917A | 1 | 4/5 | Temperature sensor n°6 raw AD voltage(Wtx_raw_temp_v[5]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917B | 1 | 4/5 | Temperature sensor n°7 raw AD voltage(Wtx_raw_temp_v[6]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917C | 1 | 4/5 | Temperature sensor n°8 raw AD voltage(Wtx_raw_temp_v[7]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917D | 1 | 4/5 | Temperature sensor n°9 raw AD voltage(Wtx_raw_temp_v[8]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917E | 1 | 4/5 | Temperature sensor n°10 raw AD voltage(Wtx_raw_temp_v[9]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 917F | 1 | 4/5 | Temperature sensor n°11 raw AD voltage(Wtx_raw_temp_v[10]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9180 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9181 | 1 | 4/5 | Temperature sensor n°12 raw AD voltage(Wtx_raw_temp_v[11]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9182 | 1 | 4/5 | Temperature sensor n°13 raw AD voltage(Wtx_raw_temp_v[12]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9183 | 1 | 4/5 | Temperature sensor n°14 raw AD voltage(Wtx_raw_temp_v[13]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9184 | 1 | 4/5 | Temperature sensor n°15 raw AD voltage(Wtx_raw_temp_v[14]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9185 | 1 | 4/5 | Temperature sensor n°16 raw AD voltage(Wtx_raw_temp_v[15]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91A0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91B7 | 2 | 4/5 | Température de la carte du BMS, processeur (°C) (CanZE : Board temperature (Main CPU)(Wxx_raw_cpu_temp)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; varie en direct dans une plage plausible ; source seule, non mesuré |
| 91BC | 2 | 4/5 | Battery SOH (Available Power calculation)(Zxx_sohap) | raw x 0.1 [%] | 0x01F4 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91BD | 2 | 4/5 | Battery SOH (Generated Power calculation)(Zxx_sohgp) | raw x 0.1 [%] | 0x01F4 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91BE | 2 | 4/5 | ADC 5V reference / P5VPREF_DIAG (MAIN CPU)(Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91C0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91C1 | 3 | 4/5 | Pack Time Life (since 1st power-up)(Wxx_abs_time_pack) | raw [min] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91CA | 1 | 4/5 | Main relay control request(Wxx_chg_rly_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91CB | 1 | 4/5 | Precharge relay control request(Wxx_pchg_rly_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91D0 | 1 | 4/5 | Charge relay diag feedback (RELAY1_DIAG)(Wbx_chg_rly_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91D1 | 50 | 4/5 | Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).25 ; Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).24 ; Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).23 (+22 signaux) |  |  | CanZE Zoe Ph2 ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 91D2 | 50 | 4/5 | Parking history (T°Max/BSOC)(Zxx_prk_mtrx).25 ; Parking history (T°Max/BSOC)(Zxx_prk_mtrx).24 ; Parking history (T°Max/BSOC)(Zxx_prk_mtrx).23 (+22 signaux) |  |  | CanZE Zoe Ph2 ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 91DF | 1 | 4/5 | Precharge relay diag feedback (RELAY2_DIAG)(Wbx_rly_2_ctl_dg) | raw [bits 7-7] [%] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91E0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91E5 | 1 | 4/5 | VBATP1_CMD - Bypass request(Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91E6 | 1 | 4/5 | VBATP1_CMD - Bypass value(Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91E7 | 1 | 4/5 | P12VP_CURR_CMD - Bypass request(Wbx_bat_i_can_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91E8 | 1 | 4/5 | P12VP_CURR_CMD - Bypass value(Wbx_bat_i_can_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91E9 | 1 | 4/5 | RELAY1_CMD - Bypass request(Wbx_chg_rly_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91EA | 1 | 4/5 | RELAY1_CMD - Bypass value(Wbx_chg_rly_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91EB | 1 | 4/5 | RELAY2_CMD - Bypass request(Wbx_pchg_rly_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91EC | 1 | 4/5 | RELAY2_CMD - Bypass value(Wbx_pchg_rly_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91ED | 1 | 4/5 | RELAY3_CMD - Bypass request(Wbx_rly_3_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91EE | 1 | 4/5 | RELAY3_CMD - Bypass value(Wbx_rly_3_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91F3 | 1 | 4/5 | Relay 3 diag feedback (RELAY3_DIAG)(Wbx_rly_3_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91F6 | 1 | 4/5 | Traction battery service plug interlock (CanZE : Interlock1 raw state(Wsx_raw_intlck1)) | raw [bits 5-7] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; source seule, non mesuré |
| 91F7 | 1 | 4/5 | Traction battery interlock (CanZE : Interlock2 raw state(Wsx_raw_intlck2)) | raw [bits 5-7] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; source seule, non mesuré |
| 91F8 | 1 | 4/5 | Interlock3 raw state(Wsx_raw_intlck3) | raw [bits 5-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91F9 | 1 | 4/5 | Interlock4 raw state(Wsx_raw_intlck4) | raw [bits 5-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 91FF | 50 | 4/5 | Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).25 ; Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).24 ; Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).23 (+22 signaux) |  |  | CanZE Zoe Ph2 ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 9200 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9210 | 2 | 4/5 | Overall number of complete charge(Zxx_full_chg_ctr) ; Complete charge cycles | raw |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; constant dans les relevés, dont les charges se sont toutes arrêtées avant 100 % ; source seule, non mesuré |
| 9215 | 2 | 4/5 | Compteur de charges, partielles selon la source (CanZE : Overall number of partial charge(Zxx_partial_chg_ctr)) | raw |  | CanZE Zoe Ph2 ; gagne 1 à la fin de chacune des deux charges suivies, toutes deux arrêtées avant 100 % ; mais bouge plus souvent que le compteur de charges du superviseur (DADA 2230D3) : ce qu'il compte exactement n'est pas établi |
| 9217 | 1 | 4/5 | Relay 3 control (RELAY3_CMD)(Wbx_rly_3_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9218 | 1 | 4/5 | Relay 4 control (RELAY4_CMD)(Wbx_rly_4_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9219 | 1 | 4/5 | Relay 4 diag feedback (RELAY4_DG)(Wbx_rly_4_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 921A | 1 | 4/5 | RELAY4_CMD - Bypass request(Wbx_rly_4_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 921B | 1 | 4/5 | RELAY4_CMD - Bypass value(Wbx_rly_4_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 921C | 2 | 4/5 | Skin temperature (T2_MEA)(Wxx_temp_2) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; constant à une valeur invraisemblable : pas de sonde, ou une valeur par défaut ; source seule, non mesuré |
| 921D | 1 | 4/5 | CAN current sensor failure indicator(Wbx_raw_bat_i_CAN_fail) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 921E | 1 | 4/5 | CAN current sensor failure information(Wsx_raw_bat_i_CAN_errinf) | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9220 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9221 | 2 | 4/5 | Bus bar voltage no. 1 (CanZE : Raw busbar voltage 0(Wtx_raw_busbar_v[0])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9222 | 2 | 4/5 | Bus bar voltage no. 2 (CanZE : Raw busbar voltage 1(Wtx_raw_busbar_v[1])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; signée comme 229224 ; source seule, non mesuré |
| 9223 | 2 | 4/5 | Bus bar voltage no. 3 (CanZE : Raw busbar voltage 2(Wtx_raw_busbar_v[2])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; signée comme 229224 ; source seule, non mesuré |
| 9224 | 2 | 4/5 | Bus bar voltage no. 4 (CanZE : Raw busbar voltage 3(Wtx_raw_busbar_v[3])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; varie entre deux lectures ; signée : lectures légèrement négatives à faible courant ; source seule, non mesuré |
| 9225 | 2 | 4/5 | Bus bar voltage no. 5 (CanZE : Raw busbar voltage 4(Wtx_raw_busbar_v[4])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9226 | 2 | 4/5 | Bus bar voltage no. 6 (CanZE : Raw busbar voltage 5(Wtx_raw_busbar_v[5])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9227 | 2 | 4/5 | Bus bar voltage no. 7 (CanZE : Raw busbar voltage 6(Wtx_raw_busbar_v[6])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9228 | 2 | 4/5 | Bus bar voltage no. 8 (CanZE : Raw busbar voltage 7(Wtx_raw_busbar_v[7])) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9229 | 2 | 4/5 | Raw busbar voltage 8(Wtx_raw_busbar_v[8]) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 922A | 2 | 4/5 | Raw busbar voltage 9(Wtx_raw_busbar_v[9]) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 922B | 2 | 4/5 | Raw busbar voltage 10(Wtx_raw_busbar_v[10]) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 922C | 2 | 4/5 | Raw busbar voltage 11(Wtx_raw_busbar_v[11]) | int16 x 0,000976563 [V], signé | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signée comme 229224 ; source seule, non mesuré |
| 9240 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9241 | 1 | 4/5 | Index of thermistor with maximal temperature value(Wxx_temp_max_nr) | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9244 | 4 | 4/5 | Cumulated energy in discharge : CS mode(Zxx_kwh_dch_cs) | raw x 0.001 |  | CanZE Zoe Ph2 ; constant : le mode maintien de charge est sans objet sur une voiture électrique ; source seule, non mesuré |
| 9246 | 4 | 4/5 | Cumulated energy in regen :CS mode(Zxx_kwh_rgn_cs) | raw x 0.001 |  | CanZE Zoe Ph2 ; constant : le mode maintien de charge est sans objet sur une voiture électrique ; source seule, non mesuré |
| 9248 | 2 | 4/5 | SOHEdegrad_K(Zxx_sohe_dgrd_k) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9249 | 2 | 4/5 | SOHEdegrad_K-1(Zxx_sohe_dgrd_km1) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 924A | 2 | 4/5 | SOHEmodel_K(Zxx_sohe_mdl_k) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 924B | 2 | 4/5 | SOHEmodel_K-1(Zxx_sohe_mdl_km1) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 924C | 2 | 4/5 | SOHEAlgo(k)(Zxx_sohe_alg) | raw x 0.01 |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 924E | 1 | 4/5 | SOHEAlpha(k)(Wxx_sohe_alpha) | raw x 0.5 |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 924F | 4 | 4/5 | Total cumulated capacity balanced(Zxx_bal_chg_tot) | (raw-0x80000000) x 0,000976562 [Ah] |  | CanZE Zoe Ph2 ; égal à 229251 plus 229262 dans le balayage complet : le découpage et le décalage sont bons, l'unité vient de la source ; source seule, non mesuré |
| 9250 | 4 | 4/5 | Total balancing time(Zxx_bal_time_tot) | (raw-0x80000000) x 0,000976562 [h] |  | CanZE Zoe Ph2 ; égal à 229252 plus 229263 dans le balayage complet : le découpage et le décalage sont bons, l'unité vient de la source ; source seule, non mesuré |
| 9251 | 4 | 4/5 | Total cumulated capacity balanced in sleep mode(Zxx_bal_chg_tot_slp) | (raw-0x80000000) x 0,000976562 [Ah] |  | CanZE Zoe Ph2 ; part de 22924F, voiture en veille ; source seule, non mesuré |
| 9252 | 4 | 4/5 | Total balancing time in sleep mode(Zxx_bal_time_tot_slp) | (raw-0x80000000) x 0,000976562 [h] |  | CanZE Zoe Ph2 ; part de 229250, voiture en veille ; source seule, non mesuré |
| 9254 | 2 | 4/5 | Tension de la cellule la plus basse, valeur à 20 ms (V) (CanZE : 20ms cell minimal voltage(Wxx_cell_v_min_20ms)) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 ; à quelques pas de 229009 dans le balayage complet ; source seule, non mesuré |
| 9255 | 2 | 4/5 | Tension de la cellule la plus haute, valeur à 20 ms (V) (champ CanZE : Wxx_cell_v_max_20ms) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2, dont le libellé dit « minimal » mais dont le nom de champ dit max ; à quelques pas de 229007 dans le balayage complet ; source seule, non mesuré |
| 9259 | 1 | 4/5 | BMS mode(Wsx_bms_mode_stt_out) | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 925B | 2 | 4/5 | MCPU reset status | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 925C | 1 | 4/5 | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 925E | 3 | 4/5 | Vehicle ID(Zxx_id_vhc) |  |  | CanZE Zoe Ph2 ; peut identifier le véhicule : ne jamais publier son contenu ; source seule, non mesuré |
| 9260 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9262 | 4 | 4/5 | Quantité d'équilibrage, part faite voiture éveillée (Ah) (CanZE : Total balancing quantity) | (raw-0x80000000) x 0,000976562 [Ah] |  | CanZE Zoe Ph2, qui l'appelle un total ; 22924F moins 229251 dans le balayage complet ; source seule, non mesuré |
| 9263 | 4 | 4/5 | Durée d'équilibrage, part faite voiture éveillée (h) (CanZE : Total balancing time) | (raw-0x80000000) x 0,000976562 [h] |  | CanZE Zoe Ph2, qui l'appelle un total ; 229250 moins 229252 dans le balayage complet ; source seule, non mesuré |
| 9264 | 3 | 4/5 | Total boost time from HEVC to BMS saved at powerlatch | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9265 | 4 | 4/5 | Sum of KWh in CD mode at transisition start | raw x 0.001 |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9266 | 1 | 4/5 | SOHE average buffer table current index | raw [bits 2-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9267 | 2 | 4/5 | SOHE RSA model | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9268 | 2 | 4/5 | Estimated SOHR for charge direction | (raw + 9900) x 0,01 [%] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9269 | 2 | 4/5 | Estimated SOHR for discharge direction | (raw + 9900) x 0,01 [%] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 926A | 40 | 4/5 | SOHE average buffer table.19 ; SOHE average buffer table.18 ; SOHE average buffer table.17 (+17 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 926B | 3 | 4/5 | Abstime at transistion start | raw [min] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 926D | 1 | 4/5 | Boolean to authorize DID writing sequence(Wbx_did_wrt_seq) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 926E | 32 | 4/5 | Delivered charge during mission(Ztx_mission_chg_n).31 ; Delivered charge during mission(Ztx_mission_chg_n).30 ; Delivered charge during mission(Ztx_mission_chg_n).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 926F | 32 | 4/5 | Accumulated charge during mission(Ztx_mission_chg_p).31 ; Accumulated charge during mission(Ztx_mission_chg_p).30 ; Accumulated charge during mission(Ztx_mission_chg_p).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9270 | 32 | 4/5 | BMS State(Ztx_mission_mode).31 ; BMS State(Ztx_mission_mode).30 ; BMS State(Ztx_mission_mode).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9271 | 32 | 4/5 | Initial mission temperature(Ztx_mission_temp_beg).31 ; Initial mission temperature(Ztx_mission_temp_beg).30 ; Initial mission temperature(Ztx_mission_temp_beg).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9272 | 32 | 4/5 | End of mission temperature(Ztx_mission_temp_end).31 ; End of mission temperature(Ztx_mission_temp_end).30 ; End of mission temperature(Ztx_mission_temp_end).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9273 | 32 | 4/5 | Initial mission USOC(Ztx_mission_usoc_beg).31 ; Initial mission USOC(Ztx_mission_usoc_beg).30 ; Initial mission USOC(Ztx_mission_usoc_beg).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9274 | 32 | 4/5 | End of mission USOC(Ztx_mission_usoc_end).31 ; End of mission USOC(Ztx_mission_usoc_end).30 ; End of mission USOC(Ztx_mission_usoc_end).29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9275 | 96 | 4/5 | Initial mission Absolute Pack Time.31 ; Initial mission Absolute Pack Time.30 ; Initial mission Absolute Pack Time.29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9276 | 96 | 4/5 | End of mission Absolute Pack Time.31 ; End of mission Absolute Pack Time.30 ; End of mission Absolute Pack Time.29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9277 | 128 | 4/5 | Initial mission Distance Pack.31 ; Initial mission Distance Pack.30 ; Initial mission Distance Pack.29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9278 | 128 | 4/5 | End of mission Distance Pack.31 ; End of mission Distance Pack.30 ; End of mission Distance Pack.29 (+29 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9279 | 1 | 4/5 | Value of mission indice(Zxx_mission_indice) | raw |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 927B | 2 | 4/5 | MAIN ASIC internal error ID.bit15 ; MAIN ASIC internal error ID.bit14 ; MAIN ASIC internal error ID.bit13 (+13 signaux) |  |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 927C | 1 | 4/5 | MAIN ASIC Communication Failure ID.bit7 ; MAIN ASIC Communication Failure ID.bit6 ; MAIN ASIC Communication Failure ID.bit5 (+5 signaux) | raw [bits 0-0] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 927D | 1 | 4/5 | MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit2 ; MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit1 ; MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit0 | raw [bits 5-5] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 927E | 1 | 4/5 | MAIN ASIC HVMUX failure ID(Wxx_assp1_itl_id).01 ; MAIN ASIC HVMUX failure ID(Wxx_assp1_itl_id).00 | raw [bits 6-6] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 927F | 1 | 4/5 | MAIN ASIC SCW failure ID(Wxx_assp1_scw_id).bit1 ; MAIN ASIC SCW failure ID(Wxx_assp1_scw_id).bit0 | raw [bits 6-6] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9280 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | Boolean to indicate if temporisation before sleep is activated or not(Wbx_slp_tmp_cfg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source seule, non mesuré |
| 9282 | 31 | 4/5 | PCB traceability.31 ; PCB traceability.30 ; PCB traceability.29 (+28 signaux) |  |  | CanZE Zoe Ph2 ; traçabilité de la carte électronique : ne jamais publier son contenu ; source seule, non mesuré |
| 92A0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 92C0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9360 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9780 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 99A0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| F400 | 4 | 4/5 | PID OBD $00 : PIDs supportés 01-20 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F440 | 4 | 4/5 | PID OBD $40 : PIDs supportés 41-60 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F480 | 4 | 4/5 | PID OBD $80 : PIDs supportés 81-A0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F49A | 6 | 4/5 | PID OBD $9A : données système hybride/VE (tension et courant HT) | octets 3-4, non signés, /64 [V] ; octets 5-6, signés, /10 [A] |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; tension cohérente avec les autres calculateurs dans le balayage complet ; norme seule, non mesuré |
| F4B2 | 1 | 4/5 | PID OBD $B2 : état de santé de la batterie de traction (%) | raw/2,55 [%] |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F4BE | 3 | 4/5 | PID OBD $BE : état de santé de la batterie haute tension, système et pack A (%) | octet 1 : bits de prise en charge ; octet 2 le système, octet 3 le pack A, raw x 0,4 [%] |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; 3 octets au lieu des 10 de la norme ; norme seule, non mesuré |
| F804 | 16 | 4/5 | InfoType OBD $04 : Identifiants de calibration (CALID) | 293867558R |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F806 | 4 | 4/5 | InfoType OBD $06 : Numéros de vérification de calibration (CVN) |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80A | 20 | 4/5 | InfoType OBD $0A : Nom du calculateur | BECM-B+EnergyCtrl |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80F | 17 | 4/5 | InfoType OBD $0F : Numéro d'homologation |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |

## Probables (32)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 91CF | 4 | 4/5 | Kilométrage mémorisé par la batterie (km) (CanZE : Battery mileage) | (raw-0x80000000)/32 [km] |  | signalset OBDb R5 d'origine, CanZE Zoe Ph2 ; réécrit par paliers, pas en continu : l'odomètre du véhicule au moment de la dernière mise à jour, moins un décalage propre à la voiture ; mis à jour au réveil qui suit un sommeil complet (hypothèse) ; pour l'odomètre, prendre 22925F |
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RE2CADBMS3 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 293867558R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 06 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 293A00375R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 912F | 4 | 3/5 | Temperature sensor module #12 ; Temperature sensor module #11 (+10 signaux) (CanZE : Temperature sensors in failure.20 ; Temperature sensors in failure.16 (+19 signaux)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; la longueur de réponse diffère de la référence (4 octets pour 6) ; source seule, non mesuré |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | FOTA Status |  |  | même DID nommé dans CanZE (LBC2) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F100 | 4 | 3/5 | DIDs supported in range [$F101 - $F120] |  |  | même DID nommé dans CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | DIDs supported in range [$F121 - $F140] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 9129 | 2 | 2/5 | Secondary battery controller no. 12 ; Secondary battery controller no. 11 (+10 signaux) (CanZE : Slaves Failure Status(Wtx_slv_fail_nr).20 ; Slaves Failure Status(Wtx_slv_fail_nr).19 (+19 signaux)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; les sources décrivent une réponse plus longue (3 ou 4 octets au lieu de 2) : seul le nom est repris |
| 912B | 12 | 2/5 | Balancing switches status(Wtx_bal_chg_act).256 ; Balancing switches status(Wtx_bal_chg_act).255 ; Balancing switches status(Wtx_bal_chg_act).254 (+252 signaux) |  |  | CanZE Zoe Ph2 ; la source décrit une réponse plus longue (32 octets au lieu de 12) ; 12 octets contiendraient un bit pour chacune des 96 cellules possibles (hypothèse) |
| 91CC | 2 | 2/5 | Bus bar no. 12 ; Bus bar no. 11 (+10 signaux) (CanZE : Busbars number in failure(Wtx_bbar_fail_nr).21 ; Busbars number in failure(Wtx_bbar_fail_nr).20 (+19 signaux)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; les sources décrivent une réponse plus longue (4 octets au lieu de 2) : seul le nom est repris |
| 9216 | 8 | 2/5 | Traction battery overheating ; Cells, voltage too high (+2 signaux) (CanZE : Carrier to save SafetyMode1 root cause(Ztx_sfty_apv)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; les sources décrivent un seul octet, la réponse en compte 8 : seul le nom est repris ; constant dans les relevés |
| 9256 | 12 | 2/5 | Cell, number 96 ; Cell, number 95 (+93 signaux) (CanZE : Index of cell in failure(Wtx_cell_fail_nr).256 ; Index of cell in failure(Wtx_cell_fail_nr).255 (+254 signaux)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; les sources décrivent une réponse plus longue (32 octets au lieu de 12) ; 12 octets contiendraient un bit pour chacune des 96 cellules possibles (hypothèse) |
| 927A | 12 | 2/5 | State of health cell 96 ; State of health cell 95 (+94 signaux) (CanZE : cell SOHP failure table(Wtx_df_sohp_cell_fail_nr).bit255 ; cell SOHP failure table(Wtx_df_sohp_cell_fail_nr).bit254 (+254 signaux)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; les sources décrivent une réponse plus longue (32 octets au lieu de 12) ; 12 octets contiendraient un bit pour chacune des 96 cellules possibles (hypothèse) |
| 92A2 | 2 | 2/5 | Tension cellule (V), maxi ou seuil | raw/1024 [V] | 0x0F9A -> 3.9 V | proche de la tension de cellule maximale |
| 92C6 | 4 | 2/5 | Temps absolu (min), variante de 9261 | raw-0x80000000 [min] |  | proche du temps absolu lu en 9261 |
| 9363 | 2 | 2/5 | SOH (%), variante | raw/100 [%] | 0x1388 -> 50 % | proche de l'état de santé |
| 9293 | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2 |
| 929C | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2, comme le nombre maximal de cellules géré par ce BMS |
| 92A3 | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2 |
| 92A4 | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2 |
| 92B1 | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2 |
| 92B2 | 192 | 1/5 | Table par cellule (96 x 2 octets) |  |  | 192 octets = 96 x 2 |
| 92CB | 2 | 1/5 | Température (°C) | raw/16-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 9364 | 2 | 1/5 | SOH (%), variante | raw/100 [%] | 0x1388 -> 50 % |  |

## Inconnus (89)

| DID | Octets | Remarques |
|---|---|---|
| 9015 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 921F | 1 | jamais suivi en direct |
| 9237 | 2 | jamais suivi en direct |
| 9238 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9239 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9283 | 4 | varie entre deux lectures ; jamais suivi en direct |
| 9285 | 4 | jamais suivi en direct |
| 9287 | 144 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9288 | 88 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9289 | 1 | jamais suivi en direct |
| 928B | 1 | jamais suivi en direct |
| 928D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 928E | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 928F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9290 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9291 | 2 | jamais suivi en direct |
| 9292 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9294 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92A8 | 40 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92A9 | 60 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92AA | 3 | jamais suivi en direct |
| 92AB | 1 | jamais suivi en direct |
| 92AC | 2 | jamais suivi en direct |
| 92AD | 2 | jamais suivi en direct |
| 92AE | 2 | jamais suivi en direct |
| 92AF | 1 | jamais suivi en direct |
| 92B0 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92B3 | 4 | jamais suivi en direct |
| 92B4 | 4 | jamais suivi en direct |
| 92B5 | 4 | jamais suivi en direct |
| 92B6 | 1 | jamais suivi en direct |
| 92B7 | 1 | jamais suivi en direct |
| 92B8 | 1 | jamais suivi en direct |
| 92B9 | 1 | jamais suivi en direct |
| 92BA | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92BB | 2 | jamais suivi en direct |
| 92BC | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92BD | 2 | jamais suivi en direct |
| 92BE | 1 | jamais suivi en direct |
| 92BF | 1 | jamais suivi en direct |
| 92C1 | 1 | jamais suivi en direct |
| 92C2 | 1 | jamais suivi en direct |
| 92C3 | 1 | jamais suivi en direct |
| 92C4 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92C5 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92C7 | 2 | jamais suivi en direct |
| 92C8 | 2 | jamais suivi en direct |
| 92C9 | 2 | jamais suivi en direct |
| 92CA | 2 | jamais suivi en direct |
| 92CC | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92CD | 2 | jamais suivi en direct |
| 92CE | 4 | jamais suivi en direct |
| 92CF | 2 | jamais suivi en direct |
| 92D0 | 4 | jamais suivi en direct |
| 92D1 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92D2 | 50 | table ou structure ; jamais suivi en direct |
| 92D3 | 4 | jamais suivi en direct |
| 92D4 | 4 | jamais suivi en direct |
| 92D5 | 2 | jamais suivi en direct |
| 92D6 | 2 | jamais suivi en direct |
| 92DB | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92DC | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92DD | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 92DE | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9362 | 2 | jamais suivi en direct |
| 9799 | 5 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 979A | 20 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 979B | 20 | table ou structure ; jamais suivi en direct |
| 979C | 20 | table ou structure ; jamais suivi en direct |
| 979D | 20 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 979E | 20 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 979F | 20 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 99B9 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF10 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF11 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF12 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF13 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF14 | 4 | jamais suivi en direct |
| EF15 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF16 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF17 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF18 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF19 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF20 | 6 | jamais suivi en direct |
| EFB2 | 21 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EFB4 | 21 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F062 | 1 | tout à 0xFF ; jamais suivi en direct |
| FD00 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; jamais suivi en direct |
| FD01 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; jamais suivi en direct |
