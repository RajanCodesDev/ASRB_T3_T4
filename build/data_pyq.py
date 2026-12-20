# -*- coding: utf-8 -*-
"""Historical 2016 T-3 evidence used for the PYQ analysis (read from the scanned booklet images).
Section codes: GK, ENG, MATH, AGRI-I (Part I General Agriculture, 61-85), AGRI-II (Part II Code 01 Agriculture, 86-100).
Fields: (question no., section, area, topic, short stem, official key or '-').
The official signed key extract (pages 19-20 of the scan) covers Part I questions 1-85 only; Q10 is marked B+D.
Part II (Code 01 Agriculture) keys are NOT present in the collected extract."""

K = list('ACABCBDAABDDBBBBBDDDD' 'DADACCDDCCADDBABCDCC' 'CBBBBADABCBBDABDCCCC' 'DABDBDBCDCCDCBDCBAA').__iter__()
# build the key explicitly instead of relying on the string above
KEY_TEXT = {
    1: 'A', 2: 'C', 3: 'A', 4: 'B', 5: 'C', 6: 'B', 7: 'D', 8: 'A', 9: 'A', 10: 'B+D',
    11: 'D', 12: 'B', 13: 'B', 14: 'B', 15: 'B', 16: 'B', 17: 'D', 18: 'D', 19: 'D', 20: 'D',
    21: 'D', 22: 'A', 23: 'D', 24: 'A', 25: 'C', 26: 'C', 27: 'D', 28: 'D', 29: 'C', 30: 'C',
    31: 'A', 32: 'D', 33: 'D', 34: 'D', 35: 'B', 36: 'A', 37: 'B', 38: 'C', 39: 'C', 40: 'C',
    41: 'C', 42: 'B', 43: 'B', 44: 'B', 45: 'D', 46: 'B', 47: 'D', 48: 'A', 49: 'B', 50: 'C',
    51: 'B', 52: 'B', 53: 'B', 54: 'A', 55: 'D', 56: 'A', 57: 'D', 58: 'B', 59: 'C', 60: 'C',
    61: 'D', 62: 'A', 63: 'B', 64: 'D', 65: 'B', 66: 'A', 67: 'B', 68: 'D', 69: 'D', 70: 'C',
    71: 'C', 72: 'D', 73: 'B', 74: 'A', 75: 'C', 76: 'C', 77: 'D', 78: 'C', 79: 'D', 80: 'B',
    81: 'C', 82: 'A', 83: 'A', 84: 'A', 85: 'B',
}

