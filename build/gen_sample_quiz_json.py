# -*- coding: utf-8 -*-
import os, sys, io, json
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
os.makedirs(os.path.join(Q, 'tests'), exist_ok=True)

topic_id = 'GA-P01'
topic_title = 'Ecology and its relevance to man, natural resources, sustainable management and conservation'

questions = [
 {"id":"q1","prompt":"Which of the following is an advanced tool used for ecosystem analysis in agriculture?","explanation":"Remote Sensing (RS) is listed in the syllabus as an advance tool for ecosystem analysis, along with GIS and drones.","marks":1,"difficulty":"easy","tags":["ecology","tools"],"type":"single_choice","options":[{"id":"a","text":"Harrow"},{"id":"b","text":"Remote Sensing (RS)"},{"id":"c","text":"Seed drill"},{"id":"d","text":"Thresher"}],"correctOptionId":"b"},
 {"id":"q2","prompt":"True or False: Cropping patterns can serve as indicators of the environment.","explanation":"The syllabus states that cropping pattern is an indicator of environments (agro-ecology).","marks":1,"difficulty":"easy","tags":["agro-ecology"],"type":"single_choice","options":[{"id":"a","text":"True"},{"id":"b","text":"False"}],"correctOptionId":"a"},
 {"id":"q3","prompt":"Fill in the blank: The study of interactions between organisms and their environment is called ______.","explanation":"Ecology is the study of interactions between organisms and their environment.","marks":1,"difficulty":"easy","tags":["definition"],"type":"single_choice","options":[{"id":"a","text":"Agronomy"},{"id":"b","text":"Ecology"},{"id":"c","text":"Horticulture"},{"id":"d","text":"Entomology"}],"correctOptionId":"b"},
 {"id":"q4","prompt":"Match the following: (1) Greenhouse effect (2) Agro-ecology (3) GIS (4) Sustainable management. Which option gives the correct pairing (i)-(iv)? (i) tool for spatial data  (ii) long-term resource use  (iii) trapping of heat  (iv) farming in harmony with ecology","explanation":"Greenhouse effect = trapping of heat; Agro-ecology = farming in harmony with ecology; GIS = tool for spatial data; Sustainable management = long-term resource use.","marks":1,"difficulty":"medium","tags":["matching"],"type":"single_choice","options":[{"id":"a","text":"1-iii, 2-iv, 3-i, 4-ii"},{"id":"b","text":"1-i, 2-ii, 3-iii, 4-iv"},{"id":"c","text":"1-iv, 2-iii, 3-ii, 4-i"},{"id":"d","text":"1-ii, 2-i, 3-iv, 4-iii"}],"correctOptionId":"a"},
 {"id":"q5","prompt":"Define agro-ecology in one or two sentences.","explanation":"Agro-ecology is the study/application of ecological principles to agricultural systems, integrating crops with the physical and social environment for sustainable production.","marks":1,"difficulty":"medium","tags":["definition"],"type":"single_choice","options":[{"id":"a","text":"The use of chemical fertilisers to maximise yield"},{"id":"b","text":"Application of ecological principles to farming systems for sustainable production"},{"id":"c","text":"Mechanised harvesting of crops"},{"id":"d","text":"Export of agricultural produce"}],"correctOptionId":"b"},
 {"id":"q6","prompt":"Scenario: A region shows a shift from rice-wheat to millet-based cropping. What does this most likely indicate about the environment?","explanation":"Cropping patterns are indicators of environments; a shift to millets suggests drier/agro-climatically stressed conditions.","marks":1,"difficulty":"medium","tags":["application"],"type":"single_choice","options":[{"id":"a","text":"Improved irrigation availability"},{"id":"b","text":"Drier or more stressed agro-climatic conditions"},{"id":"c","text":"Excess rainfall"},{"id":"d","text":"Soil salinity decrease"}],"correctOptionId":"b"},
 {"id":"q7","prompt":"Assertion (A): Climate change has led to international conventions and global initiatives. Reason (R): The greenhouse effect causes global warming. Which is correct?","explanation":"Both A and R are true, but R explains the cause of climate change, not the reason conventions were formed; hence R is not the correct explanation of A.","marks":1,"difficulty":"medium","tags":["assertion-reason"],"type":"single_choice","options":[{"id":"a","text":"Both A and R are true and R is the correct explanation of A"},{"id":"b","text":"Both A and R are true but R is not the correct explanation of A"},{"id":"c","text":"A is true but R is false"},{"id":"d","text":"A is false but R is true"}],"correctOptionId":"b"},
 {"id":"q8","prompt":"Numerical: Water-use efficiency improves from 0.5 kg/m3 to 0.8 kg/m3. Percentage improvement is:","explanation":"(0.8-0.5)/0.5 x 100 = 60%.","marks":1,"difficulty":"medium","tags":["numerical"],"type":"single_choice","options":[{"id":"a","text":"30%"},{"id":"b","text":"50%"},{"id":"c","text":"60%"},{"id":"d","text":"80%"}],"correctOptionId":"c"},
 {"id":"q9","prompt":"What is sustainable management of natural resources?","explanation":"Using resources to meet present needs without compromising the ability of future generations to meet theirs.","marks":1,"difficulty":"easy","tags":["definition"],"type":"single_choice","options":[{"id":"a","text":"Maximum extraction for current profit"},{"id":"b","text":"Use meeting present needs without compromising future generations"},{"id":"c","text":"Complete non-use of resources"},{"id":"d","text":"Exporting all resources"}],"correctOptionId":"b"},
 {"id":"q10","prompt":"Which statement best distinguishes Remote Sensing (RS) from GIS?","explanation":"RS acquires data about the earth's surface from a distance; GIS stores, analyses and displays spatial data.","marks":1,"difficulty":"medium","tags":["comparison"],"type":"single_choice","options":[{"id":"a","text":"RS acquires surface data from a distance; GIS analyses and displays spatial data"},{"id":"b","text":"RS and GIS are identical tools"},{"id":"c","text":"GIS acquires data; RS analyses it"},{"id":"d","text":"Neither is used in agriculture"}],"correctOptionId":"a"},
 {"id":"q11","prompt":"Application: Name one hazard of environmental pollution to crops, animals or humans (as per syllabus).","explanation":"Environmental pollution causes hazards to crops, animals and humans (e.g., reduced crop yields, animal health issues, human respiratory disease).","marks":1,"difficulty":"easy","tags":["application"],"type":"single_choice","options":[{"id":"a","text":"Increased crop yield"},{"id":"b","text":"Hazards to crops, animals and humans"},{"id":"c","text":"Faster plant growth"},{"id":"d","text":"No effect"}],"correctOptionId":"b"},
 {"id":"q12","prompt":"Analysis: Why are cropping patterns considered indicators of environments?","explanation":"Because the crops grown reflect the prevailing physical and social environment and agro-ecological conditions.","marks":1,"difficulty":"medium","tags":["analysis"],"type":"single_choice","options":[{"id":"a","text":"Because they are chosen randomly"},{"id":"b","text":"Because they reflect prevailing physical and social environment"},{"id":"c","text":"Because they ignore climate"},{"id":"d","text":" Because they depend only on farmer preference"}],"correctOptionId":"b"},
 {"id":"q13","prompt":"Evaluation: Which is more critical for modern ecosystem analysis in agriculture, and why?","explanation":"Both RS and drones are useful; RS provides broad spatial data while drones give high-resolution local data. Either is acceptable with justification.","marks":1,"difficulty":"hard","tags":["evaluation"],"type":"single_choice","options":[{"id":"a","text":"Remote Sensing (broad spatial coverage)"},{"id":"b","text":"Drones (high-resolution local data)"},{"id":"c","text":"Neither is useful"},{"id":"d","text":"Only field surveys"}],"correctOptionId":"a"},
 {"id":"q14","prompt":"Synthesis: Which practice best combines agro-ecology with RS/GIS for sustainable crop production?","explanation":"Using RS/GIS to map agro-ecological zones and tailor cropping patterns to sustainable land use.","marks":1,"difficulty":"hard","tags":["synthesis"],"type":"single_choice","options":[{"id":"a","text":"Random cropping without data"},{"id":"b","text":"Mapping agro-ecological zones with RS/GIS to tailor sustainable cropping"},{"id":"c","text":"Ignoring spatial data"},{"id":"d","text":" Using only chemical inputs"}],"correctOptionId":"b"},
 {"id":"q15","prompt":"Recall: Name two international conventions/initiatives related to climate change (as per syllabus).","explanation":"Climate change international conventions and global initiatives include UNFCCC, Kyoto Protocol, Paris Agreement, etc.","marks":1,"difficulty":"easy","tags":["recall"],"type":"single_choice","options":[{"id":"a","text":"UNFCCC and Paris Agreement"},{"id":"b","text":"WTO and IMF"},{"id":"c","text":"NATO and ASEAN"},{"id":"d","text":"OPEC and G7"}],"correctOptionId":"a"},
]

