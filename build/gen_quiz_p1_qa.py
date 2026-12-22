# -*- coding: utf-8 -*-
import os, sys, io, json
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
os.makedirs(os.path.join(Q, 'tests'), exist_ok=True)

topic_id = 'P1-QA'
topic_title = 'Quantitative Aptitude (ICAR-ASRB 2026 Prelims)'

# 15 questions: 8 Hard, 4 Medium, 3 Easy (ratio 7:4:3 -> 8/4/3 to total 15; easy kept at 3)
questions = [
 # EASY (3)
 {"id":"q1","prompt":"What is the HCF of 12 and 18?","explanation":"HCF(12,18)=6. Trap: LCM is 36, not HCF.","marks":1,"difficulty":"easy","tags":["number-system","hcf"],"type":"single_choice","options":[{"id":"a","text":"3"},{"id":"b","text":"6"},{"id":"c","text":"9"},{"id":"d","text":"36"}],"correctOptionId":"b"},
 {"id":"q2","prompt":"True or False: Simple interest on Rs. 1000 at 10% for 2 years is Rs. 200.","explanation":"SI = PRT/100 = 1000*10*2/100 = Rs. 200. True.","marks":1,"difficulty":"easy","tags":["interest"],"type":"single_choice","options":[{"id":"a","text":"True"},{"id":"b","text":"False"}],"correctOptionId":"a"},
 {"id":"q3","prompt":"Fill in the blank: The average of first n natural numbers is ______.","explanation":"Average of 1..n = (n+1)/2.","marks":1,"difficulty":"easy","tags":["statistics"],"type":"single_choice","options":[{"id":"a","text":"n/2"},{"id":"b","text":"(n+1)/2"},{"id":"c","text":"n"},{"id":"d","text":"(n-1)/2"}],"correctOptionId":"b"},
 # MEDIUM (4)
 {"id":"q4","prompt":"Match: (1) Simple Interest (2) Compound Interest (3) Profit % (4) Loss %. Pair with (i) (SP-CP)/CP*100 (ii) PRT/100 (iii) P(1+R/100)^T - P (iv) (CP-SP)/CP*100.","explanation":"SI=PRT/100 (ii); CI=P(1+R/100)^T-P (iii); Profit%=(SP-CP)/CP*100 (i); Loss%=(CP-SP)/CP*100 (iv).","marks":1,"difficulty":"medium","tags":["matching","interest"],"type":"single_choice","options":[{"id":"a","text":"1-ii,2-iii,3-i,4-iv"},{"id":"b","text":"1-iii,2-ii,3-iv,4-i"},{"id":"c","text":"1-i,2-iv,3-ii,4-iii"},{"id":"d","text":"1-iv,2-i,3-iii,4-ii"}],"correctOptionId":"a"},
 {"id":"q5","prompt":"A shopkeeper gives 10% discount and still gains 20%. Ratio of marked price to cost price is:","explanation":"0.9 MP = 1.2 CP => MP/CP = 1.2/0.9 = 4/3. Trap: inverting to 3/4.","marks":1,"difficulty":"medium","tags":["profit-loss","ratio"],"type":"single_choice","options":[{"id":"a","text":"3:4"},{"id":"b","text":"4:3"},{"id":"c","text":"5:4"},{"id":"d","text":"6:5"}],"correctOptionId":"b"},
 {"id":"q6","prompt":"Assertion (A): For equal distances, average speed = 2xy/(x+y). Reason (R): Harmonic mean applies for equal distances. Which is correct?","explanation":"Both A and R are true and R correctly explains A.","marks":1,"difficulty":"medium","tags":["speed","assertion-reason"],"type":"single_choice","options":[{"id":"a","text":"Both true, R explains A"},{"id":"b","text":"Both true, R not explains A"},{"id":"c","text":"A true, R false"},{"id":"d","text":"A false, R true"}],"correctOptionId":"a"},
 {"id":"q7","prompt":"Numerical: A train 150 m long runs at 54 km/h. Time to cross a pole is:","explanation":"54 km/h = 15 m/s; time = 150/15 = 10 s. Trap: using 54 directly (150/54).","marks":1,"difficulty":"medium","tags":["trains","numerical"],"type":"single_choice","options":[{"id":"a","text":"8 s"},{"id":"b","text":"9 s"},{"id":"c","text":"10 s"},{"id":"d","text":"12 s"}],"correctOptionId":"c"},
 # HARD (8)
 {"id":"q8","prompt":"A number is increased by 20% then decreased by 20%. Net change is:","explanation":"Multiplier 1.2*0.8 = 0.96 => 4% decrease. Trap: assuming no change.","marks":1,"difficulty":"hard","tags":["percentage","trap"],"type":"single_choice","options":[{"id":"a","text":"No change"},{"id":"b","text":"4% increase"},{"id":"c","text":"4% decrease"},{"id":"d","text":"2% decrease"}],"correctOptionId":"c"},
 {"id":"q9","prompt":"By selling an article for Rs. 450 a man loses 10%. To gain 10%, he should sell for:","explanation":"CP = 450/0.9 = 500; SP for 10% gain = 500*1.1 = 550. Trap: adding 10% of 450.","marks":1,"difficulty":"hard","tags":["profit-loss","trap"],"type":"single_choice","options":[{"id":"a","text":"Rs. 500"},{"id":"b","text":"Rs. 520"},{"id":"c","text":"Rs. 550"},{"id":"d","text":"Rs. 560"}],"correctOptionId":"c"},
 {"id":"q10","prompt":"A and B together finish work in 6 days; A alone in 10 days. B alone takes:","explanation":"B rate = 1/6 - 1/10 = (5-3)/30 = 2/30 = 1/15 => 15 days. Trap: 6+10 or 10-6.","marks":1,"difficulty":"hard","tags":["time-work","trap"],"type":"single_choice","options":[{"id":"a","text":"12 days"},{"id":"b","text":"14 days"},{"id":"c","text":"15 days"},{"id":"d","text":"16 days"}],"correctOptionId":"c"},
 {"id":"q11","prompt":"Assertion (A): Average speed for equal distances at x and y km/h is 2xy/(x+y). Reason (R): It is the harmonic mean, not arithmetic mean. Which is correct?","explanation":"Both A and R true and R explains A. Trap: using (x+y)/2 arithmetic mean.","marks":1,"difficulty":"hard","tags":["speed","assertion-reason","trap"],"type":"single_choice","options":[{"id":"a","text":"Both true, R explains A"},{"id":"b","text":"Both true, R not explains A"},{"id":"c","text":"A true, R false"},{"id":"d","text":"A false, R true"}],"correctOptionId":"a"},
 {"id":"q12","prompt":"Numerical: A car travels 240 km at 60 km/h and returns at 40 km/h. Average speed for whole journey is:","explanation":"Equal distances: 2*60*40/(60+40)=48 km/h. Trap: (60+40)/2=50.","marks":1,"difficulty":"hard","tags":["speed","trap"],"type":"single_choice","options":[{"id":"a","text":"45 km/h"},{"id":"b","text":"48 km/h"},{"id":"c","text":"50 km/h"},{"id":"d","text":"52 km/h"}],"correctOptionId":"b"},
 {"id":"q13","prompt":"Scenario: A vessel has 70 L mixture milk:water = 6:1. Water to add to make ratio 4:1 is:","explanation":"Milk=60 L, water=10 L. For 4:1, water needed=60/4=15 L, add 5 L. Trap: 60/4-10=5? yes 5; but some add 10-6. Answer 5 L.","marks":1,"difficulty":"hard","tags":["mixture","scenario"],"type":"single_choice","options":[{"id":"a","text":"3 L"},{"id":"b","text":"4 L"},{"id":"c","text":"5 L"},{"id":"d","text":"6 L"}],"correctOptionId":"c"},
 {"id":"q14","prompt":"Match (one pair swapped): (1) SI (2) CI (3) Perimeter of square (4) Area of circle. Pair: (i) 4a (ii) pi*r^2 (iii) PRT/100 (iv) P(1+R/100)^T-P. Correct option?","explanation":"SI=PRT/100 (iii); CI=P(1+R/100)^T-P (iv); Perimeter square=4a (i); Area circle=pi*r^2 (ii). Trap option b swaps SI/CI.","marks":1,"difficulty":"hard","tags":["matching","trap"],"type":"single_choice","options":[{"id":"a","text":"1-iii,2-iv,3-i,4-ii"},{"id":"b","text":"1-iv,2-iii,3-i,4-ii"},{"id":"c","text":"1-iii,2-iv,3-ii,4-i"},{"id":"d","text":"1-i,2-ii,3-iii,4-iv"}],"correctOptionId":"a"},
 {"id":"q15","prompt":"NOT/EXCEPT: Which is NOT a property of an equilateral triangle?","explanation":"An equilateral triangle has all sides equal, all angles 60°, and 3 lines of symmetry; 'one angle 90°' is false (trap: confusing with right triangle).","marks":1,"difficulty":"hard","tags":["geometry","not-except","trap"],"type":"single_choice","options":[{"id":"a","text":"All sides equal"},{"id":"b","text":"All angles 60 degrees"},{"id":"c","text":"One angle 90 degrees"},{"id":"d","text":"Three lines of symmetry"}],"correctOptionId":"c"},
]