_R = [
 # GK 1-20
 ('GK', 'Geography', 'Minerals and energy resources', 'Largest producer of iron ore in India'),
 ('GK', 'History', 'Gandhian literature and autobiography', 'Author of "My Experiments with Truth"'),
 ('GK', 'Static GK', 'Capital cities', 'Capital of Telangana (as in 2016)'),
 ('GK', 'Static GK', 'Days and observances', "Children's Day date"),
 ('GK', 'Geography', 'Physiography', 'Deccan Plateau - location'),
 ('GK', 'Geography', 'States and UTs', 'State among the Seven Sisters'),
 ('GK', 'Polity', 'Fundamental Rights', 'Right not available to aliens'),
 ('GK', 'Agriculture GK', 'Revolutions', 'Blue Revolution'),
 ('GK', 'Economy', 'Inflation and monetary policy', 'Central bank action during inflation'),
 ('GK', 'Geography', 'Mountains and peaks', 'State where Kanchenjunga is situated'),
 ('GK', 'General Science', 'Human body', 'Cornea'),
 ('GK', 'Economy', 'RBI and banking', 'RBI Governor in 2016'),
 ('GK', 'Current Affairs', 'Awards', 'Dadasaheb Phalke Award 2016'),
 ('GK', 'Geography', 'Boundaries and lines', 'McMahon Line'),
 ('GK', 'Sports', 'Trophies and cups', 'Duleep Trophy'),
 ('GK', 'Polity', 'NITI Aayog', 'Chairperson of NITI Aayog'),
 ('GK', 'History', 'Gandhian movements', 'Where Gandhi first applied Satyagraha'),
 ('GK', 'Polity', 'Fundamental Rights', 'Right removed from Fundamental Rights'),
 ('GK', 'Sports', 'Cricket records', 'First Indian to score a Test triple century'),
 ('GK', 'Literature', 'Indian English literature', 'Mulk Raj Anand - Coolie'),
 # English 21-40
 ('ENG', 'Vocabulary', 'Synonyms', 'Synonym: Faith'),
 ('ENG', 'Vocabulary', 'Synonyms', 'Synonym: Tedious'),
 ('ENG', 'Vocabulary', 'Antonyms', 'Antonym: Sympathy'),
 ('ENG', 'Vocabulary', 'Antonyms', 'Antonym: Knowledge'),
 ('ENG', 'Vocabulary', 'One-word substitution', 'One who is always dissatisfied'),
 ('ENG', 'Grammar', 'Fill in the blank (verb)', 'The police have ___ a complaint'),
 ('ENG', 'Grammar', 'Fill in the blank (usage)', 'He is too ___ to be deceived easily'),
 ('ENG', 'Grammar', 'Error spotting', 'I am used to hardwork'),
 ('ENG', 'Vocabulary', 'Fill in the blank', 'There was no ___ of projects'),
 ('ENG', 'Spelling', 'Correct spelling', 'Correct spelling: Corrupt'),
 ('ENG', 'Spelling', 'Correct spelling', 'Correct spelling: Foreigner'),
 ('ENG', 'Idioms and phrases', 'Idiom meaning', 'Burning question'),
 ('ENG', 'Grammar', 'Phrasal verbs and prepositions', 'get ___ the financial crisis'),
 ('ENG', 'Grammar', 'Active to passive voice', 'A stone struck me on the head'),
 ('ENG', 'Grammar', 'Active to passive voice', 'My uncle promised me a present'),
 ('ENG', 'Grammar', 'Articles', 'Eggs are sold by ___ dozen'),
 ('ENG', 'Grammar', 'Articles', 'He looks as stupid as ___ owl'),
 ('ENG', 'Grammar', 'Fill in the blank (usage)', 'I cannot ___ to pay such high prices'),
 ('ENG', 'Vocabulary', 'Appropriate words', 'Not likely to ___ any kind of work with due sincerity'),
 ('ENG', 'Vocabulary', 'Word meaning', 'Nearest meaning of ABIDE'),
 # Maths 41-60
 ('MATH', 'Simplification', 'Algebraic identities', '161 x 161 + 191 x 191'),
 ('MATH', 'Number system', 'LCM and divisibility', 'Number that does not divide the LCM'),
 ('MATH', 'Number system', 'Indices and exponents', '(121)^1.5 / (121)^? = 121'),
 ('MATH', 'Percentage', 'Percentage change', '% increase in speed to reduce time by 20%'),
 ('MATH', 'Mensuration', 'Area of rectangles', 'Area from perimeter and difference of sides'),
 ('MATH', 'Profit and loss', 'Revenue and price change', 'Revenue effect of 10% price cut with 15% profit'),
 ('MATH', 'Profit and loss', 'Gain and loss percent', 'CP of 12 articles = SP of 9 articles'),
 ('MATH', 'Simplification', 'Fractions', 'One-third of 57 vs two-third of 90'),
 ('MATH', 'Mensuration', 'Measurement error', 'Metre rod 3 cm too long'),
 ('MATH', 'Time and work', 'Two workers', 'Man and friend making a table'),
 ('MATH', 'Profit and loss', 'Loss and gain percent', 'Sale at Rs. 120'),
 ('MATH', 'Profit and loss', 'Cost price', 'Profit on Rs. 500 equals loss on Rs. 400'),
 ('MATH', 'Time, speed and distance', 'Trains', 'Two trains moving towards each other'),
 ('MATH', 'Ratio and proportion', 'Coin problems', 'Bag of 120 coins in a ratio'),
 ('MATH', 'Time, speed and distance', 'Speed and time', 'Aeroplane speed for a reduced time'),
 ('MATH', 'Percentage', 'Percentage application', 'Premium on a motorcycle'),
 ('MATH', 'Interest', 'Compound interest', 'CI on Rs. 2,000 for 3 years at 5%'),
 ('MATH', 'Time and work', 'Men and women', 'Work equivalence of men and women'),
 ('MATH', 'Interest', 'Simple interest', 'Sum doubling in 15 years - when tripling'),
 ('MATH', 'Number system', 'Decimals', 'Greatest of .999, .9991, .9985, .9995'),
 # Part I General Agriculture 61-85
 ('AGRI-I', 'Biotechnology', 'PCR and molecular tools', 'Discoverer of PCR'),
 ('AGRI-I', 'Plant pathology', 'Fungal diseases', 'Papaya collar rot'),
 ('AGRI-I', 'Animal science and fisheries', 'Fish physiology', 'Respiratory organ of fishes'),
 ('AGRI-I', 'Plant breeding', 'Modes of pollination', 'Self-pollinated crop'),
 ('AGRI-I', 'General agriculture GK', 'National symbols', 'National animal'),
 ('AGRI-I', 'Biotechnology', 'Restriction enzymes', 'Restriction enzymes'),
 ('AGRI-I', 'Plant pathology', 'Fungal diseases', 'Red rot of sugarcane'),
 ('AGRI-I', 'Fisheries', 'Fish classification', 'True fish'),
 ('AGRI-I', 'Genetics', 'History of genetics', 'Who coined the term gene'),
 ('AGRI-I', 'Agronomy and history', 'Green Revolution', 'M. S. Swaminathan and the Green Revolution'),
 ('AGRI-I', 'Biotechnology', 'Gene libraries', 'Gene library'),
 ('AGRI-I', 'Plant pathology', 'Fungal diseases', 'Puccinia graminis tritici - wheat rust'),
 ('AGRI-I', 'Agronomy', 'Fodder and silage', 'Best fodder for silage'),
 ('AGRI-I', 'Extension', 'Diffusion of innovations', 'Rogers and diffusion of innovations'),
 ('AGRI-I', 'Ecology', 'Arid region vegetation', 'Vegetation of arid regions (xerophytes)'),
 ('AGRI-I', 'Biotechnology', 'Host bacteria', 'Most used bacterium in genetic engineering'),
 ('AGRI-I', 'Plant pathology', 'Bacterial diseases', 'Bacterial disease of crops'),
 ('AGRI-I', 'Animal nutrition', 'Feed composition', 'Richest source of oxalates in feed'),
 ('AGRI-I', 'Agronomy and botany', 'Plant families', 'Family of pulses (Leguminosae)'),
 ('AGRI-I', 'Agroforestry', 'Agroforestry systems', 'Silvipasture'),
 ('AGRI-I', 'Biotechnology', 'Gene therapy', 'Genetic engineering helpful in gene therapy'),
 ('AGRI-I', 'Plant physiology', 'Law of limiting factor', 'Blackman and the law of limiting factor'),
 ('AGRI-I', 'Dairy science', 'Milk products', 'Emulsifiers in ice cream'),
 ('AGRI-I', 'Apiculture', 'Beekeeping', 'Honey bee keeping'),
 ('AGRI-I', 'Organic farming', 'Inputs and certification', 'Input not used in organic farming'),
 # Part II Code 01 Agriculture 86-100 (no official key in the collected extract)
 ('AGRI-II', 'Genetics', 'History of genetics', 'Term gene coined by Johannsen (repeats the concept of Q69)'),
 ('AGRI-II', 'Plant breeding', 'Hybridisation and varieties', 'Wheat variety from Mexican x wild wheat hybridisation'),
 ('AGRI-II', 'Dairy science', 'Cheese ripening', 'Eye formation in cheese - Propionibacteria'),
 ('AGRI-II', 'Biotechnology', 'Tissue culture', 'Embryo culture for interspecific hybrids'),
 ('AGRI-II', 'Analytical techniques', 'Chromatography', 'Separation of leaf pigments by chromatography'),
 ('AGRI-II', 'Plant breeding', 'Emasculation and crossing', 'Emasculation'),
 ('AGRI-II', 'Plant nutrition', 'Micronutrient deficiency', 'Boron deficiency - cracking in pear'),
 ('AGRI-II', 'Biochemistry', 'Amino acids', 'Cystine - amino acid classification'),
 ('AGRI-II', 'Ecology', 'Temperature tolerance', 'Stenothermal organisms'),
 ('AGRI-II', 'Entomology', 'Insecticides', 'DDT - organochlorine insecticide'),
 ('AGRI-II', 'Genetics', 'Alleles', 'Alleles'),
 ('AGRI-II', 'Agricultural institutions', 'ICAR history', 'Year ICAR was established in India'),
 ('AGRI-II', 'Entomology', 'Pest concepts', 'Definition of pest'),
 ('AGRI-II', 'Soil science', 'Soil reaction (pH)', 'pH of normal fertile soil'),
 ('AGRI-II', 'Horticulture', 'Fruit crops', 'Least shattering, heterotic fruit crop'),
]