test = {
 "schemaVersion":"1.0",
 "id":"asrb-ga-p01-ecology",
 "version":1,
 "title":"Quiz: GA-P01 - Ecology and natural resources (ICAR-ASRB 2026)",
 "description":"15-question quiz on syllabus topic GA-P01 (Group A preliminary block 1): Ecology and its relevance to man, natural resources, sustainable management and conservation.",
 "category":"ICAR-ASRB 2026",
 "subject":"General Agriculture (Preliminary) / Ecology",
 "difficulty":"medium",
 "durationSeconds":900,
 "passingMarks":10,
 "totalMarks":15,
 "negativeMarking":{"enabled":True,"marks":0.25},
 "shuffleQuestions":False,
 "shuffleOptions":False,
 "scoring":{"mode":"all_or_nothing","wrongOptionPenalty":0.25},
 "language":"en",
 "tags":["icar-asrb-2026","group-a","ecology","preliminary"],
 "sections":[{"id":"ecology","title":"Ecology and natural resources","questions":questions}]
}

out = os.path.join(Q, 'tests', topic_id + '.json')
os.makedirs(os.path.dirname(out), exist_ok=True)
io.open(out,'w',encoding='utf-8').write(json.dumps(test, indent=2, ensure_ascii=False))
print('written', out)
print(json.dumps(test, indent=2, ensure_ascii=False)[:1200])
