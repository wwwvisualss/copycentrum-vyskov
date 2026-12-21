"""Ceník podle KL_kopicentrum_CENIK.pdf (verze z 3. 3. 2025). Ceny v Kč.
Skupina: (nadpis, [(tabulka, poznámka, [sloupce], [[řádek, cena, …]])])"""
CENIK=[
('Kopírování a tisk',[
 ('Černobílé kopírování','Množstevní slevy z jednoho originálu.',['1–99 ks','100–999 ks','nad 1000 ks'],[
  ['A4 jednostranně','4','3','2'],['A4 oboustranně','8','6','4'],['A3 jednostranně','8','6','4'],['A3 oboustranně','16','12','8']]),
 ('Barevné kopírování','Množstevní slevy bez ohledu na počet originálů. Fotografie A4 za 30 Kč, A3 za 60 Kč.',['1–19 ks','20–49 ks','50–99 ks','nad 100 ks'],[
  ['A4 jednostranně','20','16','13','10'],['A4 oboustranně','40','32','26','18'],['A3 jednostranně','40','32','26','18'],['A3 oboustranně','80','64','52','36']]),
 ('Velkoformát černobíle','',['Cena'],[
  ['Kopie šířky A0, 1 cm délky','1'],['Kopie šířky A2, 1 cm délky','0,86'],['Fotografie A2','70'],['Fotografie A1','100'],['Fotografie A0','200']]),
 ('Velkoformát barevně','Cena podle pokrytí barvou. Papír 180 g: A2 + 20 Kč, A1 + 40 Kč.',['do 20 %','do 50 %','nad 50 %'],[
  ['A2 jednostranně','60','110','200'],['A1 jednostranně','100','220','400'],['A0 jednostranně','200','440','800']]),
 ('Skenování','Velké formáty A2, A1 a A0 za stejnou cenu jako kopírování.',['černobíle','barevně'],[
  ['A4','4','8'],['A3','8','16']]),
 ('Vizitky','Cena za kus.',['50–99 ks','100–499 ks','nad 500 ks'],[
  ['Černobílé, bílý papír','3','2','1,50'],['Černobílé, bílý papír, lamino','6','4,50','4,20'],
  ['Černobílé, speciální papír','4','3','2'],['Černobílé, speciální papír, lamino','6,50','5,50','4'],
  ['Barevné, bílý papír','5','4','3'],['Barevné, lamino','7','6','5']]),
]),
('Vazby a laminování',[
 ('Kroužková vazba A4','Formát A3 s příplatkem 10 Kč, jen ve standardním provedení.',['plast 1–20 ks','kov 1–20 ks','plast 21–100 ks','kov 21–100 ks'],[
  ['do 20 listů','40','60','25','45'],['do 40 listů','45','65','30','50'],['do 55 listů','55','75','40','60'],['do 80 listů','75','95','60','80'],
  ['do 100 listů','85','105','70','90'],['do 120 listů','95','115','80','100'],['do 150 listů','105','125','90','110'],['do 180 listů','125','145','110','130'],
  ['do 200 listů','135','155','120','140'],['nad 200 listů','150','170','135','155']]),
 ('Laminování','Lesklá fólie.',['1–20 ks','21–50 ks','50–100 ks','nad 100 ks'],[
  ['59 × 83 mm','5','4,50','4','3,50'],['60 × 95 mm','6','5,50','5','4,50'],['80 × 110 mm','10','8','7','6'],
  ['A6 (115 × 158 mm)','13','11','10','9'],['A5 (154 × 216 mm)','20','18','15','13'],['A4 (220 × 307 mm)','32','27','23','19'],['A3 (307 × 429 mm)','47','40','35','30']]),
 ('Knižní desky a další vazby','',['Cena'],[
  ['Knižní desky A4','200'],['Potisk desek, 1 řádek','100'],['Termovazba A4','80'],['Nasunovací vazba, složka a lišta (3–60 listů)','65'],['Samotná lišta','25']]),
]),
('Kalendáře',[
 ('Stolní kalendáře','',['1–4 ks','5 ks a více'],[
  ['A5 jednoměsíční, barevný','320','250'],['A5 jednoměsíční, černobílý','250','200'],['Čtrnáctidenní, barevný','600','500'],['Čtrnáctidenní, černobílý','400','350']]),
 ('Závěsné kalendáře','',['1–4 ks','5 ks a více'],[
  ['A4 jednoměsíční, barevný','350','300'],['A4 jednoměsíční, černobílý','250','200'],['A4 dvouměsíční, barevný','300','250'],['A4 dvouměsíční, černobílý','200','150'],
  ['A3 jednoměsíční, barevný','470','400'],['A3 jednoměsíční, černobílý','300','250'],['A3 dvouměsíční, barevný','350','300'],['A3 dvouměsíční, černobílý','250','200'],['A3 podlouhlý, barevný','350','300']]),
]),
]