OFFICIAL_2016 = []
for i, (sec, area, topic, stem) in enumerate(_R, start=1):
    OFFICIAL_2016.append(dict(n=i, section=sec, area=area, topic=topic, stem=stem, key=KEY_TEXT.get(i, '-')))

SECTION_LABEL = {
    'GK': 'General Knowledge (Part I, Q1-20)',
    'ENG': 'General English (Part I, Q21-40)',
    'MATH': 'Mathematics / Quantitative Aptitude (Part I, Q41-60)',
    'AGRI-I': 'General Agriculture (Part I, Q61-85)',
    'AGRI-II': 'Agriculture - Part II optional group Code 01 (Q86-100)',
}
SECTION_SHORT = {'GK': 'General Knowledge', 'ENG': 'General English', 'MATH': 'Mathematics (Quantitative Aptitude)',
                 'AGRI-I': 'General Agriculture (Part I)', 'AGRI-II': 'Agriculture Code 01 (Part II)'}

# ---- AgriDots third-party reconstruction: section counts (from the PDF itself)
AGRIDOTS_SECTIONS = [
    ('General Knowledge', 20, 'Q1-20'),
    ('General English', 20, 'Q21-40'),
    ('Quantitative Aptitude', 20, 'Q41-60'),
    ('General Agriculture (labelled "Part I and Agriculture group (Code 01)")', 40, 'Q61-100'),
    ('Part II: Library Science (Code 02)', 15, 'Q101-115'),
    ('Part II: Engineering/Workshop (Code 03)', 15, 'Q116-130'),
]
