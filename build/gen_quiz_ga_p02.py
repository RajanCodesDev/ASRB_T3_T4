# -*- coding: utf-8 -*-
import os, sys, io, json
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
os.makedirs(os.path.join(Q, 'tests'), exist_ok=True)

topic_id = 'GA-P02'
topic_title = 'Cropping patterns in different agro-climatic zones; HYV/short-duration varieties and shifts; cropping/farming systems; organic and precision farming; package of practices'

questions = [
 {"id":"q1","prompt":"Which factor most directly shapes cropping patterns in different agro-climatic zones?","explanation":"Cropping patterns vary by agro-climatic zone because climate, soil and water availability determine which crops can be grown.","marks":1,"difficulty":"easy","tags":["cropping-pattern","agro-climatic"],"type":"single_choice","options":[{"id":"a","text":"Farmer's favourite colour"},{"id":"b","text":"Agro-climatic conditions (climate, soil, water)"},{"id":"c","text":"Random choice"},{"id":"d","text":"Export demand only"}],"correctOptionId":"b"},
 {"id":"q2","prompt":"True or False: High-yielding and short-duration varieties/hybrids can shift cropping patterns.","explanation":"The syllabus states that HYV and short-duration varieties/hybrids impact and shift cropping patterns.","marks":1,"difficulty":"easy","tags":["hyv","shifts"],"type":"single_choice","options":[{"id":"a","text":"True"},{"id":"b","text":"False"}],"correctOptionId":"a"},
 {"id":"q3","prompt":"Fill in the blank: Growing two or more crops in a definite sequence on the same land in a year is called ______ cropping.","explanation":"Multiple cropping is the practice of growing two or more crops in sequence on the same land in a year.","marks":1,"difficulty":"easy","tags":["cropping-systems"],"type":"single_choice","options":[{"id":"a","text":"Monocropping"},{"id":"b","text":"Multiple cropping"},{"id":"c","text":"Relay cropping"},{"id":"d","text":"Intercropping"}],"correctOptionId":"b"},
 {"id":"q4","prompt":"Match the following: (1) Organic farming (2) Precision farming (3) HYV (4) Farming system. Correct pairing? (i) technology-driven input optimization (ii) no synthetic chemicals (iii) high-yielding variety (iv) integrated farm enterprises","explanation":"Organic farming avoids synthetic chemicals; precision farming optimizes inputs with technology; HYV = high-yielding variety; farming system = integrated enterprises.","marks":1,"difficulty":"medium","tags":["matching"],"type":"single_choice","options":[{"id":"a","text":"1-ii, 2-i, 3-iii, 4-iv"},{"id":"b","text":"1-i, 2-ii, 3-iv, 4-iii"},{"id":"c","text":"1-iii, 2-iv, 3-i, 4-ii"},{"id":"d","text":"1-iv, 2-iii, 3-ii, 4-i"}],"correctOptionId":"a"},
 {"id":"q5","prompt":"Define cropping pattern in one or two sentences.","explanation":"Cropping pattern is the proportion of area under various crops at a point of time or the yearly sequence and spatial arrangement of crops on a given area.","marks":1,"difficulty":"medium","tags":["definition"],"type":"single_choice","options":[{"id":"a","text":"The machinery used for harvesting"},{"id":"b","text":"The proportion/sequence of crops grown on an area over time"},{"id":"c","text":"The fertilizer dose applied"},{"id":"d","text":"The irrigation method used"}],"correctOptionId":"b"},
 {"id":"q6","prompt":"Scenario: After introduction of short-duration rice, a zone shifts from single rice to rice-wheat rotation. This best illustrates:","explanation":"Short-duration varieties allow fitting an extra crop, shifting the cropping pattern from single to double cropping.","marks":1,"difficulty":"medium","tags":["application"],"type":"single_choice","options":[{"id":"a","text":"Impact of short-duration varieties on cropping pattern shifts"},{"id":"b","text":"Failure of rice crop"},{"id":"c","text":"Soil degradation"},{"id":"d","text":"Removal of wheat"}],"correctOptionId":"a"},
 {"id":"q7","prompt":"Assertion (A): High-yielding varieties shifted cropping patterns. Reason (R): Their shorter duration allows fitting more crops per year. Which is correct?","explanation":"Both A and R are true, and R correctly explains why HYVs shifted cropping patterns.","marks":1,"difficulty":"medium","tags":["assertion-reason"],"type":"single_choice","options":[{"id":"a","text":"Both A and R are true and R is the correct explanation of A"},{"id":"b","text":"Both A and R are true but R is not the correct explanation of A"},{"id":"c","text":"A is true but R is false"},{"id":"d","text":"A is false but R is true"}],"correctOptionId":"a"},
 {"id":"q8","prompt":"Numerical: A crop cycle shortens from 150 days to 120 days. Days saved per cycle are:","explanation":"150 - 120 = 30 days saved per cycle.","marks":1,"difficulty":"easy","tags":["numerical"],"type":"single_choice","options":[{"id":"a","text":"20 days"},{"id":"b","text":"30 days"},{"id":"c","text":"40 days"},{"id":"d","text":"50 days"}],"correctOptionId":"b"},
 {"id":"q9","prompt":"What is organic farming?","explanation":"Organic farming avoids synthetic chemicals and relies on natural inputs and ecological processes.","marks":1,"difficulty":"easy","tags":["definition"],"type":"single_choice","options":[{"id":"a","text":"Farming using only chemical fertilisers"},{"id":"b","text":"Farming avoiding synthetic chemicals, using natural inputs and ecological processes"},{"id":"c","text":"Farming with maximum machinery"},{"id":"d","text":"Farming for export only"}],"correctOptionId":"b"},
 {"id":"q10","prompt":"Which best distinguishes organic farming from precision farming?","explanation":"Organic farming avoids synthetic chemicals; precision farming optimizes input use through technology (sensors, GPS, VRT).","marks":1,"difficulty":"medium","tags":["comparison"],"type":"single_choice","options":[{"id":"a","text":"Organic avoids synthetics; precision optimizes inputs via technology"},{"id":"b","text":"They are identical"},{"id":"c","text":"Precision avoids synthetics; organic uses technology"},{"id":"d","text":"Neither uses technology"}],"correctOptionId":"a"},
 {"id":"q11","prompt":"Application: A package of practices for an important cereal (e.g., wheat) typically includes:","explanation":"Package of practices includes sowing time, seed rate, fertilizer, irrigation and plant protection for the crop.","marks":1,"difficulty":"medium","tags":["application"],"type":"single_choice","options":[{"id":"a","text":"Sowing time, seed rate, fertilizer, irrigation and plant protection"},{"id":"b","text":"Only harvesting date"},{"id":"c","text":"Only storage method"},{"id":"d","text":"Only export price"}],"correctOptionId":"a"},
 {"id":"q12","prompt":"Analysis: Why do different agro-climatic zones have different cropping patterns?","explanation":"Because climate, soil, water availability and socio-economic factors differ across zones, determining suitable crops.","marks":1,"difficulty":"medium","tags":["analysis"],"type":"single_choice","options":[{"id":"a","text":"Because zones are identical"},{"id":"b","text":"Because climate, soil, water and socio-economic factors differ across zones"},{"id":"c","text":"Because farmers choose randomly"},{"id":"d","text":" Because only one crop can grow anywhere"}],"correctOptionId":"b"},
 {"id":"q13","prompt":"Evaluation: For long-term productivity, which is more sustainable and why?","explanation":"Organic and precision farming complement each other: organic builds soil health, precision optimizes resource use.","marks":1,"difficulty":"hard","tags":["evaluation"],"type":"single_choice","options":[{"id":"a","text":"Organic and precision farming complement each other"},{"id":"b","text":"Only organic farming"},{"id":"c","text":"Only precision farming"},{"id":"d","text":"Neither"}],"correctOptionId":"a"},
 {"id":"q14","prompt":"Synthesis: Design a cropping system for a water-limited zone using short-duration varieties.","explanation":"Use short-duration drought-tolerant varieties in a multiple-cropping sequence with water-efficient practices (e.g., millets/pulses).","marks":1,"difficulty":"hard","tags":["synthesis"],"type":"single_choice","options":[{"id":"a","text":"Grow water-intensive rice repeatedly"},{"id":"b","text":"Use short-duration drought-tolerant varieties in a multiple-cropping sequence with water-efficient practices"},{"id":"c","text":" Leave land fallow always"},{"id":"d","text":"Use only chemical fertilisers"}],"correctOptionId":"b"},
 {"id":"q15","prompt":"Recall: Sugarcane belongs to which crop group?","explanation":"Sugarcane is a sugar/commercial crop (package of practices includes sugar crops).","marks":1,"difficulty":"easy","tags":["recall"],"type":"single_choice","options":[{"id":"a","text":"Cereal"},{"id":"b","text":"Pulse"},{"id":"c","text":"Sugar/commercial crop"},{"id":"d","text":"Fodder crop"}],"correctOptionId":"c"},
]

