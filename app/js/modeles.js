// Modèles inspirés de vrais maillots, classés par décennie. Dessins originaux faits avec les motifs et les coupes de l'atelier.
// [nom, année, marque, sports, couleurs, réglages] ; réglages : L calques, N col, S manches, P passepoil, U bord de manche, H bas, E épaules, F flancs, G coupe, T tissu, Q short, K chaussettes, B dos, M marque au centre
const W='#ffffff',B='#111417',N='#0d2348',R='#d0112b',Y='#ffd100',G='#0b7a3b',S='#8fc9ee',Z='#c5a15a',O='#f26a21',C='#f2ead8',BL='#1b3f94',V='#5a2d91',BX='#7a1f3d',X='#9aa3a8';
const pk={foot:'f',rugby:'r',basket:'b'};
const D=`
1900|Pionniers en laine rouge|1900||f|${R} ${W} ${B}|N:retro uni 1;G:long;T:coton;U:cote 1
1900|Moitiés de 1905|1905||f|${S} ${W} ${N}|L:moitie/Moitié-moitié;N:retro uni 1;G:long;T:coton;S:alt;U:large 1
1900|Quartiers bleu et or|1908||fr|${BL} ${Y} ${W}|L:quart/Quartiers;N:rugby uni #ffffff;G:long;T:coton;S:alt
1900|Écharpe des origines|1902||f|${W} ${R} ${B}|L:echarpe/Classique;N:retro uni 0;G:long;T:coton
1900|Bagnards, rayures 1908|1908||f|${W} ${B} ${R}|L:rayV/Classiques;N:lacet uni 1;G:long;T:coton
1900|Laine à grand col lacé|1901||fr|${N} ${W} ${R}|N:lacet uni 0;G:long;T:coton;U:cote 1
1900|Barres horizontales 1909|1909||fr|${BX} ${S} ${W}|L:hoops/Larges;N:rugby uni #ffffff;G:long;T:coton
1910|Bande de poitrine 1912|1912||f|${W} ${R} ${B}|L:poitrine/Classique;N:retro uni 0;G:long;T:coton
1910|Manches contrastées 1913|1913||f|${BX} ${S} ${W}|S:uni 1;N:retro uni 1;G:long;T:coton;U:cote 0
1910|Grand V 1916|1916||f|${W} ${BL} ${R}|L:chevron/V simple;N:lacet uni 1;G:long;T:coton
1910|Cerceaux rouge et noir 1911|1911||fr|${R} ${B} ${W}|L:hoops/Classiques;N:rugby uni #ffffff;G:long;T:coton
1920|Rayures fines 1925|1925||f|${W} ${N} ${R}|L:pins/Fines 3 cm;N:retro uni 0;G:long;T:coton
1920|Azur à lacets 1928|1928||f|${S} ${W} ${B}|N:lacet uni 1;G:long;T:coton;U:cote 1
1920|Croix de poitrine 1927|1927||f|${W} ${B} ${R}|L:croix/Croix fine;N:lacet uni 1;G:long;T:coton
1920|Basket de laine 1928|1928||b|${N} ${Y} ${W}|N:bround uni 1;T:coton;U:large 1;F:droit 1
1930|Uruguay 30, inspiration|1930||f|#79b9e6 ${W} ${B}|N:retro uni 1;G:long;T:coton;U:simple 1
1930|Italie 34, inspiration|1934||f|#1c5fae ${W} ${G}|N:retro uni 0;G:long;T:coton
1930|Arsenal 33, inspiration|1933||f|${R} ${W} ${N}|S:uni 1;N:retro uni 1;G:long;T:coton;U:non
1930|Chevrons d’avant-guerre|1936||f|${G} ${W} ${B}|L:chevron/Double V;N:lacet uni 1;G:long;T:coton
1930|Racing, cerceaux 1936|1936||fr|${S} ${W} ${N}|L:hoops/Classiques;N:retro uni 1;G:long;T:coton
1930|Autriche 34, inspiration|1934||f|${W} ${B} ${R}|N:lacet uni 1;G:long;T:coton;U:cote 1
1930|France 38, inspiration|1938||f|#2356b0 ${W} ${R}|N:retro uni 1;G:long;T:coton;U:cote 1
1940|Turin 1949, inspiration|1949||f|${BX} ${W} ${B}|N:retro uni 0;G:long;T:coton;U:fin 1
1940|Celtic, cerceaux 1948|1948||f|${W} #018749 ${B}|L:hoops/Classiques;N:retro uni 0;G:long;T:coton;B:uni
1940|Après-guerre, plastron|1947||f|${R} ${W} ${B}|L:jougs/En V;N:retro uni 1;G:long;T:coton
1940|Basket satin 1948|1948||b|#018749 ${W} ${Z}|N:bround bord 1 1;T:satin;U:double 1;F:droit 1 .02
1950|Hongrie 54, inspiration|1954||f|#c8102e ${W} ${G}|N:v uni 1;U:simple 1;T:coton
1950|Allemagne 54, inspiration|1954||f|${W} ${B} ${R}|N:lacet uni 1;G:long;T:coton;U:simple 1
1950|Brésil 58, inspiration|1958||f|#f7d417 #1a8f3c #1d4f9e|N:polo uni 1;U:simple 1;T:coton;Q:2 0
1950|Real 56, inspiration|1956||f|${W} ${V} ${Z}|N:retro uni 0;G:long;T:coton
1950|Reims 58, inspiration|1958||f|${R} ${W} ${B}|S:uni 1;N:v uni 1;T:coton
1950|Pérou, écharpe rouge|1957||f|${W} ${R} ${B}|L:echarpe/Inversée;N:polo uni 0;T:coton
1950|Basket champion 57|1957||b|${W} #018749 ${Z}|N:bv uni 1;T:satin;U:large 1;F:droit 1
1950|France rugby 58, inspiration|1958||r|#2354a5 ${W} ${R}|N:rugby uni 1;G:long;T:coton
1950|Uruguay 50, inspiration|1950||f|#79b7e5 ${W} ${B}|N:retro uni 1;T:coton;U:simple 1
1950|Suède 58, inspiration|1958||f|#ffd400 #1a5dab ${W}|N:retro uni 1;T:coton;U:simple 1
1950|Nice 56, inspiration|1956||f|${R} ${B} ${W}|L:rayV/Classiques;N:retro uni 1;T:coton;U:simple 1
1950|Wolverhampton 54, satin|1954||f|#f59d1c ${B} ${W}|N:v uni 1;T:satin;U:simple 1
1960|Angleterre 66, inspiration|1966|Umbro|f|${R} ${W} ${N}|N:rond uni 0;G:long;T:coton
1960|Celtic 67, inspiration|1967|Umbro|f|${W} #018749 ${B}|L:hoops/Classiques;N:rond uni 0;T:coton;B:uni
1960|Milan 63, inspiration|1963||f|${R} ${B} ${W}|L:rayV/Moyennes;N:rond uni 1;T:coton
1960|Santos 62, inspiration|1962||f|${W} ${B} ${X}|N:rond uni 0;T:coton
1960|Benfica 62, inspiration|1962||f|#d4152c ${W} ${B}|N:retro uni 0;T:coton
1960|Manchester 68, inspiration|1968|Umbro|f|#1b4aa0 ${W} ${R}|N:rond uni 1;G:long;T:coton;U:simple 1
1960|Los Angeles 65, inspiration|1965||b|${W} #1d5fae #7fb2e5|N:bround uni 1;T:satin;U:simple 1;F:droit 1 .022
1960|Galles rugby, inspiration|1965||r|${R} ${W} ${G}|N:rugby uni 1;G:long;T:coton
1960|Portugal 66, inspiration|1966||f|#b5122b #0a7a3e ${W}|N:rond uni 1;G:long;T:coton;U:simple 1
1960|Inter 64, inspiration|1964||f|#1457a8 ${B} ${W}|L:rayV/Classiques;N:rond uni 1;T:coton;U:simple 1
1960|Nantes 65, inspiration|1965||f|#ffe000 #0b7a3b ${W}|L:rayV/Classiques;N:retro uni 1;T:coton;U:simple 1
1960|Peñarol 66, inspiration|1966||f|${B} #ffc800 ${W}|L:rayV/Classiques;N:rond uni 0;T:coton;U:simple 0
1960|Independiente 65, inspiration|1965||f|${R} ${W} ${N}|N:v uni 1;G:long;T:coton;U:simple 1
1960|San Francisco 67, le cercle|1967||b|#ffcb1f #1d3f8f ${W}|L:nba/Golden Gate;N:bround uni 1;U:simple 1
1970|Brésil 70, inspiration|1970|Umbro|f|#f9dc2b #1a8f3c #1d4f9e|N:rond uni 1;U:simple 1;T:coton;Q:2 0
1970|Pays-Bas 74, inspiration|1974|Adidas|f|#f36c21 ${B} ${W}|N:rond uni 1;E:b3 1;U:simple 1;Q:2 1
1970|Allemagne 74, inspiration|1974|Adidas|f|${W} ${B} ${R}|N:rond uni 1;U:simple 1;T:coton;Q:1 0
1970|Argentine 78, inspiration|1978|Adidas|f|${W} #7cb9e8 ${B}|L:rayV/Moyennes;N:retro uni 0;E:b3 2;G:long;Q:2 0
1970|Pérou 78, inspiration|1978|Adidas|f|${W} ${R} ${B}|L:echarpe/Inversée;N:v uni 1;E:b3 1
1970|Écosse 78, inspiration|1978|Umbro|f|#14264f ${W} ${R}|N:retro uni 0;E:galon 1 2;U:bicolore 1 2
1970|Pays de Galles 76, inspiration|1976|Admiral|f|${R} ${Y} ${G}|L:marq/Galons courbes 78;N:retro uni 1;U:bicolore 1 2
1970|Angleterre 75, inspiration|1975|Admiral|f|${W} #1d3f8f ${R}|N:retro uni 1;E:b2 1;U:bicolore 2 1
1970|Coventry 78, inspiration|1978|Admiral|f|#5a3422 ${W} ${B}|L:marq/Galons courbes 78;N:retro uni 1;U:double 1
1970|Saint-Étienne 76, inspiration|1976|Le Coq Sportif|f|#00954c ${W} ${R}|N:rond tri 1 2;U:tricolore 1 2 3;T:coton
1970|Ajax 72, inspiration|1972|Le Coq Sportif|f|${W} #d2122e ${B}|L:centre/Large;N:rond uni 1;T:coton;U:simple 1
1970|Bayern 74, inspiration|1974|Adidas|f|${R} ${W} ${BL}|N:v uni 1;E:b3 1;U:simple 1
1970|Liverpool 77, inspiration|1977|Umbro|f|#c8102e ${W} ${Y}|N:v uni 1;U:double 1
1970|Cosmos 77, inspiration|1977|Umbro|f|${W} #0f7d43 ${Y}|N:v uni 1;U:simple 1;F:droit 1 .02
1970|Philadelphie 77, inspiration|1977||b|${W} ${R} ${BL}|N:bv tri 1 2;T:satin;F:droit 1 .04 2;U:bicolore 1 2
1970|Milwaukee 71, inspiration|1971||b|#0f7d43 ${W} ${R}|N:bround bicolore 1 2;T:satin;U:bicolore 1 2
1970|New York 73, inspiration|1973||b|${W} #1f5bb5 ${O}|N:bround bicolore 1 2;T:satin;U:bicolore 1 2;F:droit 1 .02
1970|Nouvelle-Zélande rugby 78, inspiration|1978|Canterbury|r|${B} ${W} ${X}|N:rugby uni 1;G:long;T:coton
1970|Barbarians 73, inspiration|1973||r|${B} ${W} ${N}|L:hoops/Larges;N:rugby uni 1;G:long;T:coton
1970|Zaïre 74, inspiration|1974|Adidas|f|#0b8a45 #ffd100 ${R}|N:rond uni 1;U:simple 1;E:b3 1
1970|Pologne 74, inspiration|1974|Adidas|f|${W} ${R} ${B}|N:rond uni 1;E:b3 1;U:simple 1
1970|Mar del Plata 78, rayures vertes|1978||f|${W} #0f8a43 ${B}|L:rayV/Classiques;N:v uni 1;U:simple 1
1970|Crystal Palace 76, écharpe|1976|Admiral|f|${W} ${R} ${BL}|L:echarpe/Bicolore;N:retro uni 0;U:tricolore 1 2 1
1970|Leeds 74, inspiration|1974|Admiral|f|${W} #1d4ba0 #ffd000|N:retro uni 1;U:tricolore 1 2 1
1970|Tampa 75, cerceaux|1975||f|#ffd600 #00843d ${W}|L:hoops/Larges;N:v uni 1;U:simple 1
1970|Bastia 78, inspiration|1978||f|#1f55b5 ${W} ${B}|N:retro uni 1;G:long;U:simple 1
1970|Irlande rugby 74, inspiration|1974||r|#0a7a45 ${W} #0a7a45|N:rugby uni 1;G:long;T:coton;U:cote 1
1970|Écosse rugby 75, inspiration|1975||r|#14284f ${W} ${W}|N:rugby uni 1;G:long;T:coton;U:cote 1
1970|Lions 71, inspiration|1971||r|#c8102e ${W} #14284f #0a7a45|N:rugby uni 1;G:long;T:coton;U:cote 2
1970|Béziers 78, inspiration|1978||r|#c8102e #1c3f94 ${W}|N:rugby uni 1;G:long;T:coton;U:cote 1
1970|New York ABA 74, inspiration|1974||b|${W} #1d3f8f ${R}|L:nba/ABA, bande étoilée;N:bround bicolore 1 2;U:bicolore 1 2
1970|Denver ABA 75, inspiration|1975||b|#5a2d91 #ffc72c ${W}|N:bround uni 1;F:droit 1 .04 2;U:simple 1
1980|France 84, inspiration|1984|Adidas|f|#2456a8 ${W} ${R}|L:nat/France 84;N:v uni 1;E:b3 1;U:simple 2;T:satin
1980|France 82, inspiration|1982|Adidas|f|#2456a8 ${W} ${R}|L:pins/Fines 3 cm@.7;N:v uni 1;E:b3 1;U:simple 2
1980|Italie 82, inspiration|1982|Le Coq Sportif|f|#1f64b4 ${W} ${G}|N:retro bord 0 1;U:tricolore 3 1 2;T:satin
1980|Allemagne 88, inspiration|1988|Adidas|f|${W} ${B} ${R} ${Y}|L:nat/Allemagne 90;N:rond uni 1;T:satin;Q:1 0
1980|Pays-Bas 88, inspiration|1988|Adidas|f|#f36c21 #ffb27a ${W}|L:nat/Pays-Bas 88;N:v uni 2;E:b3 2;T:satin;U:simple 2
1980|Danemark 86, inspiration|1986|Hummel|f|#d0112b ${W} #f28a97|L:nat/Danemark 86;N:v uni 1;T:satin;U:simple 1
1980|URSS 88, inspiration|1988|Adidas|f|${W} #d0112b #f3a7ae|L:nat/Pays-Bas 88;N:v uni 1;E:b3 1;T:satin
1980|Belgique 84, inspiration|1984|Adidas|f|${R} ${Y} ${B}|L:nat/Belgique 84;N:v uni 1;T:satin
1980|Argentine 86, inspiration|1986|Le Coq Sportif|f|${W} #79b9e6 ${B}|L:rayV/Moyennes;N:rond uni 2;T:satin;Q:2 0
1980|Naples 87, inspiration|1987||f|#3f9fdc ${W} ${N}|N:v uni 1;U:simple 1;T:satin
1980|Milan 89, inspiration|1989|Kappa|f|${R} ${B} ${W}|L:rayV/Moyennes;N:rond uni 1;U:simple 1;T:satin
1980|Juventus 84, inspiration|1984|Kappa|f|${W} ${B} ${Y}|L:rayV/Classiques;N:rond uni 1;U:simple 1
1980|Liverpool 89, inspiration|1989|Adidas|f|#c8102e ${W} #e85a6c|L:clubs/Mersey, éclats 89;N:v uni 1;E:b3 1;T:satin
1980|Arsenal 88, inspiration|1988|Adidas|f|#dc1f2e ${W} ${N}|S:uni 1;N:v uni 1;E:b3 0;T:satin
1980|Manchester United 84, inspiration|1984|Adidas|f|#d4152c ${W} ${B}|N:vinsert uni 1 1;E:b3 1;U:simple 1;T:satin
1980|Coventry 87, inspiration|1987|Hummel|f|#7fc4ea ${W} ${N}|L:moitie/Moitié-moitié,rayV/Fines serrées@.5;N:v uni 1;T:satin
1980|Bordeaux 85, inspiration|1985|Adidas|f|#0b1f45 ${W} ${R}|L:chevron/V large;N:v uni 1;E:b3 1
1980|Barcelone 84, inspiration|1984||f|#1d3f8f #a3142f ${Y}|L:rayV/Larges;N:v uni 2;U:simple 2
1980|Los Angeles 87, inspiration|1987|Champion|b|#fdb927 #552583 ${W}|N:bround bicolore 1 2;U:bicolore 1 2;F:droit 1 .035 2;T:mesh
1980|Chicago 88, inspiration|1988|Champion|b|#ce1141 ${W} ${B}|N:bv bicolore 1 2;U:bicolore 1 2;T:mesh
1980|Denver 82, inspiration|1982||b|${W} #1d3f8f #f2a900 #0f7d43|L:nba/Denver, skyline 82;N:bv uni 1;U:simple 1
1980|Boston 86, inspiration|1986|Champion|b|#007a33 ${W} ${Z}|N:bround bord 1 1;U:double 1;F:droit 1 .02
1980|France rugby 87, inspiration|1987|Adidas|r|#2354a5 ${W} ${R}|N:rugby uni 1;E:b3 1;G:long;T:coton;U:cote 0
1980|Australie rugby 84, inspiration|1984||r|#f7b718 #0f5c3a ${W}|N:rugby uni 1;G:long;T:coton;U:cote 1
1980|Nantes 83, inspiration|1983||f|#ffe000 #00843d ${W}|N:v uni 1;E:b3 1;U:simple 1;T:satin
1980|Monaco 82, diagonale|1982||f|${W} #d5152c ${B}|L:forme/Triangle rectangle~mo;N:v uni 1;U:simple 1;T:satin
1980|Everton 85, bavette|1985|Le Coq Sportif|f|#1b4aa3 ${W} ${B}|L:jougs/En V;N:v uni 1;U:simple 1;T:satin
1980|Aston Villa 82, inspiration|1982|Le Coq Sportif|f|#7a1f3d #95c8ec ${W}|L:pins/Fines 3 cm@.7;S:uni 1;N:v uni 1;U:simple 0;T:satin
1980|Tottenham 82, inspiration|1982|Le Coq Sportif|f|${W} #14224a ${Y}|L:pins/Fines 5 cm@.25;N:v uni 1;U:simple 1;T:satin
1980|Stuttgart 84, anneau rouge|1984|Adidas|f|${W} #dc1a22 ${B}|L:poitrine/Classique;N:v uni 1;E:b3 1;U:simple 1;T:satin
1980|Cameroun 82, inspiration|1982|Le Coq Sportif|f|#0b7d3e ${R} ${Y}|N:retro uni 1;U:tricolore 1 2 1
1980|Algérie 82, inspiration|1982||f|${W} #0a7a45 ${R}|N:v uni 1;F:droit 1 .035;U:simple 1
1980|Maroc 86, inspiration|1986|Adidas|f|#c1121f #0a7a45 ${W}|N:v uni 1;E:b3 1;U:simple 1;T:satin
1980|Glasgow 84, inspiration|1984|Umbro|f|#f3d21c #0a7a45 ${W}|L:clubs/Glasgow, bourdon 84;N:v uni 1;U:simple 1
1980|PSV 88, inspiration|1988|Adidas|f|${R} ${W} ${B}|N:v uni 1;E:b3 1;U:simple 1;T:satin
1980|Marseille 89, inspiration|1989|Adidas|f|${W} #2faee0 #1b4aa3|N:v uni 1;E:b3 1;U:simple 1;T:satin
1980|Toulon rugby 87, inspiration|1987||r|${R} ${B} ${Y}|N:rugby uni 1;G:long;T:coton;U:cote 1
1980|Lourdes rugby 80, inspiration|1980||r|${R} #1f55b5 ${W}|L:hoops/Larges;N:rugby uni 2;G:long;T:coton
1980|Detroit 89, inspiration|1989||b|${W} #1d42ba #c8102e|N:bv bicolore 1 2;F:droit 1 .035 2;U:bicolore 1 2
1980|Atlanta 82, inspiration|1982||b|#c8102e ${W} #ffc72c|N:bv bicolore 1 2;F:droit 1 .04 2;U:bicolore 1 2
1980|Houston 86, inspiration|1986||b|${R} #ffc72c ${W}|N:bv uni 1;F:droit 1 .03 2;U:simple 1
1990|Argentine 98, extérieur|1998|Adidas|f|#1b2b63 ${W} #7cb9e8|N:v uni 1;S:uni 1 raglan;P:2;E:b3 0;F:courbe 1 .05 2;U:simple 0;M:1;T:satin
1990|Real Madrid 99, extérieur|1999|Adidas|f|${B} ${W} ${Z}|L:forme/Empiècement courbe~w1;N:polo bord 0 1;E:b3 1;S:dos;U:lisere 1 2;M:1
1990|France 98, inspiration|1998|Adidas|f|#23479e ${W} ${R}|L:nat/France 98;N:retro uni 1;E:b3 1;U:bicolore 2 1;T:satin
1990|Brésil 98, inspiration|1998|Nike|f|#f9dc2b #1a8f3c #1d4f9e|N:rondlarge uni 1;U:bicolore 1 0;F:courbe 1 .02;Q:2 0
1990|Allemagne 90, inspiration|1990|Adidas|f|${W} ${B} ${R} ${Y}|L:nat/Allemagne 90;N:v uni 1;E:b3 1;T:satin;Q:1 0
1990|Allemagne 94, inspiration|1994|Adidas|f|${W} ${B} ${R} ${Y}|L:nat/Allemagne 94;N:retro uni 1;T:satin
1990|Croatie 98, inspiration|1998|Lotto|f|${W} #e2001a ${BL}|L:nat/Croatie 98;N:polo uni 0;T:satin
1990|Mexique 98, inspiration|1998||f|#0b6b3a #0a4f2c ${W} ${R}|L:nat/Mexique 98;N:polo uni 2;U:bicolore 3 2;T:satin
1990|Jamaïque 98, inspiration|1998|Kappa|f|#f7d417 ${G} ${B}|L:nat/Jamaïque 98;N:v uni 2;T:satin
1990|Japon 98, inspiration|1998|Asics|f|#1b3f94 ${W} ${R}|L:nat/Japon 98;N:rond uni 2;T:satin
1990|Nigeria 94, inspiration|1994|Adidas|f|${G} ${W} ${B}|L:nat/Nigeria 94;N:retro uni 1;T:satin
1990|États-Unis 94, étoiles|1994|Adidas|f|#4b77ad ${W} ${R}|L:nat/États-Unis 94 étoiles;N:retro uni 2;T:satin
1990|États-Unis 94, vagues|1994|Adidas|f|${W} ${R} ${N}|L:nat/États-Unis 94 vagues;N:retro uni 2;T:satin
1990|Espagne 94, inspiration|1994|Adidas|f|#d0112b ${Y} ${N}|L:nat/Espagne 94;N:retro uni 2;T:satin
1990|Angleterre 96, inspiration|1996|Umbro|f|${W} ${N} #6fc3d6|N:polo bord 0 1;U:lisere 2 1;T:satin
1990|Angleterre 90, troisième|1990|Umbro|f|#8fc9ee #6aaede ${W} ${N}|L:nat/Angleterre 90 third;N:retro uni 2;T:satin
1990|Arsenal 91, extérieur|1991|Adidas|f|#f4d21f ${N} ${R}|L:clubs/Londres, banane 91;N:rond uni 1;E:b3 1;T:satin
1990|Manchester United 90, extérieur|1990|Adidas|f|${W} #2563b0 #8db9e6|L:clubs/Manchester extérieur 90;N:v uni 1;E:b3 1;T:satin
1990|Manchester United 92, inspiration|1992|Umbro|f|#d4152c ${W} ${B}|N:lacet uni 1;U:lisere 2 1;T:satin
1990|Manchester United 99, inspiration|1999|Umbro|f|#d4152c ${W} ${B}|N:polozip uni 0;U:bicolore 2 1;F:droit 2 .02;T:satin
1990|Liverpool 91, inspiration|1991|Adidas|f|#c8102e ${W} ${G}|L:clubs/Trois barres épaule 91;N:rond uni 1;T:satin
1990|Marseille 93, inspiration|1993|Adidas|f|${W} #2faee0 ${B}|L:clubs/Trois barres hanche 92;N:rond uni 1;T:satin
1990|Bayern 91, inspiration|1991|Adidas|f|${R} ${BL} ${W}|L:rayV/Larges@.9;N:retro uni 2;T:satin
1990|Dortmund 96, inspiration|1996|Nike|f|#fde100 ${B} #d7ff2e|N:retro uni 1;F:pointe 1 .05;U:large 1;T:satin
1990|Ajax 95, inspiration|1995|Umbro|f|${W} #d2122e ${B}|L:centre/Large;N:polo uni 1;U:bicolore 1 2;T:satin
1990|Ajax 89, extérieur|1989|Umbro|f|#1f4f9e ${W} #7fb2e5 ${R}|L:clubs/Amsterdam, craquelé 89;N:retro uni 1;T:satin
1990|Parme 98, inspiration|1998|Lotto|f|#fddd04 #1b3f94 ${W}|L:hoops/Très larges;N:retro uni 1;T:satin
1990|Fiorentina 98, inspiration|1998|Fila|f|#5b2a86 ${W} ${R}|N:retro bord 0 1;U:bicolore 2 1;F:courbe 1 .02;T:satin
1990|Fiorentina 92, extérieur|1992|Lotto|f|${W} #5b2a86 ${R}|L:clubs/Florence, éclats 92;N:retro uni 1;T:satin
1990|Juventus 96, inspiration|1996|Kappa|f|${W} ${B} ${Y}|L:rayV/Larges;N:retro uni 1;T:satin
1990|Inter 98, inspiration|1998|Nike|f|${B} #1b5fb5 ${Z}|L:rayV/Moyennes;N:v uni 0;U:lisere 1 2;T:satin
1990|Barcelone 92, inspiration|1992|Kappa|f|#1d3f8f #a3142f ${W}|L:rayV/Larges;N:retro uni 1;T:satin;U:simple 0
1990|Barcelone 97, extérieur|1997|Kappa|f|#2fb5a6 #1d3f8f #a3142f|L:degrade/Des deux côtés@.35;N:retro bord 1 2;F:droit 2 .02;T:satin
1990|Norwich 92, inspiration|1992||f|#fff200 #00a650 ${W}|L:clubs/Norfolk 92;N:retro uni 1;T:satin
1990|Schalke 97, inspiration|1997|Adidas|f|#1c4f9c ${W} ${B}|N:retro bord 0 1;E:b3 1;U:simple 1;T:satin
1990|Bochum 97, inspiration|1997||f|#1c4f9c ${W} ${R} ${Y}|L:clubs/Ruhr, arc-en-ciel 97;N:v uni 1;T:satin
1990|Boca 96, inspiration|1996|Nike|f|#12326e #f7b718 ${W}|L:poitrine/Large;N:v uni 1;U:simple 1;T:satin
1990|River 96, inspiration|1996|Adidas|f|${W} ${R} ${B}|L:echarpe/Inversée;N:v uni 1;E:b3 1;T:satin
1990|Flamengo 95, inspiration|1995|Umbro|f|#c4122f ${B} ${W}|L:hoops/Larges;N:retro uni 2;T:satin
1990|PSG 96, inspiration|1996|Nike|f|#10254f #d6122f ${W}|L:centre/Lisérée large;N:polo uni 1;U:bicolore 1 2;T:satin
1990|Lens 98, inspiration|1998||f|#f6c700 #d8152c ${B}|L:rayV/Larges;N:retro uni 1;T:satin
1990|Toronto 96, inspiration|1996|Champion|b|#53307d ${B} ${R} ${X}|L:nba/Toronto, dents 95;N:bv bicolore 1 2;U:bicolore 1 2;T:mesh
1990|Utah 97, inspiration|1997|Champion|b|#3a2a73 #38b6c4 #a5562f ${W}|L:nba/Salt Lake, montagne 97;N:bv uni 1;U:bicolore 1 2;T:mesh
1990|Phoenix 93, inspiration|1993|Champion|b|#3a2470 #f26a21 #f7b718 ${W}|L:nba/Phoenix, soleil filant 93;N:bround uni 1;U:simple 1;T:mesh
1990|Vancouver 96, inspiration|1996|Champion|b|#18a7a0 ${B} #b8593b ${W}|L:nba/Vancouver, frises 96;N:bv uni 1;U:bicolore 1 2;T:mesh
1990|Orlando 95, inspiration|1995|Champion|b|${B} ${W} #1f6fc0|L:pins/Fines 5 cm;N:bv bicolore 1 2;U:bicolore 1 2;T:mesh
1990|Charlotte 92, inspiration|1992|Champion|b|#1d8a99 ${W} #3a2a73|L:pins/Fines 5 cm;N:bv bicolore 1 2;U:bicolore 1 2;T:mesh
1990|Houston 96, inspiration|1996|Champion|b|#14264f ${W} ${R} ${X}|L:nba/Houston, rayures bombées 96;N:bround uni 2;U:simple 2;T:mesh
1990|Atlanta 96, faucon en vol|1996|Champion|b|#c8102e ${B} ${Y}|L:degrade/Du bas,plumes/Ailes déployées@.8;N:bv uni 1;U:bicolore 1 2;T:mesh
1990|Fidji rugby 99, inspiration|1999||r|${W} ${B} #5fb3e0|L:rugb/Fidji, tapa@.3;N:rugby uni 1;T:coton
1990|Afrique du Sud rugby 95, inspiration|1995||r|#0b5c3b #f7c531 ${W}|N:rugby uni 1;G:long;T:coton;U:cote 1
1990|Nouvelle-Zélande rugby 96, inspiration|1996|Canterbury|r|${B} ${W} ${X}|N:rugby uni 1;G:long;T:coton;U:cote 0
1990|Toulouse rugby 95, inspiration|1995||r|${B} ${R} ${W}|L:hoops/Larges;N:rugby uni 2;G:long;T:coton
1990|Cameroun 90, inspiration|1990|Adidas|f|#0b7d3e ${Y} ${R}|N:v bicolore 1 2;E:b3 1;U:bicolore 2 1;T:satin
1990|Colombie 90, inspiration|1990|Adidas|f|#d5152c #ffd100 #1c3f94|N:v uni 2;E:b3 1;U:bicolore 2 1;T:satin
1990|Italie 94, inspiration|1994|Diadora|f|#1a5fb4 #1450a0 ${W} #0a7a45|L:losange/Petits losanges@.45;N:retro uni 2;U:tricolore 3 2 3;T:satin
1990|Suède 94, inspiration|1994|Adidas|f|#ffd400 #1a5dab ${W}|N:retro uni 1;E:b3 1;U:simple 1;T:satin
1990|Roumanie 94, inspiration|1994|Adidas|f|#ffd100 ${R} #1c3f94|N:retro uni 2;F:pointe 1 .05;U:bicolore 1 2;T:satin
1990|Bulgarie 94, inspiration|1994|Adidas|f|${W} #0a8a4a ${R}|N:retro uni 1;F:pointe 1 .05;U:bicolore 1 2;T:satin
1990|Écosse 96, tartan|1996|Umbro|f|#14284f #0a5a46 #6b2a56 ${W}|L:tartan/Tartan@.55;N:retro uni 3;U:simple 3;T:satin
1990|Colombie 98, inspiration|1998|Reebok|f|#ffd100 #1c3f94 ${R}|N:polo uni 1;F:courbe 1 .03 2;U:bicolore 1 2;T:satin
1990|Afrique du Sud 98, inspiration|1998|Kappa|f|#ffc800 #0a7a45 ${B}|N:retro uni 1;F:courbe 1 .035;U:bicolore 1 2;T:satin
1990|Nantes 95, inspiration|1995||f|#ffe000 #0a8a4a ${W}|L:rayV/Classiques;N:retro uni 1;U:simple 1;T:satin
1990|Auxerre 96, inspiration|1996||f|${W} #1f6cc0 ${N}|N:polo uni 1;S:uni 1;U:simple 0;T:satin
1990|Monaco 97, diagonale|1997||f|${W} #d5152c ${Z}|L:forme/Triangle rectangle~mo;N:retro uni 1;U:bicolore 1 2;T:satin
1990|Newcastle 96, grand-père|1996|Adidas|f|${B} ${W} #1f6cc0|L:rayV/Larges;N:polo uni 1;U:bicolore 1 0;T:satin
1990|Newcastle 95, extérieur|1995|Adidas|f|#6b1631 #14224a ${W}|L:hoops/Larges;N:polo uni 2;U:simple 2;T:satin
1990|Blackburn 95, inspiration|1995|Asics|f|#1b4aa3 ${W} ${R}|L:moitie/Moitié-moitié;N:retro uni 1;U:bicolore 2 1;T:satin
1990|Lazio 99, inspiration|1999|Puma|f|#8ccaf0 ${W} ${N}|N:mao bord 0 2;F:courbe 1 .03;U:bicolore 1 2;T:satin
1990|Sampdoria 91, inspiration|1991||f|#1c57a5 ${W} ${R} ${B}|L:forme/Bande quatre horizontale;N:retro uni 1;U:simple 1;T:satin
1990|Naples 90, inspiration|1990|Ennerre|f|#3aa0de ${W} ${N}|N:rond uni 1;U:simple 1;T:satin
1990|Feyenoord 99, inspiration|1999|Kappa|f|${R} ${W} ${B}|L:moitie/Moitié-moitié;N:retro uni 2;U:simple 2;T:satin
1990|Bruges 96, inspiration|1996||f|${B} #1f6cc0 ${W}|L:rayV/Larges;N:retro uni 1;U:simple 1;T:satin
1990|Leicester rugby 97, inspiration|1997|Cotton Traders|r|#0a5a3c ${R} ${W}|L:hoopsR/Rugby tricolores;N:rugby uni 2;G:long;T:coton
1990|Bath 98, inspiration|1998||r|#1f55b5 ${B} ${W}|L:hoopsR/Rugby tricolores;N:rugby uni 2;G:long;T:coton
1990|Brive 97, inspiration|1997||r|${W} ${B} ${R}|L:poitrine/Large;N:rugby uni 1;G:long;T:coton;U:cote 1
1990|Écosse rugby 91, inspiration|1991||r|#14284f ${W} #6b2a86|N:rugby uni 1;G:long;T:coton;U:cote 1
1990|Samoa rugby 91, inspiration|1991||r|#1f4fa8 ${W} ${R}|N:rugby uni 1;G:long;T:coton;U:cote 1
1990|Argentine rugby 99, inspiration|1999||r|#8fc9ee ${W} ${N}|L:hoops/Larges;N:rugby uni 1;G:long;T:coton
1990|Lituanie 92, teinture|1992||b|#ffd100 #0a8a4a ${R}|L:tie/Spirale;N:bround uni 2;U:simple 2;T:mesh
1990|États-Unis 92, basket|1992|Champion|b|${W} #14284f ${R}|N:bv bicolore 1 2;F:droit 1 .045 2;U:bicolore 1 2;T:mesh
1990|Chicago 96, rayures noires|1996|Champion|b|${B} ${R} ${W}|L:pins/Fines 5 cm;N:bv bicolore 1 2;U:bicolore 1 2;T:mesh
1990|Seattle 96, inspiration|1996|Champion|b|${W} #00573c #a6341b #f2a900|N:bv tri 1 2 3;F:courbe 1 .045 2;U:bicolore 1 2;T:mesh
1990|Milwaukee 95, inspiration|1995|Champion|b|#4b2a86 #00573c ${X}|N:bv bicolore 1 2;F:pointe 1 .06 2;U:bicolore 1 2;T:mesh
1990|Detroit 97, inspiration|1997|Champion|b|#0e7a86 #7a1230 #f2a900 ${B}|N:bv tri 1 2 3;F:courbe 1 .045 2;U:bicolore 1 2;T:mesh
1990|Limoges 93, inspiration|1993||b|#ffd600 #0a7a45 ${W}|N:bv uni 1;F:droit 1 .035;U:simple 1;T:mesh
1990|Pau-Orthez 98, inspiration|1998||b|${W} #0a7a45 ${Y}|N:bv uni 1;F:courbe 1 .035 2;U:simple 1;T:mesh
2000|France 2000, inspiration|2000|Adidas|f|#23479e ${W} ${R}|L:poitrine/Fine;N:v bord 0 2;E:b3 1;F:courbe 2 .02
2000|France 2006, extérieur|2006|Adidas|f|${W} #23479e ${R}|N:v uni 1;S:uni 0 raglan;P:2;E:b3 1;F:courbe 1 .02
2000|Portugal 2004, inspiration|2004|Nike|f|#a3142f ${G} ${Y}|N:vfin uni 1;S:uni 0 raglan;P:1;U:fin 2
2000|Brésil 2002, inspiration|2002|Nike|f|#f9dc2b #1a8f3c #1d4f9e|L:forme/Flancs courbes;N:rondlarge uni 1;S:uni 0 raglan;P:1;Q:2 0
2000|Cameroun 2002, sans manches|2002|Puma|f|#0b8a43 ${R} ${Y}|N:vfin uni 1;G:none;U:bicolore 1 2;F:droit 1 .02
2000|Arsenal 2005, Highbury|2005|Nike|f|#6b1a2c ${Z} ${W}|N:rond bord 0 1;U:fin 1
2000|Arsenal 2003, inspiration|2003|Nike|f|#dc1f2e ${W} ${N}|S:uni 1;N:vfin uni 1;F:courbe 1 .03
2000|Milan 2007, inspiration|2007|Adidas|f|${R} ${B} ${W}|L:rayV/Moyennes;N:polo uni 1;E:b3 2;S:uni 1
2000|Barcelone 2009, inspiration|2009|Nike|f|#1d3f8f #a3142f ${Y}|L:moitie/Moitié-moitié;N:rond uni 2;S:alt;U:fin 2
2000|Real Madrid 2002, centenaire|2002|Adidas|f|${W} ${N} ${Z}|N:rond bord 0 2;U:fin 2;E:b3 1
2000|Chelsea 2005, inspiration|2005|Umbro|f|#1b4aa0 ${W} ${Z}|N:polo bord 0 1;F:courbe 1 .02;U:fin 2
2000|Lyon 2006, inspiration|2006|Umbro|f|${W} #1a3f94 #d8152c|L:bandes3/Haut de poitrine;N:mao uni 0;U:bicolore 1 2
2000|Rome 2001, moulant|2001|Kappa|f|#8e1f2f #f0a81c ${B}|N:mao uni 1;S:uni 0 raglan;P:1;T:lisse
2000|Italie 2000, moulant|2000|Kappa|f|#1f64b4 ${W} ${G}|N:polo uni 0;T:lisse;U:fin 1
2000|Marseille 2008, inspiration|2008|Adidas|f|#1b3a6b #2faee0 ${W}|L:rayFondu/Bords doux@.7;N:v uni 1;E:b3 1
2000|Celtic 2004, inspiration|2004|Umbro|f|${W} #018749 ${Y}|L:hoops/Classiques;N:vcroise uni 1;B:uni
2000|Los Angeles 2001, inspiration|2001|Nike|b|#fdb927 #552583 ${W}|N:bv bicolore 1 2;U:bicolore 1 2;F:courbe 1 .05 2;T:mesh
2000|Philadelphie 2001, inspiration|2001|Reebok|b|${B} ${W} ${R} ${Z}|N:bround bicolore 1 2;U:bicolore 2 3;F:vague 3 .04 1;T:mesh
2000|Miami 2006, inspiration|2006|Adidas|b|${W} #98002e ${B}|N:bv bicolore 1 2;U:bicolore 1 2;F:droit 1 .03 2;T:mesh
2000|Sacramento 2002, inspiration|2002||b|#4a2f80 ${W} ${B} ${X}|N:bv bicolore 1 2;U:bicolore 1 2;F:pointe 2 .05 3;T:mesh
2000|Angleterre rugby 2003, inspiration|2003|Nike|r|${W} ${R} ${N}|L:forme/Bande courbe~w1;N:mao uni 0;F:courbe 1 .03
2000|France rugby 2007, inspiration|2007|Nike|r|#17335f ${W} ${R}|N:mao bord 0 2;F:courbe 2 .02 1;T:lisse
2000|Australie rugby 2003, inspiration|2003|Canterbury|r|#f3b51b #0f5c3a ${W}|N:mao uni 1;S:uni 0 raglan;P:1;F:courbe 1 .04
2000|Stade français, fleurs|2008|Adidas|r|#e85a9b #2a1f4a ${W}|L:rugb/Fleurs de lys bicolores@.8;N:mao uni 1;E:b3 2
2000|Argentine rugby 2007, inspiration|2007|Nike|r|#7cb9e8 ${W} ${N}|L:hoops/Très larges;N:mao uni 1
2000|Corée 2002, inspiration|2002|Nike|f|#e8384f ${W} #1c3f94|N:rondfin uni 1;S:uni 0 raglan;P:1;U:bicolore 1 2
2000|Sénégal 2002, inspiration|2002||f|${W} #0a8a4a ${Y} ${R}|N:v bicolore 1 3;F:courbe 1 .035 2;U:tricolore 1 2 3
2000|Turquie 2002, bande rouge|2002|Adidas|f|${W} ${R} ${B}|L:poitrine/Classique;N:rond uni 1;U:fin 1
2000|Grèce 2004, inspiration|2004|Adidas|f|#1f5fb8 ${W} ${N}|N:v uni 1;E:b3 1;F:courbe 1 .03;U:fin 1
2000|Italie 2006, inspiration|2006|Puma|f|#1a5fb4 #0f3f86 ${Z} ${W}|N:mao bord 0 2;F:courbe 1 .04 2;U:lisere 2 1
2000|Ghana 2006, inspiration|2006|Puma|f|${W} ${B} ${R} ${Y}|N:mao uni 1;F:courbe 1 .035 3;U:tricolore 2 3 1
2000|Monaco 2004, diagonale|2004||f|${W} #d5152c ${Z}|L:forme/Triangle rectangle~mo;N:rondfin uni 1;U:fin 2
2000|Liverpool 2005, inspiration|2005|Reebok|f|#c8102e ${W} ${Y}|N:mao bord 0 1;P:1;F:courbe 1 .025;U:fin 1
2000|Valence 2004, inspiration|2004|Nike|f|${W} ${B} ${O}|N:rondfin uni 1;S:uni 0 raglan;P:2;U:bicolore 1 2
2000|La Corogne 2000, inspiration|2000||f|${W} #1f6cc0 ${N}|L:rayV/Classiques;N:v uni 1;U:simple 1
2000|Porto 2004, inspiration|2004|Nike|f|${W} #1c4fa0 ${N}|L:rayV/Larges;N:rondfin uni 1;U:fin 1
2000|Fenerbahçe 2007, inspiration|2007|Adidas|f|#14224a #ffdf00 ${W}|L:rayV/Classiques;N:rondfin uni 1;E:b3 2;U:fin 1
2000|Bayern 2001, inspiration|2001|Adidas|f|#b3122b ${W} #14224a|N:v bicolore 1 2;E:b3 1;F:courbe 2 .03 1;U:fin 1
2000|Biarritz 2006, inspiration|2006||r|${R} ${W} ${B}|L:blocs/Oblique;N:mao uni 1;U:fin 1;T:lisse
2000|Munster 2006, inspiration|2006||r|#c8102e #14284f ${Y}|N:mao bord 0 1;F:courbe 1 .035 2;U:fin 1;T:lisse
2000|Wasps 2004, inspiration|2004||r|${B} #f2b800 ${W}|N:mao uni 1;F:courbe 1 .035;U:fin 1;T:lisse
2000|Perpignan 2009, sang et or|2009||r|#c8102e #f2b800 ${N}|L:rayV/Classiques;N:mao uni 2;U:fin 2;T:lisse
2000|Phoenix 2005, inspiration|2005|Reebok|b|${W} #5a2d91 #e56020 ${X}|N:bv bicolore 1 2;F:courbe 1 .045 2;U:bicolore 1 2;T:mesh
2000|Cleveland 2007, inspiration|2007|Reebok|b|#7a1230 #f2b800 ${W}|N:bv bicolore 1 2;F:droit 1 .03 2;U:bicolore 1 2;T:mesh
2000|San Antonio 2005, inspiration|2005|Reebok|b|${B} ${X} ${W}|N:bround bicolore 1 2;F:droit 1 .025 2;U:bicolore 1 2;T:mesh
2000|Dallas 2006, inspiration|2006|Reebok|b|#1560bd ${N} ${X}|N:bv bicolore 1 2;F:courbe 1 .045 2;U:bicolore 1 2;T:mesh
2000|Denver 2007, inspiration|2007|Reebok|b|#8fc3ea #14284f #f2b800|N:bv bicolore 1 2;F:droit 1 .035 2;U:bicolore 1 2;T:mesh
2000|Argentine 2004, basket|2004||b|#8fc9ee ${W} ${N}|L:rayV/Classiques;N:bv uni 2;U:simple 2;T:mesh
2010|Allemagne 2014, inspiration|2014|Adidas|f|${W} #e2001a #b3001b #7d0a1c|L:chevron/Tricolore;N:rondfin uni ${B};E:b3 ${B};U:fin ${B}
2010|Allemagne 2018, inspiration|2018|Adidas|f|${W} ${B} ${X}|L:nat/Allemagne 2018;N:rond uni 1;E:b3 1;U:fin 1
2010|Nigeria 2018, inspiration|2018|Nike|f|#7be08a ${W} ${B}|L:nat/Nigeria 2018;N:rondfin uni 1;S:motif;U:fin 2
2010|Belgique 2018, inspiration|2018|Adidas|f|#d0112b ${Y} ${B}|L:nat/Belgique 84@.8;N:rondfin uni 2;E:b3 1
2010|France 2018, inspiration|2018|Nike|f|#1b2b57 #8fb4e8 ${R} ${W}|L:trame/Des côtés@.35;N:polo uni 0;U:lisere 2 3
2010|Espagne 2018, inspiration|2018|Adidas|f|#c8102e ${Y} #2a4a8f|L:nat/Espagne 94;N:rondfin uni 1;E:b3 1
2010|Croatie 2018, extérieur|2018|Nike|f|#14181f #2c3340 #4fb0e5|L:damier/Grands carreaux;N:rondfin uni 2;U:fin 2
2010|Mexique 2014, inspiration|2014|Adidas|f|#0b7a4b #e2001a ${W}|L:zigzag/Unique,zigzag/Fin@.4;N:rondfin uni 1;E:b3 2
2010|Barcelone 2015, cerceaux|2015|Nike|f|#1d3f8f #a3142f ${Y}|L:hoops/Larges;N:rondfin uni 2;F:droit 2 .01
2010|Barcelone 2012, dégradé|2012|Nike|f|#a3142f #1d3f8f #f7941d|L:rayFondu/Un bord net,degrade/Des deux côtés@.5;N:v uni 2
2010|Juventus 2015, extérieur|2015|Adidas|f|#ff6fae ${W} ${B}|N:polo uni 0;E:b3 2;U:fin 2
2010|Bayern 2010, cerceaux|2010|Adidas|f|${R} ${W} #a50f22|L:hoops/Fins@.6;N:polo uni 1;E:b3 1
2010|Dortmund 2012, inspiration|2012|Puma|f|#fde100 ${B} ${X}|L:rayFondu/Fondu vers le haut@.9;N:vfin uni 1;U:simple 1
2010|Manchester City 2016, inspiration|2016|Nike|f|#98c5e9 ${N} ${W}|N:rondfin uni 1;S:uni 1;U:non;K:0 1 cer
2010|Manchester United 2013, vichy|2012|Nike|f|#c8102e #8e0d20 ${W} ${B}|L:tartan/Vichy@.8;N:maobt uni 3;U:fin 3
2010|Southampton 2013, inspiration|2013|Adidas|f|#d71920 ${W} ${Z}|L:pins/Doubles;N:vfin uni 1;E:b3 1
2010|Atlético 2017, coups de pinceau|2017|Nike|f|${R} ${W} ${BL}|L:rayPinceau/Pinceau large;N:rondfin uni 2;U:fin 2
2010|Sampdoria 2015, inspiration|2015|Joma|f|#1c57a5 ${W} ${R} ${B}|L:forme/Bande quatre horizontale;N:polo uni 1
2010|Rayo, éclair arc-en-ciel|2015|Kelme|f|${B} ${R} ${Y} #2fae5f|L:forme/Écharpe trois couleurs;N:rondfin uni 1
2010|Saint-Étienne 2016, inspiration|2016|Le Coq Sportif|f|#00954c #007a3e ${W}|L:rayV/Serrées;N:maoV bord 0 2;U:bicolore 2 0
2010|Rennes 2018, inspiration|2018|Puma|f|#d8152c ${B} ${W}|N:polo uni 1;S:uni 1;U:non
2010|Golden State 2017, inspiration|2017|Nike|b|#1d428a #ffc72c ${W}|N:bvins uni 1 0;U:fin 1;F:courbe 1 .02;T:mesh
2010|Miami, nuit tropicale|2018|Nike|b|${B} #ff5fa2 #41c6e8|L:nba/Miami, bandes néon;N:bround bicolore 1 2;U:bicolore 1 2;T:mesh
2010|Cleveland 2016, à manches|2016|Adidas|b|${B} ${W} #860038|N:rondfin uni 1;G:short;U:fin 1
2010|Brooklyn, camouflage|2017|Nike|b|${B} #3a3f45 ${W}|L:camo/Classique@.6;N:bround uni 2;U:fin 2;T:mesh
2010|Utah, canyon|2018|Nike|b|#f7a21b #e35205 #a6192e ${B}|L:forme/Dégradé multicolore~c0123;N:bv uni 3;U:fin 3;T:mesh
2010|Nouvelle-Zélande rugby 2015, inspiration|2015|Adidas|r|${B} #24282d ${W}|L:chevron/Répétés fins@.6;N:mao uni 2;E:b3 2
2010|France rugby 2018, inspiration|2018|Le Coq Sportif|r|#14346b ${W} ${R}|L:degrade/Du bas@.25;N:maoV bord 0 2;U:tricolore 2 1 0
2010|Toulon rugby, muguet|2014||r|${R} ${B} ${W}|L:hoops/Espacés;N:mao uni 1;F:courbe 1 .03
2010|Harlequins, inspiration|2012|Kukri|r|#7a2a48 #6fb5e0 #a8a29a #4d2a1a|L:quart/Arlequin 4 couleurs;N:mao uni 3;S:alt
2010|Clermont 2010, inspiration|2010||r|#ffd100 #1c3f94 ${W}|N:mao uni 1;S:uni 1;U:simple 0;T:lisse
2010|Leicester 2016, inspiration|2016|Puma|f|#1b4aa3 ${Z} ${W}|L:rayV/Fines espacées@.35;N:rondfin uni 1;U:fin 1
2010|Paris 2013, inspiration|2013|Nike|f|#14224a ${R} ${W}|L:centre/Lisérée;N:mao uni 0;U:fin 1
2010|Islande 2016, inspiration|2016|Erreà|f|#1f55b5 ${W} ${R}|L:decentre/Côté cœur;N:rondfin uni 1;U:bicolore 2 1
2010|Pérou 2018, inspiration|2018|Umbro|f|${W} ${R} ${B}|L:echarpe/Inversée;N:vfin uni 1;U:fin 1
2010|Portugal 2016, inspiration|2016|Nike|f|#c1121f #a30d1c #0a7a45|S:uni 1;N:rondfin uni 2;U:fin 2
2010|Monaco 2017, diagonale|2017|Nike|f|${W} #d5152c ${Z}|L:forme/Triangle rectangle~mo;N:rondfin uni 1;U:fin 2
2010|Sassuolo 2017, inspiration|2017|Kappa|f|#0a9a4a ${B} ${W}|L:rayV/Classiques;N:mao uni 1;U:simple 1
2010|Palerme 2013, inspiration|2013|Puma|f|#f4a6c0 ${B} ${W}|N:polo uni 1;U:simple 1
2010|Athletic 2014, inspiration|2014|Nike|f|${W} #dc1a22 ${B}|L:rayV/Classiques;N:polo uni 2;U:simple 1
2010|Corée 2018, inspiration|2018|Nike|f|#d5202f ${B} ${W}|L:tis/Onde sonore@.12;N:rondfin uni 1;U:fin 1
2010|Japon rugby 2015, inspiration|2015|Canterbury|r|${W} #d5152c ${Z}|L:hoops/Larges;N:mao uni 1;U:fin 2;T:lisse
2010|Racing rugby 2016, inspiration|2016||r|#8fc9ee ${W} ${N}|L:hoops/Larges;N:mao uni 1;U:fin 2;T:lisse
2010|Castres 2013, inspiration|2013||r|#1c57b5 ${W} ${B}|N:polo uni 1;F:courbe 1 .035;U:fin 1;T:lisse
2010|Géorgie rugby 2015, inspiration|2015||r|#8f1230 ${W} ${B}|L:croix/Petites croix@.14;N:mao uni 1;U:fin 1;T:lisse
2010|Oklahoma City 2012, inspiration|2012|Adidas|b|#1f8fe0 #14284f #ef5b24 ${W}|N:bv tri 3 1 2;F:droit 1 .035 2;U:bicolore 1 2;T:mesh
2010|Toronto 2019, Nord|2019|Nike|b|${B} ${Z} ${W}|L:chevInv/Montagne;N:bround uni 1;U:simple 1;T:mesh
2010|Minnesota 2019, pluie violette|2019|Nike|b|#5a2d91 #8a4fd0 ${W} ${B}|L:vitesse/Pluie@.6;N:bv uni 3;U:simple 3;T:mesh
2010|Miami vice 2018, blanc|2018|Nike|b|${W} #f45fb0 #41b6e6 ${B}|N:bround bicolore 1 2;F:droit 1 .03 2;U:bicolore 1 2;T:mesh
2010|Denver 2019, arc-en-ciel|2019|Nike|b|${B} #f2a900 #d5152c #1c4fa0|L:nba/Denver, aux couleurs du kit;N:bround uni 1;U:simple 1;T:mesh
2020|Arsenal 27-28, domicile|2027|Adidas|f|#dc1f2e ${W} ${N}|S:uni 1;N:v bord 1 2;E:b3 0;F:droit 1 .012;U:bicolore 0 2
2020|Manchester United 27-28, domicile|2027|Adidas|f|#c8102e ${W} ${B}|N:rondfin bord 0 2;S:uni 0 raglan;P:1;E:b3 1;F:droit 1 .01;U:fin 1;L:diag/Micro@.12
2020|Argentine 2022, inspiration|2022|Adidas|f|${W} #79b9e6 ${B}|L:rayV/Larges;N:rond uni 2;E:b3 2;Q:2 0
2020|France 2022, inspiration|2022|Nike|f|#1b2440 #23335f ${Z}|L:trame/Du bas@.5;N:polo uni 0;U:fin 2
2020|France 2024, coq géant|2024|Nike|f|#2456c8 ${W} ${R}|N:polo tri 0 2;U:tricolore 2 1 0
2020|Pays-Bas 2020, lion ligné|2020|Nike|f|#f36c21 #d9551a ${B}|L:topo/Courbes serrées@.6;N:rondfin uni 2;U:fin 2
2020|Allemagne 2024, rose et violet|2024|Adidas|f|#f062b0 #6a35b5 #ff9ad0|L:degrade/Du bas,trame2/Diagonales de points@.35;N:rond uni 1;E:b3 1
2020|Allemagne 2024, inspiration|2024|Adidas|f|${W} ${B} ${R} ${Y}|L:forme/Empiècement en V~deg;N:v uni 1;E:b3 1
2020|Japon 2022, origami|2022|Adidas|f|#1a3fa8 #3d6fe0 ${W} ${R}|L:triangles/Facettes@.55;N:rondfin uni 2;E:b3 2
2020|Japon 2020, ukiyo-e|2020|Adidas|f|#2f5a9e #17305f ${W} ${R}|L:onde/Grande vague@.55;N:rondfin uni 3;E:b3 2
2020|Mexique 2022, serpent à plumes|2022|Adidas|f|#f3ead6 #8e1f3a ${G}|L:culture/Frise aztèque@.55;N:rondfin uni 1;E:b3 1
2020|Ukraine 2020, contour|2020|Joma|f|#ffd100 #f3bd00 #1c57b5|L:forme/Bande horizontale~soft;N:v uni 2;U:fin 2
2020|Milan 2020, inspiration|2020|Puma|f|${R} ${B} ${W}|L:rayV/Larges;N:rondfin uni 1;U:fin 1
2020|Inter 2021, serpent|2021|Nike|f|#1668c1 ${B} ${W}|L:clubs/Milan, serpent 2010@.75;N:polo uni 1
2020|Inter 2020, zigzag|2020|Nike|f|${B} #1668c1 ${W}|L:clubs/Milan, zigzag 2021;N:rondfin uni 2
2020|Barcelone 2020, damier|2019|Nike|f|#1d3f8f #a3142f ${Y}|L:clubs/Catalogne, damier 2020;N:rondfin uni 2
2020|Rome 2021, louve éclair|2020|Nike|f|#8e1f2f #f0a81c ${W}|L:clubs/Rome, éclair 2020;N:rondfin uni 1
2020|Juventus 2021, coup de pinceau|2020|Adidas|f|${W} ${B} ${Z}|L:clubs/Turin, pinceau 2021;N:rondfin uni 1;E:b3 2
2020|Venise 2022, or et nuit|2021|Kappa|f|${B} ${Z} #0f5c3a ${O}|L:etoiles/Semis régulier;N:polo bord 0 1;U:lisere 1 2
2020|Naples 2023, inspiration|2022||f|#1a9fdc ${W} ${N}|L:marbre/Fumée@.3;N:rondfin uni 1;U:fin 1
2020|Marseille 2023, mosaïque|2022|Puma|f|${W} #2faee0 ${Z}|L:ciment/Lisbonne@.14;N:polo bord 0 1;U:fin 2
2020|Lens 2023, inspiration|2022|Puma|f|#e8112d ${Y} ${B}|L:rayV/Classiques;N:polo uni 2;U:fin 2
2020|Ajax, trois petits oiseaux|2021|Adidas|f|${B} ${R} ${Y} ${G}|N:rondfin bicolore 1 2;E:b3 3;U:tricolore 1 2 3
2020|Real Madrid 2024, inspiration|2024|Adidas|f|${W} ${B} #e6e8ea|L:tis/Pied-de-poule@.5~c2;N:rond uni 1;E:b3 1;U:fin 1
2020|Benfica, éclats|2023|Adidas|f|#d4152c #a30f20 ${W}|L:geo90/Éclats triangulaires@.7;N:polo uni 2;E:b3 2
2020|Dortmund 2021, anniversaire|2021|Puma|f|#fde100 ${B} ${W}|L:marq/Double losange, petit@.25;N:rondfin uni 1;S:uni 1;U:non
2020|Los Angeles, inspiration ville|2021|Nike|b|#1b2a52 #6fc3e0 ${W}|L:trame/Du bas@.6;N:bround bicolore 1 2;U:bicolore 1 2;T:mesh
2020|San Antonio, fiesta|2020|Nike|b|${B} #ff5fa2 #20c3c6 #f7941d|L:nba/San Antonio, fiesta;N:bv uni 1;U:tricolore 1 2 3;T:mesh
2020|Atlanta, pêche|2020|Nike|b|#ff9f7a ${W} ${B}|N:bround bicolore 2 1;U:bicolore 2 1;F:droit 2 .02 1;T:mesh
2020|France 2024, basket|2024|Jordan|b|#1b2b57 ${W} ${R}|L:trame/Des côtés@.4;N:bvins bord 0 2 1;U:lisere 1 2;T:mesh
2020|France rugby 2023, inspiration|2023|Le Coq Sportif|r|#14346b #1d4a92 ${R} ${W}|L:arcs/Fines écailles@.3;N:maoV uni 0;U:tricolore 2 3 0
2020|Afrique du Sud rugby 2023, inspiration|2023|Nike|r|#0b5c3b #0e7049 #f7c531|L:diag/Fines@.6;N:mao uni 2;U:fin 2
2020|Irlande rugby 2023, inspiration|2023|Canterbury|r|#0a7a4b #08613b ${W}|L:rugb/Entrelacs celtiques@.6;N:mao uni 2;U:fin 2
2020|Samoa rugby, tatouage|2023|Macron|r|#1c4fa0 ${W} ${R}|L:rugb/Samoa, tatouage@.5;N:mao uni 1;U:fin 2
2020|Fidji rugby 2023, inspiration|2023|Nike|r|${W} ${B} #5fb3e0|L:rugb/Fidji, tapa@.22;N:mao uni 1;U:fin 1
2020|Toulouse rugby 2024, inspiration|2024|Nike|r|${B} ${R} ${W}|L:forme/Bande horizontale;N:mao uni 1;U:fin 1
2020|Maroc 2022, inspiration|2022|Puma|f|#c1121f #0a7a45 ${W}|L:forme/Bande horizontale;N:rondfin uni 1;U:bicolore 1 2
2020|Croatie 2022, grands carreaux|2022|Nike|f|${W} ${R} ${BL}|L:damier/Géants;N:rondfin uni 2;U:fin 2
2020|Brésil 2022, léopard|2022|Nike|f|#ffdc02 #e9c400 #00984a #1c4fa0|L:anim/Léopard@.8~t1;N:polo uni 2;U:bicolore 2 3
2020|Sénégal 2022, inspiration|2022|Puma|f|${W} #0a8a4a ${Y} ${R}|L:chevron/Tricolore;N:rondfin uni 1;U:fin 1
2020|Cameroun 2022, inspiration|2022||f|#0b7d3e #0a6a35 ${R} ${Y}|L:tribal/Volutes@.5;N:rondfin uni 2;U:bicolore 2 3
2020|Miami 2023, rose|2023|Adidas|f|#f7b5cd ${B} ${W}|N:rondfin uni 1;E:b3 1;U:fin 1
2020|Newcastle 2023, inspiration|2023|Castore|f|${B} ${W} #1f6cc0|L:rayV/Larges;N:rond uni 0;U:fin 1
2020|Toulouse 2023, violet|2023|Craft|f|#5b2a86 ${W} ${Z}|L:croix/Petites croix@.12;N:rondfin uni 1;U:fin 1
2020|Leverkusen 2024, inspiration|2024|Castore|f|${R} ${B} ${Y}|L:griffes/Verticales;N:rond uni 1;U:fin 1
2020|Gérone 2024, inspiration|2024|Puma|f|${W} #d5152c ${Y}|L:rayV/Larges;N:rondfin uni 1;U:fin 1
2020|Jamaïque 2023, inspiration|2023|Adidas|f|#ffd100 #0b8a45 ${B}|L:zigzag/Zigzag@.25;N:retro uni 2;E:b3 1;U:bicolore 1 2
2020|Venise 2023, inspiration|2023|Kappa|f|${B} #e8662c #0a7a45 ${Z}|L:bandes3/Haut de poitrine;N:polo uni 3;U:tricolore 1 3 2
2020|La Rochelle 2022, inspiration|2022||r|#ffd100 ${B} ${W}|L:rayV/Larges;N:mao uni 1;U:fin 1;T:lisse
2020|Bordeaux-Bègles 2024, inspiration|2024||r|#6b1631 ${W} ${N}|L:hoopsF/Du bas vers le haut@.5;N:mao uni 1;U:fin 1;T:lisse
2020|Galles rugby 2023, inspiration|2023|Macron|r|#d0112b #a80d22 ${W} #0a7a45|L:rugb/Entrelacs celtiques@.35;N:mao uni 2;U:bicolore 2 3;T:lisse
2020|Écosse rugby 2023, inspiration|2023|Macron|r|#14284f #21407a ${W}|L:tartan/Fenêtre@.6;N:mao uni 2;U:fin 2;T:lisse
2020|Italie rugby 2023, inspiration|2023|Macron|r|#1a72c4 #1560ab ${W}|L:geo90/Fragments@.6~t1;N:mao uni 2;U:fin 2;T:lisse
2020|Argentine rugby 2023, inspiration|2023|Nike|r|#8fc9ee ${W} ${N}|L:hoops/Larges;N:mao uni 2;U:fin 2;T:lisse
2020|Chili rugby 2023, inspiration|2023||r|#c8102e ${W} #1c3f94|L:rugb/Maori, koru@.1;N:mao uni 1;F:courbe 2 .03 1;U:fin 1;T:lisse
2020|Phoenix 2021, la vallée|2021|Nike|b|${B} #f2a900 #e5402a #5a2d91|L:forme/Dégradé multicolore,pixel/Du bas~k0;N:bround uni 1;U:simple 2;T:mesh
2020|Charlotte 2021, menthe|2021|Nike|b|#9fe0d0 #1d1160 ${Z}|L:pins/Fines 5 cm@.6;N:bround bicolore 1 2;U:bicolore 1 2;T:mesh
2020|Milwaukee 2021, bleu lac|2021|Nike|b|#1f5fb8 #59b4e6 #a9dcf2 ${W}|L:vague/Trois tons;N:bround uni 3;U:simple 3;T:mesh
2020|États-Unis 2024, basket|2024|Nike|b|${W} #14284f ${R}|L:etoiles/Semis régulier@.08;N:bround bicolore 1 2;F:droit 1 .04 2;U:bicolore 1 2;T:mesh
2020|Serbie 2024, basket|2024|Peak|b|#c8102e #14284f ${W}|N:bv bicolore 1 2;F:courbe 1 .04 2;U:bicolore 1 2;T:mesh
2020|Monaco basket 2024, inspiration|2024||b|${R} ${W} ${B}|L:forme/Triangle rectangle~mo;N:bv uni 2;U:simple 2;T:mesh`;
const col=v=>v==null?undefined:/^#/.test(v)?v:+v;
const VAR={h4:{c:[0,1,2,3,1],a:-90},t1:{c:[0,1,1,1]},k0:{c:[0,0,0,0]},mo:{p:{w:.8,h:.94}},ga:{c:[0,1,2,1]},w1:{c:[0,1,2,3]},c1231:{c:[0,1,2,1]},c0123:{p:{cols:[0,1,2]}},c2:{c:[0,2,1,3]},deg:{c:[0,2,3,1],p:{b:.02}},soft:{c:[0,1,2,3]}};
const defs={v:'v',polo:'polo'};
export const MODELES=D.trim().split('\n').map(l=>{const[dec,n,y,br,s,c,o='']=l.split('|');const O={};for(const kv of o.split(';')){const i=kv.indexOf(':');if(i>0)O[kv.slice(0,i)]=kv.slice(i+1)}
 const[t='rond',style='uni',c1='1',c2='2',c3]=(O.N||'').split(' '),q={};q.collar={type:t,style:style=='tri'?'bicolore':style,c1:col(c1),c2:col(c2)};if(c3!=null)q.collar.c3=col(c3);
 if(O.S){const[m,a,cut='']=O.S.split(' ');q.sleeves={mode:m,c:col(a)??1,cut}}if(O.P)q.piping={on:true,c:col(O.P)};
 const tr=v=>{const[t,a,b,c]=v.split(' ');return{type:t,c1:col(a)??1,c2:col(b)??2,c3:col(c)??3}};q.cuffs=tr(O.U||'fin 1');if(O.H)q.hem=tr(O.H);
 if(O.E){const[t,a,b]=O.E.split(' ');q.shoulders={type:t,c:col(a)??1,c2:col(b)??2}}if(O.F){const[t,a,w,e]=O.F.split(' ');q.sides={type:t,c:col(a)??1,w:+(w||.035),edge:e!=null,c2:col(e)??2}}
 if(O.G)q.garment=O.G;if(O.T)q.fabric=O.T;if(O.Q){const[a,b]=O.Q.split(' ');q.shorts={c:+a,c2:+(b??1)}}if(O.K){const[a,b,t]=O.K.split(' ');q.socks={c:+a,c2:+b,type:t}}
 const L=(O.L||'').replace('forme/Bande quatre horizontale','forme/Bande quatre couleurs~h4').split(/,(?=[a-z0-9]+\/)/i).filter(Boolean).map(x=>{const[a,v]=x.split('~'),[id,op]=a.split('@');return{id,...(op?{o:+op}:{}),...(VAR[v]||{})}});
 return{n,y:+y,dec:Math.floor(y/10)*10,b:br,s,c:c.split(' '),o:q,L,mc:!!O.M,bu:O.B=='uni'}});
