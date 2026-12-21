# -*- coding: utf-8 -*-
import os, sys, io, json, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
RES = os.path.join(Q, 'results')
os.makedirs(RES, exist_ok=True)

# derived from ExamForge export (attempt 43b2b7ca, submitted 2026-12-21T18:33:35Z)
rows = [
 (1,'a','b',False), (2,'a','a',True), (3,'b','b',True), (4,'a','a',True),
 (5,'b','b',True), (6,'b','b',True), (7,'b','b',True), (8,'c','c',True),
 (9,'b','b',True), (10,'a','a',True), (11,'b','b',True), (12,'b','b',True),
 (13,'a','a',True), (14,'b','b',True), (15,'c','a',False),
]
res = {
  "topic_id": "GA-P01",
  "topic_title": "Ecology and its relevance to man, natural resources, sustainable management and conservation",
  "date": "2026-12-21",
  "total_questions": 15,
  "attempted": 15,
  "correct": 13,
  "score_percent": 83.33,
  "time_taken_minutes": 5.7,
  "answers": [{"q":q,"your_answer":y,"correct_answer":c,"correct":ok,
               "note": ("confused Remote Sensing with an implement" if q==1 else ("confused climate conventions with NATO/ASEAN" if q==15 else ""))}
              for (q,y,c,ok) in rows],
  "weak_points": [
    "Ecosystem analysis tools: confused Remote Sensing with farm implements like Harrow (q1).",
    "Climate change conventions: confused with unrelated bodies (NATO/ASEAN) instead of UNFCCC/Paris Agreement/Kyoto Protocol (q15)."
  ],
  "next_revision_date": "2026-12-29"
}
io.open(os.path.join(RES,'GA-P01.json'),'w',encoding='utf-8').write(json.dumps(res,indent=2,ensure_ascii=False))
print('result file written')
print(json.dumps(res,indent=2,ensure_ascii=False)[:400])
