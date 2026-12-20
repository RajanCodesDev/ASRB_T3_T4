# -*- coding: utf-8 -*-
"""Render original study notes (08_STUDY_MATERIAL) from content_gk.py and content_tech.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import REPO, RESEARCH_DATE_LONG
from content_gk import GK_MD, ENGLISH_MD, QUANT_MD, AGRI_MD
from content_tech import TECH_INTRO, TECH_GROUPS

SM = os.path.join(REPO, '08_STUDY_MATERIAL')
STAMP = 'Original/AI-assisted revision notes prepared for this repository | Mapped to the official syllabus OM dated 28.09.2026 | Status as on ' + RESEARCH_DATE_LONG + ' | NOT official ICAR/ASRB material'

def out(md, md_rel, pdf_rel, title):
    render_md(md, os.path.join(SM, pdf_rel), os.path.join(SM, md_rel), title=title, subtitle=STAMP)

# ---- common preliminary notes
out(GK_MD, 'General_Knowledge/General_Knowledge_Notes.md', 'General_Knowledge/General_Knowledge_Notes.pdf',
    'General Knowledge - Notes and Revision Sheet (Preliminary Paper-I, Section 1)')
out(ENGLISH_MD, 'General_English/General_English_Notes.md', 'General_English/General_English_Notes.pdf',
    'General English - Notes, Grammar Rules and Practice Framework (Preliminary Paper-I, Section 2)')
out(QUANT_MD, 'Quantitative_Aptitude/Quantitative_Aptitude_Notes_And_Formulas.md', 'Quantitative_Aptitude/Quantitative_Aptitude_Notes_And_Formulas.pdf',
    'Quantitative Aptitude - Notes and Formula Sheet (Preliminary Paper-I, Section 3)')
out(AGRI_MD, 'General_Agriculture/General_Agriculture_Notes.md', 'General_Agriculture/General_Agriculture_Notes.pdf',
    'General Agriculture - Notes and Revision Sheet (Preliminary Paper-I, Section 4)')

# ---- technical notes: full compendium + per group
GROUP_NAMES = {
    'A': 'Agriculture', 'B': 'Animal_Science', 'C': 'Fisheries_Science', 'D': 'Social_Science_Home_Science',
    'E': 'Civil_Engineering', 'F': 'Agricultural_Engineering', 'G': 'Electrical_Engineering',
    'H': 'Electronics_Instrumentation_Engineering', 'I': 'Library_Information_Science', 'J': 'Information_Technology',
}
T3_GROUPS = list('ABCDEFGHIJ')
T4_GROUPS = ['A', 'B', 'C', 'D', 'J']

def compendium(groups, post):
    parts = [TECH_INTRO.strip()]
    for g in groups:
        parts.append('\n\n---\n\n' + TECH_GROUPS[g].strip())
    head = ('\n\n> **%s applicability:** ' % post)
    if post == 'T-3':
        head += 'all ten functional groups A-J carry T-3 vacancies (1,254 posts in total). Prepare the group you selected in the application form.'
    else:
        head += 'T-4 vacancies exist only in groups A (73), B (9), C (7), D (2) and J (48) = 139 posts. Groups E, F, G, H and I are T-3 only and are NOT reproduced here (see 08_STUDY_MATERIAL/T3_Technical for those).'
    parts.insert(0, '# ' + ('T-3' if post == 'T-3' else 'T-4') + ' Mains Technical Notes - ' + ('All Ten Functional Groups (A-J)' if post == 'T-3' else 'Applicable Functional Groups (A, B, C, D, J)'))
    return parts[0] + head + '\n' + '\n'.join(parts[1:])

folder = {True: 'T3_Technical', False: 'T4_Technical'}
for post, groups in (('T-3', T3_GROUPS), ('T-4', T4_GROUPS)):
    f = folder[post == 'T-3']
    md = compendium(groups, post)
    tag = 'T3' if post == 'T-3' else 'T4'
    out(md, '%s/%s_Mains_Technical_Notes_Compendium.md' % (f, tag), '%s/%s_Mains_Technical_Notes_Compendium.pdf' % (f, tag),
        '%s Mains Technical Notes - Compendium' % post)
    for g in groups:
        gmd = '# %s Mains Technical Notes - Functional Group %s (%s)\n\n> **Provenance:** Original/AI-assisted revision notes mapped to the official syllabus (Annexure-II, Paper-II). NOT official material. Verify depth against standard textbooks.\n' % (post, g, GROUP_NAMES[g].replace('_', ' ')) + '\n' + TECH_GROUPS[g].strip() + '\n'
        out(gmd, '%s/Group_%s_%s_Technical_Notes.md' % (f, g, GROUP_NAMES[g]), '%s/Group_%s_%s_Technical_Notes.pdf' % (f, g, GROUP_NAMES[g]),
            '%s Mains Technical Notes - Group %s (%s)' % (post, g, GROUP_NAMES[g].replace('_', ' ')))

# ---- revision notes
FORMULA_MD = r'''# Formula Sheet - Quantitative Aptitude and General Agriculture Numericals

> **Provenance:** Original/AI-assisted revision sheet prepared for this repository. NOT official material. Verify every formula against a standard textbook while practising.

## 1. Number system
- Sum of first n natural numbers = n(n+1)/2; squares = n(n+1)(2n+1)/6; cubes = [n(n+1)/2]^2.
- HCF x LCM = product of two numbers. Divisibility: 3/9 -> digit sum; 4 -> last two digits; 8 -> last three; 11 -> alternating digit sum.
- Number of factors of N = (a+1)(b+1)... for N = p^a q^b ...; number of ways to express N as product of two factors = (total factors)/2 (round up if odd).

## 2. Percentage, profit and loss, discount
- x% of y = xy/100. Percentage change = (change/original) x 100. Successive changes a%, b%: net = a + b + ab/100.
- Profit% = (SP - CP)/CP x 100. SP = CP(1 + r/100). Discount = MP - SP; Discount% = Discount/MP x 100.
- SP after successive discounts d1, d2: MP(1 - d1/100)(1 - d2/100).
- Marked price for profit r% after discount d%: MP = CP(1 + r/100)/(1 - d/100).

## 3. Ratio, proportion, mixture, partnership
- If a:b = x:y then a/c = bx/cy etc. Fourth proportional to a,b,c is bc/a; mean proportional to a,b is sqrt(ab).
- Alligation: cheaper:costlier quantity ratio = (mean - cheaper):(costlier - mean).
- Partnership profit share = capital x time.
- Duplicate ratio of a:b = a^2:b^2; sub-duplicate = sqrt(a):sqrt(b).

## 4. Simple and compound interest
- SI = PRT/100; A = P(1 + RT/100). CI: A = P(1 + R/100)^T; CI = A - P.
- Half-yearly: A = P(1 + R/200)^(2T); quarterly: P(1 + R/400)^(4T).
- Difference CI - SI for 2 years = P(R/100)^2; for 3 years = P(R/100)^2 (3 + R/100).
- Rule of 72: doubling time approx 72/rate.

## 5. Time, speed, distance
- Distance = speed x time; 1 km/h = 5/18 m/s; 1 m/s = 18/5 km/h.
- Average speed (equal distances) = 2xy/(x+y); (equal times) = (x+y)/2.
- Train crossing a pole: time = length/speed; crossing a platform/bridge: (length + platform)/relative speed; opposite directions add speeds, same direction subtract.
- Boats: downstream = b + s, upstream = b - s; speed in still water = (d + u)/2; stream speed = (d - u)/2.

## 6. Time and work; pipes
- Work rate = 1/days. If A takes a days and B b days: together ab/(a+b) days.
- Work equivalence: M1 D1 H1 / W1 = M2 D2 H2 / W2.
- Pipes: filling rates add, emptying rate subtracts; net time = 1/(sum of rates).

## 7. Mensuration
- Triangle: area = 1/2 x base x height; Heron = sqrt(s(s-a)(s-b)(s-c)); equilateral area = (sqrt3/4)a^2.
- Circle: area = pi r^2; circumference = 2 pi r; sector area = (theta/360) pi r^2; arc = (theta/360) 2 pi r.
- Rectangle: area = lb, perimeter = 2(l+b); square: area = a^2, diagonal = a sqrt2.
- Cuboid: volume = lbh, surface = 2(lb+bh+hl), diagonal = sqrt(l^2+b^2+h^2). Cube: volume = a^3, surface = 6a^2.
- Cylinder: volume = pi r^2 h, curved surface = 2 pi r h, total = 2 pi r(r+h).
- Cone: volume = (1/3) pi r^2 h; curved surface = pi r l, l = sqrt(r^2+h^2); total = pi r(l+r).
- Sphere: volume = (4/3) pi r^3, surface = 4 pi r^2. Hemisphere: volume = (2/3) pi r^3, total surface = 3 pi r^2.
- Prism/pyramid: prism volume = base area x height; pyramid volume = (1/3) x base area x height.

## 8. Trigonometry
- sin^2 + cos^2 = 1; 1 + tan^2 = sec^2; 1 + cot^2 = cosec^2.
- Standard values: sin 0/30/45/60/90 = 0, 1/2, 1/sqrt2, sqrt3/2, 1; cos is the reverse; tan 0/30/45/60/90 = 0, 1/sqrt3, 1, sqrt3, undefined.
- Angle of elevation/depression: tan(theta) = height / horizontal distance.

## 9. Statistics and data interpretation
- Mean = sum x / n. Median = middle value (or average of two middle values). Mode = most frequent.
- For grouped data: mean = sum f x / sum f; median = L + [(N/2 - cf)/f] x h; mode = L + [(f1 - f0)/(2f1 - f0 - f2)] x h.
- Range = max - min; variance = sum (x - mean)^2 / n (population); SD = sqrt(variance); CV = (SD/mean) x 100.
- Pie chart: angle = (value/total) x 360 degrees.

## 10. Agriculture numericals worth memorising
- Plant population per ha = 10000 / (row spacing m x plant spacing m). Example: 45 x 15 cm -> 10000 / 0.0675 = 1,48,148 plants/ha.
- Seed rate (kg/ha) = (plant population x test weight g) / (1000 x germination fraction x purity fraction). Re-derive rather than memorise.
- Fertiliser dose: nutrient kg/ha x 100 / nutrient % in fertiliser. Urea = 46% N, DAP = 18% N + 46% P2O5, MOP = 60% K2O, SSP = 16% P2O5 (+ 11% S), gypsum = 18% S approx.
- C:N ratio: soil ~10:1, FYM ~20-30:1, cereal straw ~80-100:1, legume residue ~20-30:1, green manure (dhaincha) ~15-20:1.
- Irrigation: IW/CPE ratio = depth of irrigation water (cm) / cumulative pan evaporation (cm); 0.8-1.0 for many crops; 4-6 cm per irrigation is common.
- Water requirement: total water (mm) = ET (mm/day) x days; 1 mm over 1 ha = 10,000 litres = 10 m^3.
- 1 hectare = 10,000 m^2 = 2.471 acres; 1 quintal = 100 kg; 1 tonne = 10 quintals; 1 acre = 0.4047 ha.
- Germination % = (germinated seeds / total seeds sown) x 100; purity % = (pure seed weight / sample weight) x 100; seed viability by tetrazolium test (TZ).
- Harvest index = economic yield / biological yield. Land equivalent ratio (LER) for intercropping = sum of relative yields (LER > 1 advantage).
- Cropping intensity = (net cropped area / gross cropped area) x 100... note: CI% = (gross cropped area / net sown area) x 100.
- Heritability (broad sense) H^2 = Vg/Vp; genetic advance = i x H^2 x sigma_p (or sigma_a).
'''
out(FORMULA_MD, 'Revision_Notes/Formula_Sheet_Quant_Aptitude_And_Agriculture.md', 'Revision_Notes/Formula_Sheet_Quant_Aptitude_And_Agriculture.pdf',
    'Formula Sheet - Quantitative Aptitude and Agriculture Numericals')

ONELINER_MD = r'''# Rapid Revision - 150 High-Yield One-Liners

> **Provenance:** Original/AI-assisted revision list prepared for this repository. NOT official material. Read one section per day in the last week and tick the ones you cannot recall.

## Polity and Constitution
1. Constitution adopted 26 November 1949; came into force 26 January 1950.
2. Fundamental Rights: Part III (Articles 12-35); Fundamental Duties: Part IVA (Article 51A, added by 42nd Amendment, 1976).
3. Directive Principles: Part IV (Articles 36-51).
4. President is elected by an electoral college (Art. 54); impeachment under Art. 61.
5. Rajya Sabha maximum strength 250 (238 elected + 12 nominated); Lok Sabha 552 (530 states + 20 UTs + 2 Anglo-Indian, the last provision lapsed in 2020).
6. Money Bill: Article 110; introduced only in Lok Sabha.
7. President's rule: Article 356; Financial Emergency: Article 360; National Emergency: Article 352.
8. 73rd Amendment (1992): Panchayati Raj; 74th: Urban local bodies.
9. GST: 101st Constitutional Amendment Act, 2016.
10. Election Commission: Article 324; UPSC: Article 315; CAG: Article 148; Finance Commission: Article 280.

## History
11. Indus Valley: Harappa, Mohenjo-daro, Dholavira, Lothal (dockyard), Kalibangan, Rakhigarhi.
12. Megasthenes was ambassador in Chandragupta Maurya's court; Kautilya wrote Arthashastra.
13. Ashoka's inscriptions: Brahmi, Kharoshthi, Aramaic, Greek; Sarnath pillar = national emblem.
14. Gupta age: Aryabhata (zero/place value, pi), Kalidasa, Nalanda (Kumaragupta I).
15. Delhi Sultanate: Slave (1206-1290), Khilji, Tughlaq, Sayyid, Lodi; first battle of Panipat 1526.
16. Mughal emperors: Babur, Humayun, Akbar, Jahangir, Shah Jahan, Aurangzeb; Din-i-Ilahi (1582).
17. 1857 revolt: Mangal Pandey (Barrackpore, 29 March 1857), Rani Lakshmibai (Jhansi), Bahadur Shah Zafar.
18. INC founded 1885 (A.O. Hume, Bombay); Partition of Bengal 1905; Jallianwala Bagh 1919; Dandi March 1930; Quit India 1942.
19. Indian Independence Act passed by British Parliament July 1947; Independence 15 August 1947.
20. First Governor-General of independent India: Lord Mountbatten; first Indian Governor-General: C. Rajagopalachari.

## Geography
21. Tropic of Cancer passes through 8 states: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram.
22. Longest river in India: Ganga (about 2,525 km); largest river basin: Ganga; largest delta: Sundarbans.
23. Kangchenjunga (Sikkim) is the highest peak located in India; K2 lies in the Pakistan-administered part of Jammu & Kashmir.
24. Western Ghats: older than Himalaya; biodiversity hotspot; Nilgiri Biosphere Reserve (first, 1986).
25. Monsoon: south-west monsoon June-September (about 75% of rainfall); retreating monsoon October-December; Tamil Nadu gets most rain from NE monsoon.
26. Largest state by area: Rajasthan; by population (2011): Uttar Pradesh; smallest: Goa.
27. Black soil (regur): Deccan trap, cotton; alluvial soil: most extensive; laterite: heavy leaching, high rainfall.
28. Standard meridian of India: 82.5 degrees E (Mirzapur), IST = UTC + 5:30.
29. Chilika Lake (Odisha): largest brackish water lagoon; Wular: largest freshwater lake; Loktak: Manipur, has phumdis.
30. Deccan Plateau is bounded by Western and Eastern Ghats; Eastern Ghats are discontinuous and older.

## Environment and ecology
31. Biosphere reserves in India: 18 (Nilgiri first, 1986); 12 are in the UNESCO World Network.
32. Ramsar sites in India: 90+ (the number keeps increasing; check the current figure); the first two were Chilika and Keoladeo (1981).
33. Project Tiger: 1973; Wildlife Protection Act 1972; Environment Protection Act 1986; Biological Diversity Act 2002; Forest Conservation Act 1980.
34. Pollution: AQI categories good (0-50) to severe (401-500); PM2.5 and PM10 are respirable particulates.
35. Greenhouse gases by contribution: CO2 (fossil fuel), CH4 (enteric fermentation, paddy), N2O (fertiliser); GWP: CH4 = 28-34, N2O = 273-298 (AR6, 100 yr).
36. Ozone depletion: CFCs, halons; Montreal Protocol 1987; Kigali Amendment (HFCs) 2016.
37. UNFCCC 1992 (Rio); Kyoto Protocol 1997; Paris Agreement 2015 (limit well below 2 degrees C, pursue 1.5 degrees C); COP28 (2023) first Global Stocktake.
38. CBD 1992 (Rio); Cartagena Protocol 2000 (biosafety); Nagoya Protocol 2010 (access and benefit sharing).
39. CITES 1973 (Washington), appendices I-III; India joined 1976.
40. National Action Plan on Climate Change (NAPCC) 2008: eight national missions.

## Indian economy and agriculture policy
41. GDP: gross domestic product at market prices; GVA = GDP - taxes + subsidies.
42. Inflation: CPI (base 2012 = 100) and WPI (base 2011-12 = 100); RBI monetary policy committee has 6 members.
43. Repo rate: rate at which RBI lends to banks; reverse repo: banks park funds with RBI; CRR, SLR are reserve requirements.
44. MSP is recommended by CACP and announced by CCEA; PM-AASHA includes PMFBY, PDPS, PPSS.
45. PM-KISAN: Rs. 6,000 per year in three instalments of Rs. 2,000 to landholding farmer families.
46. PMFBY 2016: crop insurance, premium 2% (kharif food/oilseed), 1.5% (rabi), 5% (horticulture/commercial).
47. Kisan Credit Card: 1998-99; interest subvention; now extended to animal husbandry and fisheries.
48. NABARD: 1982, apex for rural credit; RRBs: 1975 (Narasimham Committee); cooperative banks under state acts.
49. e-NAM: 2016, online national agriculture market; FPOs promoted under 10,000 FPO scheme (2020).
50. Agriculture Census: every 5 years; average operational holding 1.08 ha (2015-16); marginal and small holdings about 86%.

## General science
51. SI units: kg, metre, second, ampere, kelvin, mole, candela.
52. Newton's laws: inertia (1st), F = ma (2nd), action-reaction (3rd).
53. Speed of light 3 x 10^8 m/s; sound 340 m/s in air; g = 9.8 m/s^2.
54. pH: <7 acidic, 7 neutral, >7 alkaline; pH of human blood 7.35-7.45; normal body temperature 37 degrees C.
55. Mitochondria: powerhouse; ribosome: protein synthesis; chloroplast: photosynthesis; lysosome: suicidal bag.
56. DNA double helix: Watson and Crick (1953); A-T, G-C base pairs; human chromosomes 46 (23 pairs).
57. Photosynthesis: light reaction in thylakoid, Calvin cycle in stroma; RuBisCO fixes CO2; C4 plants avoid photorespiration.
58. Vitamins: A (retinol, night blindness), B1 (thiamine, beriberi), B3 (niacin, pellagra), B12 (cobalamin, pernicious anaemia), C (ascorbic acid, scurvy), D (calciferol, rickets), E (tocopherol, antioxidant), K (phylloquinone, clotting).
59. Deficiency diseases: iodine -> goitre; iron -> anaemia; calcium -> rickets/osteoporosis; zinc -> dwarfism.
60. Blood groups: ABO (Landsteiner); Rh factor; universal donor O negative, universal recipient AB positive.

## Agriculture - crops and production
61. Rice: kharif (also rabi in some areas); India is the largest producer of milk, pulses and jute (and a leading producer of spices), and the second-largest producer of rice, wheat, sugarcane, groundnut and fruits & vegetables.
62. Wheat: rabi; Kritika/HD-3226 etc.; yellow rust (Puccinia striiformis); zinc deficiency.
63. Maize: highest genetic yield potential among cereals; C4; use as feed; fall armyworm (Spodoptera frugiperda) since 2018.
64. Sorghum (jowar), pearl millet (bajra), finger millet (ragi) and small millets are Nutri-cereals; 2023 was the International Year of Millets.
65. Pulses: chickpea (gram) - wilt, Ascochyta blight; pigeonpea - sterility mosaic, pod borer; mungbean - MYMV; lentil - rust.
66. Oilseeds: groundnut (kharif, Gujarat largest), mustard (rabi), soybean (kharif, Madhya Pradesh largest), sunflower, safflower, sesame, niger, castor (Gujarat), linseed.
67. Sugarcane: tropical/subtropical; sucrose %; red rot (Colletotrichum falcatum); ratoon; ethanol.
68. Cotton: Gossypium hirsutum (American), G. barbadense, G. arboreum, G. herbaceum; pink bollworm, whitefly; Bt cotton (Cry1Ac).
69. Jute: Corchorus capsularis/olitorius; golden fibre; West Bengal largest; retting.
70. Tea: Camellia sinensis; Assam, Darjeeling, Nilgiris; pruning; two leaves and a bud. Coffee: Arabica/Robusta; Karnataka largest.
71. Horticulture: India is second in fruits and vegetables; major fruits are mango, banana, citrus, apple and grape; major vegetables are potato (Uttar Pradesh is the largest producer), tomato, onion, cauliflower and cabbage.
72. Plantation and spice crops: coconut (Kerala largest), arecanut, rubber (Kerala), cocoa, cashew (Maharashtra), black pepper and cardamom (Kerala), turmeric and chilli (Andhra Pradesh/Telangana region).
73. Seed: notified varieties; seed Act 1966; Seed Rules 1968; minimum seed certification standards; truthfully labelled seed; breeder/foundation/certified seed.
74. Cropping systems: rice-wheat (IGP), rice-rice, maize-wheat, cotton-wheat, pearl millet-wheat; rice fallow pulses; cropping intensity.
75. Dryland: about 65-70% of cultivated area is rainfed; soil and water conservation; contingent planning; drought types (meteorological, agricultural, hydrological, socioeconomic).

## Soil science and fertilisers
76. 17 essential plant nutrients: C, H, O (from air/water); N, P, K, Ca, Mg, S (macronutrients from soil); Fe, Mn, Zn, Cu, B, Mo, Cl, Ni (micronutrients).
77. Liebig's law of the minimum; Shelford's law of tolerance; Mitscherlich equation.
78. CEC: measured in cmol(+)/kg; clay minerals: kaolinite (1:1, low CEC), montmorillonite (2:1 expanding), illite (2:1 non-expanding).
79. Soil pH: <5.5 strongly acidic (lime required), 6.5-7.5 neutral, >8.5 alkaline (gypsum for sodic soils with ESP > 15).
80. N losses: volatilisation (urea, high pH), denitrification (anaerobic), leaching (NO3-), ammonium fixation; nitrification: NH4+ -> NO2- (Nitrosomonas) -> NO3- (Nitrobacter).
81. P fixation: in acid soils by Fe/Al, in calcareous soils by Ca; available P extracted by Olsen (alkaline/neutral) or Bray (acid).
82. K in soil: available (exchangeable + water soluble), fixed, mineral; muriate of potash = KCl (60% K2O).
83. Sulphur sources: SSP, gypsum, elemental S; Zn: ZnSO4 (21-36% Zn); borax (11% B).
84. Biofertilisers: Rhizobium (legumes), Azotobacter (non-symbiotic, cereals), Azospirillum (grasses), BGA/Azolla (paddy), PSB (Bacillus, Pseudomonas), VAM (Glomus, P uptake), KMB.
85. Composting: aerobic (NADEP, Bangalore, Indore, Coimbatore), anaerobic (Bangalore); vermicompost (Eisenia foetida); C:N falls during composting.
86. Soil erosion: sheet, rill, gully, wind; universal soil loss equation A = R K L S C P; permissible limit 4-5 t/ha/yr.
87. Watershed: area 50-1000 ha; structures: contour bund, graded bund, bench terrace, check dam, percolation tank, farm pond.
88. Soil orders (USDA Soil Taxonomy): Entisols (recent), Inceptisols (weak horizons), Alfisols (clay enriched), Ultisols (acid, low base), Mollisols (grassland, high base), Vertisols (cracking clays), Aridisols (arid), Oxisols (highly weathered).
89. Soil health card: 2015; 12 parameters: N, P, K, S, Zn, Fe, Cu, Mn, B, pH, EC, OC.
90. INM: integrate chemical fertilisers, organic manures, biofertilisers, crop residues, green manures.

## Plant breeding, genetics and biotechnology
91. Mendel's laws: dominance, segregation, independent assortment; 1866; rediscovered 1900.
92. Test cross: cross with recessive parent; backcross: cross with recurrent parent; top cross: cross with a tester.
93. GCA and SCA; diallel and line x tester mating designs; heterosis = hybrid vigour; inbreeding depression.
94. CMS (A-line), maintainer (B-line), restorer (R-line); TGMS/PGMS for two-line hybrids (rice).
95. Law of homologous series (Vavilov); centres of origin: China, India (rice, mung, sugarcane, cotton), Indo-Malayan, Central Asia, Near East, Mediterranean, Abyssinian, South Mexican, South American, Chilean.
96. Gene pool: primary (same species, crosses easily), secondary (related species, some difficulty), tertiary (wide crosses).
97. Mutation: point (transition/transversion), frame-shift, deletion, duplication, inversion, translocation; mutagens: EMS, MNU, gamma rays, X-rays, colchicine (polyploidy).
98. Ploidy: haploid n, diploid 2n; autopolyploid (colchicine doubling), allopolyploid (triticale = wheat x rye, Raphanobrassica).
99. Molecular markers: RFLP (first), RAPD, AFLP, SSR (codominant, high polymorphism), SNP (most abundant); MAS; QTL; genomic selection.
100. PCR: denaturation 94-96 C, annealing 50-65 C, extension 72 C (Taq polymerase); steps x 30-40 cycles.
101. CRISPR-Cas9: guide RNA + Cas9 nuclease; genome editing. GM mustard DMH-11 received GEAC environmental-release approval in 2022.
102. Bt cotton: Cry1Ac (Bollgard I), Cry1Ac + Cry2Ab (Bollgard II); Bt brinjal (not released commercially in India).
103. Tissue culture: auxin promotes roots, cytokinin promotes shoots; anther culture -> haploids; meristem culture -> virus-free plants; somaclonal variation.
104. Transgenic events: Golden Rice (beta-carotene), Flavr Savr tomato (antisense PG), Bt cotton, HT mustard; RNAi (papaya ringspot virus resistance).
105. Biotechnology regulators: GEAC (environment release), RCGM (contained trials), IBSC; Cartagena Protocol; Biological Diversity Act 2002; NBA.

## Plant protection
106. Fungi: Alternaria (leaf spot), Puccinia (rust), Ustilago (smut), Erysiphe (powdery mildew), Peronospora (downy mildew), Fusarium (wilt), Rhizoctonia (sheath blight), Magnaporthe (rice blast), Bipolaris (brown spot), Colletotrichum (anthracnose/red rot).
107. Bacteria: Xanthomonas (BLB, citrus canker), Ralstonia (bacterial wilt), Pseudomonas (bacterial blight of chickpea); management: resistant varieties, seed treatment, copper, avoid wounds.
108. Viruses: mosaic (tobacco mosaic, sugarcane mosaic), leaf curl (bhendi, tomato - whitefly), tungro (rice - green leafhopper), yellow vein mosaic (okra), bunchy top (banana - aphid); management: vector control, resistant varieties, certified seed.
109. Nematodes: root-knot (Meloidogyne), cyst (Heterodera), reniform (Rotylenchulus); management: crop rotation, nematicides (carbofuran), bioagents (Pasteuria, Paecilomyces).
110. Insect pests: rice - BPH, yellow stem borer, leaf folder, gall midge; cotton - pink bollworm, whitefly, jassid; sugarcane - top borer, woolly aphid; pulses - pod borer (Helicoverpa); vegetables - fruit borer, thrips, mite.
111. Pest categories: monophagous, oligophagous, polyphagous; economic threshold level (ETL); integrated pest management (IPM): cultural, mechanical, biological, chemical, legal.
112. Insecticide resistance management; IRAC groups; neonicotinoids (imidacloprid), pyrethroids, organophosphates, carbamates, Bt proteins, spinosad, emamectin benzoate.
113. Weeds: Phalaris minor (wheat - isoproturon resistance), Echinochloa (rice), Cyperus (sedges), Parthenium, Lantana, Striga (sorghum), Orobanche (mustard), Cuscuta; herbicides: 2,4-D, atrazine (maize/sugarcane), butachlor/pretilachlor (rice), pendimethalin, glyphosate (non-selective), imazethapyr (pulses).
114. Herbicide selectivity, mode of action (photosynthesis inhibitors, ALS inhibitors, ACCase inhibitors, synthetic auxins, EPSPS inhibitors), residual effects.
115. Plant quarantine: PQ Order 2003; Destructive Insects and Pests Act 1914; NBPGR (germplasm exchange); IPPC; SPS Agreement (WTO).

## Animal science and fisheries
116. Cattle: Bos indicus (zebu) and Bos taurus; breeds: Sahiwal (dairy, Punjab), Red Sindhi, Gir (Gujarat), Tharparkar, Rathi; draught: Hallikar, Kangayam, Ongole, Kankrej; dual: Hariana.
117. Buffalo: Murrah (Haryana, highest milk), Jaffarabadi, Mehsana, Surti, Nili-Ravi; estrus cycle 21 days (18-24); gestation: cow 280 days, buffalo 305-310 days, sheep/goat 150 days.
118. Crossbreeding: artificial insemination; frozen semen; embryo transfer; MOET; sexed semen; IVF.
119. Poultry: layers (Leghorn, Rhode Island Red, Kadaknath - black meat), broilers (Cornish x White Plymouth Rock); incubation 21 days; chicken pox, Ranikhet disease (Newcastle), IBD (Gumboro), Marek's, avian influenza.
120. Swine: Large White Yorkshire, Landrace, Duroc, Hampshire, Ghungroo, Niang Megha; gestation 114 days; foot and mouth disease, classical swine fever.
121. Goat breeds: Jamunapari, Beetal, Barbari, Sirohi, Marwari, Osmanabadi, Black Bengal (prolific), Surti; sheep: Chokla, Nali, Marwari, Sonadi, Nellore, Deccani, Merino (fine wool).
122. Animal nutrition: roughage/concentrate; TDN, DCP; green fodder (napier, hybrid napier, berseem, lucerne); balanced ration; bloat, acidosis; mineral mixture; urea-molasses treatment of straw.
123. Fisheries: inland (freshwater), brackish water (bheri), marine; India second in fish production (after China); inland sector contributes about 75%+ of total fish; Andhra Pradesh and West Bengal top producers.
124. Major carps: Catla catla, Labeo rohita (rohu), Cirrhinus mrigala, plus introduced grass carp, silver carp, common carp; composite fish culture (six species); induced breeding (hypophysation - pituitary extract, ovulation); hatchery.
125. Fish seed: spawn, fry, fingerling; nursery, rearing, stocking; pond fertilization; liming; dissolved oxygen; pH 7-8.5; ammonia toxicity.
126. Fish diseases: epizootic ulcerative syndrome (EUS), argulosis, white spot (Ichthyophthirius), gill rot; shrimp: white spot syndrome virus (WSSV), black gill; antibiotics restrictions.
127. Fisheries institutions: ICAR-CIFA (Bhubaneswar), ICAR-CMFRI (Kochi), ICAR-CIBA (Chennai), ICAR-DCFR (Bhimpatal), ICAR-NBFGR (Lucknow), ICAR-CIFT (Kochi); PM Matsya Sampada Yojana (2020).
128. Apiculture: Apis cerana indica, A. mellifera, A. dorsata, A. florea; 5 products: honey, beeswax, propolis, royal jelly, bee venom; pollination.
129. Sericulture: mulberry (Bombyx mori), tasar (Antheraea mylitta), eri (Samia cynthia), muga (Antheraea assamensis); Karnataka largest silk producer.
130. Lac culture: Kerria lacca; kusum, palas and ber are host trees; ICAR-IINRG is at Ranchi; lac is a natural resin secreted by the insect.

## Agricultural engineering and post-harvest
131. Tillage: primary (mould-board plough, disc plough, chisel plough) and secondary (harrow, cultivator, roller); zero tillage, minimum tillage, conservation agriculture.
132. Seed drill, planter, transplanter; PTO (540 rpm); tractor power: 1 hp = 0.746 kW; drawbar power.
133. Harvesting: sickle, reaper, combine harvester; threshing: thresher, multicrop thresher; winnowing; cleaning; grading.
134. Sprayers: knapsack (hydraulic), power sprayer, ULV, electrostatic; droplet size; boom sprayer; nozzle types (flat fan, hollow cone, flood jet).
135. Drip irrigation: water-use efficiency 90-95%; saves water 40-70%; fertigation; emitters 2-8 lph; sprinkler: 60-75%.
136. Farm structures: godown (bag storage), CAP (controlled atmosphere), cold store; grain moisture for safe storage: wheat 12%, rice paddy 13-14%, maize 13%.
137. Post-harvest losses: about 5-15% fruits and vegetables (varies); grading, packaging, evaporative cooling (zero energy cool chamber), ripening (ethylene).
138. Food processing: canning, drying (sun, cabinet, spray, freeze), pasteurisation (HTST 72 C/15 s), UHT (135-150 C/1-2 s), irradiation (gamma), HACCP, FSSAI.
139. Renewable energy: biogas (60% CH4), solar PV, solar pump (PM-KUSUM), biomass briquettes; 1 kWh = 3.6 MJ.
140. Machinery institutions: ICAR-CIAE (Bhopal), ICAR-CIRCOT (Nagpur, cotton), ICAR-CIPHET (Ludhiana), ICAR-IINRG (Ranchi), ICAR-CTCRI (Thiruvananthapuram), ICAR-CPCRI (Kasaragod), ICAR-SBI (Coimbatore), ICAR-IIHR (Bengaluru), ICAR-IARI (New Delhi), ICAR-CAZRI (Jodhpur).

## Extension, ICAR system and acts
141. ICAR: established in 1929 as the Imperial Council of Agricultural Research, renamed the Indian Council of Agricultural Research in 1947; headquartered at Krishi Bhawan, New Delhi; the Department of Agricultural Research and Education (DARE) has been its administrative department since 1973.
142. ICAR network: 4 Deemed Universities (IARI, IVRI, NDRI, CIFE), about 70+ institutes, 13 directorates, 31+ AICRPs, KVKs (about 730+, one per district; largest network).
143. KVK: the first KVKs were established in 1974; mandates are technology assessment, refinement, demonstration (FLDs), training and extension in collaboration with SAUs; funded by ICAR through ZPDs.
144. Extension approaches: T&V (training and visit), PRA, PLA, farming systems research, ATMA (2005), NAIP, digital extension (KVK-Kisan, e-Kisan).
145. Diffusion of innovations (Rogers): innovators, early adopters, early majority, late majority, laggards; adoption process: awareness, interest, evaluation, trial, adoption.
146. PRA tools: transect walk, seasonal calendar, resource map, Venn diagram, matrix ranking, trend analysis; RRA.
147. Acts: Seeds Act 1966, Seed Rules 1968, Plant Varieties and Farmers' Rights Act 2001 (PPV&FRA, 2005 enforcement; essentially derived varieties; benefit sharing), Protection of Plant Varieties Registry.
148. Fertilizer Control Order 1985; Insecticides Act 1968; Destructive Insects and Pests Act 1914; Plant Quarantine (Regulation of Import into India) Order 2003; Food Safety and Standards Act 2006; FSSAI 2008.
149. APMC (Agricultural Produce Market Committee); Model APLM Act 2017; Essential Commodities Act 1955; Contract Farming Act (State); Farmers' Produce Trade and Commerce (Promotion and Facilitation) Act 2020 (repealed 2021).
150. Agricultural statistics: Agriculture Census (5-yearly), Cost of Cultivation Studies (DES), National Sample Survey, Horticulture Statistics; Directorate of Economics and Statistics (DES), Ministry of Agriculture and Farmers Welfare.
'''
out(ONELINER_MD, 'Revision_Notes/Rapid_Revision_150_One_Liners.md', 'Revision_Notes/Rapid_Revision_150_One_Liners.pdf',
    'Rapid Revision - 150 High-Yield One-Liners')

ERRLOG_MD = r'''# Error Log and Revision Register (template)

> **Provenance:** Original/AI-assisted template prepared for this repository. NOT official material.

## How to use
1. After every sectional or full mock, copy one row per mistake into the table below (or in `11_TRACKERS_AND_DASHBOARD/Study_Tracker.xlsx` -> Weak Topics).
2. Classify the cause: **Concept gap**, **Misread question**, **Silly calculation**, **Guess gone wrong**, **Time pressure**, **Fact not revised**.
3. For each mistake write the correct idea in one line and a revision date (D+1, D+7, D+21).
4. Re-attempt only the marked questions after 48 hours; a topic leaves the weak list after two consecutive correct attempts on fresh questions.

## Error log

| Date | Source (mock / practice set) | Subject / Group | Topic | My answer | Correct answer | Cause | One-line correction | Re-test date | Re-test result |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

## Weekly error-review questions
- Which three topics produced the most errors this week, and what is the common cause?
- Which errors were "avoidable" (misread / silly calculation) and what is the checklist to prevent them?
- Which formula or fact was forgotten twice? Move it to the one-page "must-recall" list.
- Did I attempt any question where blind guessing was worse than leaving it? (Prelims: -0.25; Mains: -1 per wrong answer.)
'''
out(ERRLOG_MD, 'Revision_Notes/Error_Log_And_Revision_Register_Template.md', 'Revision_Notes/Error_Log_And_Revision_Register_Template.pdf',
    'Error Log and Revision Register (Template)')

STRATEGY_MD = r'''# Last-7-Days Revision Strategy - Workbook of Sheets to Recite

> **Provenance:** Original/AI-assisted revision strategy prepared for this repository. NOT official material. Always study the official syllabus PDF and your own error log first.

## D-7 to D-5: Consolidate, do not start new topics
- Revise your functional-group one-liners and definition sheets (Group notes in 08_STUDY_MATERIAL/T3_Technical or T4_Technical).
- One full-length Prelims mock every alternate day at the same time of day as the actual exam; one Mains group mock in between.
- Re-do every wrong question from the last 10 days (Error Log).

## D-4 to D-2: Exam simulation and formula recall
- Two full Prelims mocks (60 min each) with the on-screen negative-marking arithmetic: score = correct x 1 - wrong x 0.25.
- One full Mains group mock (100 Q, 120 min): score = correct x 3 - wrong x 1.
- Recite the Formula Sheet (Revision_Notes) twice; write the 30 formulas most likely to be forgotten from memory.

## D-1: Light revision only
- One-liners, current affairs of the last 12 months, exam-day instructions (02_EXAM_DATES_AND_TIMINGS/Exam_Day_Instructions).
- Pack the admit card, original photo ID and two passport photographs.
- No new mock. Sleep early.

## Exam-day timer plan
| Paper | Total time | First pass | Second pass | Last 8-10 min |
|---|---|---|---|---|
| Prelims Paper-I (100 Q, 60 min) | 60 min | Q1-Q25 in 13 min; Q26-Q50 in 13 min | Q51-Q75 in 13 min; Q76-Q100 in 13 min | Review marked questions and OMR/CBT palette |
| Mains Paper-II (100 Q, 120 min) | 120 min | Three passes of about 35 min each; mark doubtful questions | Return to marked questions | Final review; do not change answers without a reason |

**Negative-marking decision rule (Prelims):** with 4 options and -0.25 per wrong answer the break-even probability of success is 25% (1 correct in 4 adds 1.0 and 3 wrong cost 0.75 -> net +0.25). Attempt if you can eliminate at least one option with confidence; skip pure guesses. For Mains, -1 per wrong answer on 3-mark questions has break-even 25% as well, but the absolute penalty is larger; skip blind guesses.
'''
out(STRATEGY_MD, 'Revision_Notes/Last_7_Days_And_Exam_Day_Timer_Strategy.md', 'Revision_Notes/Last_7_Days_And_Exam_Day_Timer_Strategy.pdf',
    'Last-7-Days Revision and Exam-Day Timer Strategy')

print('Study material rendered.')
