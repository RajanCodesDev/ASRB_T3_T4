# -*- coding: utf-8 -*-
"""Generate a consolidated Prelims Paper-I subjects, pattern and syllabus PDF."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docgen import build_pdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(
    ROOT,
    "ICAR_ASRB_2026_COMPLETE_PREPARATION",
    "03_OFFICIAL_SYLLABUS",
    "Common_Preliminary",
    "Prelims_Subjects_Pattern_And_Syllabus.pdf",
)

TITLE = "Prelims Paper-I: Subjects, Pattern and Syllabus (T-3 & T-4)"
SUBTITLE = (
    "ICAR-ASRB Centralized Combined Examination 2026 | Research status as on 20 December 2026 | "
    "Based on the official syllabus OM dated 28.09.2026 and notification dated 11.11.2026"
)

blocks = [
    ("callout", "**Quick answer:** Preliminary Examination (Paper-I) is one common qualifying CBT paper for T-3 and T-4: "
                "**100 questions, 100 marks, 60 minutes**, with four sections of **25 questions each** - "
                "General Knowledge, General English, Quantitative Aptitude and General Agriculture. "
                "Each correct answer gives **+1**; each wrong answer deducts **0.25**."),
    ("h1", "1. Prelims at a glance"),
    ("table", [
        ["Item", "Details"],
        ["Stage", "Paper-I Preliminary Examination (qualifying paper, common to T-3 and T-4)"],
        ["Mode", "Computer Based Test (CBT), objective multiple-choice questions"],
        ["Questions", "100 questions (25 per section)"],
        ["Marks", "100 marks (1 mark per question)"],
        ["Duration", "1 hour (60 minutes)"],
        ["Correct answer", "+1 mark"],
        ["Wrong answer", "-0.25 mark (negative marking)"],
        ["Unattempted", "0 marks"],
        ["Rounding", "No rounding off of fractions of marks"],
        ["Language", "English and Hindi, EXCEPT General English, which is in English only"],
        ["Role", "Qualifying + shortlisting for Mains; not added to final merit"],
        ["Prelims date", "February 2027 (TENTATIVE); exact date NOT ANNOUNCED"],
    ], [1.05, 4.0], 8.4),
    ("h2", "Section-wise pattern"),
    ("table", [
        ["Section", "Subject", "Questions", "Marks", "Correct", "Wrong"],
        ["1", "General Knowledge", "25", "25", "+1", "-0.25"],
        ["2", "General English", "25", "25", "+1", "-0.25"],
        ["3", "Quantitative Aptitude", "25", "25", "+1", "-0.25"],
        ["4", "General Agriculture", "25", "25", "+1", "-0.25"],
        ["Total", "Paper-I", "100", "100", "+1", "-0.25"],
    ], [0.65, 2.25, 0.85, 0.7, 0.7, 0.7], 8.3),
    ("h2", "Minimum qualifying marks in Prelims"),
    ("table", [
        ["Category", "Minimum qualifying marks"],
        ["Unreserved (UR)", "30% (30 / 100)"],
        ["EWS / OBC", "25% (25 / 100)"],
        ["SC / ST / PwBD", "20% (20 / 100)"],
    ], [2.0, 2.0], 8.3),
    ("bullets", [
        "Clearing the minimum qualifying marks is necessary but does not by itself guarantee shortlisting; the actual cut-off may be higher.",
        "Shortlisting for Mains is in the ratio of **1:15** of the vacancies of each functional group, category-wise, on the basis of Prelims marks / normalized marks.",
        "Prelims is qualifying only. Final merit is based on Mains Paper-II.",
    ]),
    ("pagebreak",),

    ("h1", "2. General Knowledge (25 questions)"),
    ("h2", "Official scope"),
    ("callout", "Questions in this component will be aimed at testing the candidate's general awareness of the environment around him/her "
                "and its application to society. Questions will also be designed to test knowledge of current events and of such matters "
                "of everyday observation and experience in their scientific aspect as may be expected of any person of graduate level. "
                "The test will also include questions relating to India and its neighbouring countries especially pertaining to "
                "**History, Culture, Geography, Economic Science, General Policy & Scientific Research**."),
    ("h2", "What to prepare"),
    ("small", "The official syllabus gives a broad scope, not a fixed chapter list. The breakdown below is a preparation map derived from that scope."),
    ("table", [
        ["Preparation area", "Topics to cover"],
        ["Current affairs", "National and international current events; major developments in policy, economy, science and technology; "
                           "issues in the news; static GK linked to current events."],
        ["India and neighbours", "Neighbouring countries, their geography, relations with India, and important regional developments."],
        ["History", "Indian history and important world history themes relevant to a graduate-level general awareness test."],
        ["Culture", "Indian art, culture, heritage, festivals, traditions, literature and important cultural institutions."],
        ["Geography", "India and world geography: physical, climate, rivers, soils, resources, population, agriculture and maps."],
        ["Economic Science", "Basic economic concepts, Indian economy, budgeting, banking, inflation, trade, agriculture economy and current economic issues."],
        ["General Policy", "Indian polity, Constitution, governance, institutions, government schemes and public policy."],
        ["Scientific Research", "Everyday science, scientific discoveries and inventions, space, defence, health, energy, environment and technology."],
        ["Environment and society", "Environment around you, ecology, pollution, climate change, biodiversity and their application to society."],
    ], [1.35, 3.9], 8.0),
    ("note", "The official General Knowledge syllabus does not prescribe a closed list of books or fixed sub-units. Prepare from the broad areas above, "
             "with special attention to current events and India's neighbourhood."),

    ("h1", "3. General English (25 questions)"),
    ("h2", "Official scope"),
    ("callout", "Candidates' ability to understand correct English, his/her basic comprehension and writing ability, etc. would be tested."),
    ("h2", "What to prepare"),
    ("small", "The official syllabus does not list individual grammar units. The following is a practical preparation breakdown based on the official scope."),
    ("table", [
        ["Preparation area", "Topics to cover"],
        ["Grammar and correct usage", "Tenses; subject-verb agreement; articles; prepositions; pronouns; adjectives and adverbs; conjunctions; "
                                    "modals; conditionals; active and passive voice; direct and indirect speech; non-finite verbs; "
                                    "parallelism; modifiers; common grammatical errors."],
        ["Vocabulary", "Synonyms and antonyms; one-word substitution; idioms and phrases; spellings; homonyms and homophones; "
                       "phrasal verbs; word usage; fill-in-the-blank vocabulary."],
        ["Reading comprehension", "Unseen passages; main idea; factual and inferential questions; vocabulary in context; author's purpose and tone; "
                                 "summary and conclusion questions."],
        ["Sentence structure", "Error spotting; sentence correction and improvement; para jumbles; sentence rearrangement; "
                              "cloze tests; coherence and conciseness."],
        ["Writing ability (objective usage)", "Correct expression, clarity, logical flow and appropriate word choice as tested through MCQs."],
    ], [1.45, 3.8], 8.0),
    ("note", "General English is the only Prelims section set in English only. There is no separate descriptive writing paper in Prelims."),
    ("pagebreak",),

    ("h1", "4. Quantitative Aptitude (25 questions)"),
    ("h2", "Official syllabus - grouped for study"),
    ("table", [
        ["Study group", "Official topics"],
        ["Number system and arithmetic", "Computation of whole numbers, decimals, fractions and relationships between numbers; Percentage; "
                                        "Ratio & Proportion; Square Roots; Averages; Interest; Profit and Loss; Discount; "
                                        "Partnership Business; Mixture and Alligation; Time and Distance; Time & Work."],
        ["Algebra", "Basic algebraic identities of School Algebra; Elementary Surds; Graphs of Linear Equations."],
        ["Geometry", "Triangle and its various kinds of centres; Congruence and similarity of triangles; Circle and its chords; tangents; "
                     "angles subtended by chords of a circle; common tangents to two or more circles; Triangle; Quadrilateral; "
                     "Regular Polygons; Circle."],
        ["Mensuration", "Right Prism; Right Circular Cone; Right Circular Cylinder; Sphere; Hemispheres; Rectangular Parallelepiped; "
                        "Regular Right Pyramid with triangular or square base."],
        ["Trigonometry", "Trigonometric ratios; Degree and Radian Measures; Standard Identities; Complementary angles; Heights and Distances."],
        ["Data interpretation", "Histogram; Frequency Polygon; Bar Diagram; Pie Chart; etc."],
    ], [1.35, 3.9], 8.0),
    ("h2", "What to focus on while preparing"),
    ("bullets", [
        "Build speed and accuracy in arithmetic topics first: percentage, ratio, averages, profit and loss, interest, time-work, time-distance, mixture and alligation.",
        "Practise algebra and geometry regularly; memorise standard identities, circle properties, triangle centres and mensuration formulae.",
        "Learn trigonometric ratios, standard identities and height-distance problems.",
        "Practise reading and interpreting tables, bar diagrams, pie charts, histograms and frequency polygons quickly.",
    ]),
    ("note", "The list above covers the official Quantitative Aptitude syllabus wording, reorganised into study groups for convenience."),
    ("pagebreak",),

    ("h1", "5. General Agriculture (25 questions)"),
    ("h2", "Official syllabus - grouped into study blocks"),
    ("h3", "Block A - Agro-ecosystems, agronomy and natural resources"),
    ("bullets", [
        "Agro-ecosystems",
        "Agronomic principles and practices; Agro-meteorology",
        "Dryland Farming; Agroforestry",
        "Soil Testing and Fertility Management",
        "Integrated Farming Systems",
        "Climate Change and its impact on Indian agriculture",
    ]),
    ("h3", "Block B - Crops and plant sciences"),
    ("bullets", [
        "Diversity of Cereal Crops, Pulses, Oilseeds, Forage Crops and Horticultural Crops",
        "Principles of Plant Breeding",
        "Seed Production",
        "Tissue Culture and Plant Propagation Techniques",
        "Major diseases and their management of selected crop plants: Rice, Wheat, Maize, Sugarcane, Potato, Citrus and Papaya",
        "Weeds and their management",
    ]),
    ("h3", "Block C - Animal science and fisheries"),
    ("bullets", [
        "Concept of Animal Breeding; Animal Cloning",
        "Basics of Animal Health",
        "Animal Production: Livestock, Poultry, Duckery and small ruminants",
        "Beekeeping",
        "Fisheries: Freshwater and Marine fish resources",
    ]),
    ("h3", "Block D - Farm machinery, ICT and agri-business"),
    ("bullets", [
        "Farm Machinery; Agri-energy",
        "Ergonomics and women-friendly equipment",
        "Post-Harvest Technology",
        "Information and Communication Technologies in agriculture",
        "Agri-business; Socio-economic aspects of agriculture and allied sectors",
        "Types and systems of farming and factors affecting them",
        "Agricultural price policy; Crop Insurance",
    ]),
    ("h3", "Block E - Institutions, extension and policy"),
    ("bullets", [
        "Role of ICAR, NAARM and Agricultural Universities in Indian agriculture",
        "Indigenous Knowledge Systems in Agriculture",
        "Role of Krishi Vigyan Kendras (KVKs) in dissemination of agricultural technologies",
        "Non-Government Organization (NGO) and self-help group approach for rural development",
        "Human Resource Development in Agricultural Research",
        "Role of co-operatives in agricultural economy",
        "New Education Policy 2020",
    ]),
    ("h3", "Block F - Agriculture regulation and authorities"),
    ("bullets", [
        "Seed Act, 1966",
        "Protection of Plant Varieties and Farmers' Rights Act, 2001",
        "Biodiversity Act, 2002 & its amendment 2023",
        "Insecticide Act, 1968",
        "Plant Quarantine (Order), 2003",
        "National Biodiversity Authority",
        "Protection of Plant Varieties & Farmers' Rights Authority (PPV&FR Authority)",
        "Directorate of Plant Protection, Quarantine & Storage (DPPQ&S)",
    ]),
    ("h3", "Block G - International organisations"),
    ("bullets", [
        "CIMMYT, IRRI, ICRISAT, IITA, CIAT, IWMI and ICARDA",
    ]),
    ("note", "The official PDF text layer contains minor OCR typos (for example, 'Argo-Meteorology' and 'DPV & FR Authority'). "
             "The standard readings are Agro-Meteorology and PPV&FR Authority. The official English PDF remains authoritative."),

    ("h1", "6. One-page preparation checklist"),
    ("table", [
        ["Section", "What to prepare first", "Key practice"],
        ["General Knowledge", "Current affairs + India and neighbours + core static areas (history, culture, geography, economy, policy, science).",
         "Daily current-affairs revision; short notes; MCQ practice."],
        ["General English", "Grammar rules, vocabulary and reading comprehension.",
         "Daily 20-30 MCQs; at least 2 comprehension passages; error-spotting and sentence correction."],
        ["Quantitative Aptitude", "Arithmetic first, then algebra, geometry, mensuration, trigonometry and data interpretation.",
         "Timed topic practice; formula revision; mock tests."],
        ["General Agriculture", "All seven blocks above, especially crops, plant protection, animal science, farm machinery, institutions, laws and international organisations.",
         "NCERT/ICAR-level basics; short notes; section-wise MCQs."],
    ], [1.15, 2.55, 1.55], 7.8),
    ("h2", "Status of key facts"),
    ("table", [
        ["Fact", "Status"],
        ["Prelims pattern, subjects, questions, marks, duration, negative marking", "OFFICIALLY CONFIRMED"],
        ["Qualifying percentages and 1:15 shortlisting", "OFFICIALLY CONFIRMED (notification)"],
        ["Preliminary CBT month: February 2027", "TENTATIVE"],
        ["Exact Prelims date, shift, reporting time and gate timing", "NOT ANNOUNCED"],
        ["Mains date", "NOT ANNOUNCED"],
    ], [3.2, 1.85], 8.0),
    ("small", "Sources: ICAR OM F. No. TS-19(6)/2024-Estt.IV (E-332924) dated 28.09.2026 (Scheme & Syllabus, Annexure-I and Annexure-II, pages 2-5); "
              "ASRB Notification F. No. 2(2)/2025-Exam dated 11.11.2026 and notices dated 17.12.2026 and 18.12.2026. "
              "This is an offline preparation compilation, not an official ASRB publication. In case of any difference, the official documents prevail."),
]

if __name__ == "__main__":
    path = build_pdf(OUT, TITLE, blocks, subtitle=SUBTITLE, cover=True)
    print("WROTE", path)
