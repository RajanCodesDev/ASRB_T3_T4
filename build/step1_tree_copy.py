import os, shutil, sys, json, time
sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\Users\shive\Desktop\AsrbT3_T4'
REPO = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION')
INC = os.path.join(ROOT, '_research', 'incoming')

DIRS = [
 '01_OFFICIAL_NOTIFICATIONS/T3_Notification',
 '01_OFFICIAL_NOTIFICATIONS/T4_Notification',
 '01_OFFICIAL_NOTIFICATIONS/Combined_Notification',
 '01_OFFICIAL_NOTIFICATIONS/Corrigendum',
 '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates',
 '02_EXAM_DATES_AND_TIMINGS/T3_Exam_Schedule',
 '02_EXAM_DATES_AND_TIMINGS/T4_Exam_Schedule',
 '02_EXAM_DATES_AND_TIMINGS/Admit_Card',
 '02_EXAM_DATES_AND_TIMINGS/Exam_Day_Instructions',
 '03_OFFICIAL_SYLLABUS/T3',
 '03_OFFICIAL_SYLLABUS/T4',
 '03_OFFICIAL_SYLLABUS/Common_Preliminary',
 '03_OFFICIAL_SYLLABUS/Functional_Groups',
 '03_OFFICIAL_SYLLABUS/Hindi_Syllabus',
 '03_OFFICIAL_SYLLABUS/English_Syllabus',
 '04_EXAM_PATTERN_AND_MARKING/T3',
 '04_EXAM_PATTERN_AND_MARKING/T4',
 '04_EXAM_PATTERN_AND_MARKING/Comparison',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T3/Preliminary',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T3/Mains',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T3/Year_Wise',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T4/Preliminary',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T4/Mains',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/T4/Year_Wise',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations',
 '05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations',
 '06_OFFICIAL_ANSWER_KEYS/T3',
 '06_OFFICIAL_ANSWER_KEYS/T4',
 '06_OFFICIAL_ANSWER_KEYS/Combined_Examinations',
 '07_PYQ_ANALYSIS/Topic_Frequency',
 '07_PYQ_ANALYSIS/Repeated_Questions',
 '07_PYQ_ANALYSIS/Important_Topics',
 '07_PYQ_ANALYSIS/Difficulty_Analysis',
 '08_STUDY_MATERIAL/General_Knowledge',
 '08_STUDY_MATERIAL/General_English',
 '08_STUDY_MATERIAL/Quantitative_Aptitude',
 '08_STUDY_MATERIAL/General_Agriculture',
 '08_STUDY_MATERIAL/T3_Technical',
 '08_STUDY_MATERIAL/T4_Technical',
 '08_STUDY_MATERIAL/Revision_Notes',
 '09_PRACTICE_QUESTIONS/Preliminary_MCQ',
 '09_PRACTICE_QUESTIONS/T3_Mains_MCQ',
 '09_PRACTICE_QUESTIONS/T4_Mains_MCQ',
 '09_PRACTICE_QUESTIONS/Mock_Tests',
 '09_PRACTICE_QUESTIONS/Answer_Explanations',
 '10_30_DAY_STUDY_PLAN/Daily_Timetable',
 '10_30_DAY_STUDY_PLAN/T3_Preparation',
 '10_30_DAY_STUDY_PLAN/T4_Preparation',
 '10_30_DAY_STUDY_PLAN/Revision_Strategy',
 '10_30_DAY_STUDY_PLAN/Exam_Strategy',
 '11_TRACKERS_AND_DASHBOARD',
 '12_SOURCE_REGISTER',
 '13_FINAL_REPORT',
]
if os.path.exists(REPO):
    shutil.rmtree(REPO)
for d in DIRS:
    os.makedirs(os.path.join(REPO, d), exist_ok=True)

def cp(src, dst):
    s = os.path.join(INC, src)
    d = os.path.join(REPO, dst)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copyfile(s, d)
    return d

copies = {
 'asrb_notif_66.pdf': '01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11.pdf',
 'asrb_notif_3b.pdf': '01_OFFICIAL_NOTIFICATIONS/Combined_Notification/ASRB_2026_Notification_2026-11-11_HomePageCopy_with_Cover.pdf',
 'asrb_doc_9667.pdf': '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Application_Extension_2026-12-17.pdf',
 'asrb_notif_f9.pdf': '01_OFFICIAL_NOTIFICATIONS/Recruitment_Updates/ASRB_2026_Notice_Fisheries_Eligibility_2026-12-18.pdf',
 'T3T4_Syllabus_English.pdf': '03_OFFICIAL_SYLLABUS/English_Syllabus/T3T4_Syllabus_Official_English_2026.pdf',
 'T3T4_Syllabus_Hindi.pdf': '03_OFFICIAL_SYLLABUS/Hindi_Syllabus/T3T4_Syllabus_Official_Hindi_2026.pdf',
}
for s, d in copies.items():
    cp(s, d)
# same official syllabus is applicable to both posts -> copies under post folders with convention names
cp('T3T4_Syllabus_English.pdf', '03_OFFICIAL_SYLLABUS/T3/T3_Syllabus_Official_2026.pdf')
cp('T3T4_Syllabus_English.pdf', '03_OFFICIAL_SYLLABUS/T4/T4_Syllabus_Official_2026.pdf')
# historical official notice (2016) - related exam
cp('crida_t3_2016_notice.pdf', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Related_ICAR_Examinations/ASRB_2016_Notice_T3_Common_Written_Exam_2016-06-02.pdf')
# 2016 paper + key scan split from helpBIOTECH hosted 20-page scan
import pymupdf
src = pymupdf.open(os.path.join(INC, 'helpbiotech_t3_2016_paper_keys.pdf'))
print('scan pages', len(src))
# question-paper pages: 1-18 ; answer key: 19-20
q = pymupdf.open(); q.insert_pdf(src, from_page=0, to_page=17)
q.save(os.path.join(REPO, '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_CCIITA_Question_Paper_Scan_UnofficialHost.pdf'))
k = pymupdf.open(); k.insert_pdf(src, from_page=18, to_page=19)
k.save(os.path.join(REPO, '06_OFFICIAL_ANSWER_KEYS/T3/ASRB_Official_Answer_Key_2016_T3_PartI_Scan_UnofficialHost.pdf'))
# third-party reconstruction
cp('agridots_t3_2016.pdf', '05_PREVIOUS_YEAR_QUESTION_PAPERS/Combined_Examinations/T3_2016_Paper_Reconstruction_With_Key_AgriDots_ThirdParty.pdf')
print('copied', len(copies) + 5)