test = {
 "schemaVersion":"1.0",
 "id":"asrb-ga-p02-cropping",
 "version":1,
 "title":"Quiz: GA-P02 - Cropping patterns and farming systems (ICAR-ASRB 2026)",
 "description":"15-question quiz on syllabus topic GA-P02 (Group A preliminary block 2): cropping patterns in agro-climatic zones, HYV/short-duration varieties, cropping/farming systems, organic and precision farming, package of practices.",
 "category":"ICAR-ASRB 2026",
 "subject":"General Agriculture (Preliminary) / Cropping systems",
 "difficulty":"medium",
 "durationSeconds":900,
 "passingMarks":10,
 "totalMarks":15,
 "negativeMarking":{"enabled":True,"marks":0.25},
 "shuffleQuestions":False,
 "shuffleOptions":False,
 "scoring":{"mode":"all_or_nothing","wrongOptionPenalty":0.25},
 "language":"en",
 "tags":["icar-asrb-2026","group-a","cropping-patterns","preliminary"],
 "sections":[{"id":"cropping","title":"Cropping patterns and farming systems","questions":questions}]
}

out = os.path.join(Q, 'tests', topic_id + '.json')
os.makedirs(os.path.dirname(out), exist_ok=True)
io.open(out,'w',encoding='utf-8').write(json.dumps(test, indent=2, ensure_ascii=False))
print('written', out)
print('questions:', len(questions))