from collections import Counter
c = Counter(q['difficulty'] for q in questions)
assert len(questions)==15, len(questions)
assert c['hard']==8 and c['medium']==4 and c['easy']==3, c

test = {
 "schemaVersion":"1.0",
 "id":"asrb-p1-qa-quant",
 "version":1,
 "title":"Quiz: P1-QA - Quantitative Aptitude (ICAR-ASRB 2026 Prelims)",
 "description":"15-question quiz on Paper-1 Quantitative Aptitude. Difficulty: 8 Hard / 4 Medium / 3 Easy (trap-heavy).",
 "category":"ICAR-ASRB 2026",
 "subject":"Quantitative Aptitude (Preliminary)",
 "difficulty":"medium",
 "durationSeconds":900,
 "passingMarks":10,
 "totalMarks":15,
 "negativeMarking":{"enabled":True,"marks":0.25},
 "shuffleQuestions":False,
 "shuffleOptions":False,
 "scoring":{"mode":"all_or_nothing","wrongOptionPenalty":0.25},
 "language":"en",
 "tags":["icar-asrb-2026","paper-1","quantitative-aptitude","preliminary"],
 "sections":[{"id":"quant","title":"Quantitative Aptitude","questions":questions}]
}

out = os.path.join(Q, 'tests', topic_id + '.json')
os.makedirs(os.path.dirname(out), exist_ok=True)
io.open(out,'w',encoding='utf-8').write(json.dumps(test, indent=2, ensure_ascii=False))
print('written', out)
print('counts:', dict(c))
