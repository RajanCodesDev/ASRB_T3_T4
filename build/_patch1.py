# -*- coding: utf-8 -*-
import io
p = r'build\gen_study_material.py'
s = io.open(p, encoding='utf-8').read()
rep = {
"23. Highest peak in India: K2 (in POK-administered Gilgit-Baltistan; domestically recognised); Kangchenjunga is the highest in India proper (Sikkim).": "23. Kangchenjunga (Sikkim) is the highest peak located in India; K2 lies in the Pakistan-administered part of Jammu & Kashmir.",
"32. Ramsar sites in India: 90+ (as of 2025-26; check current number); first two: Chilika and Keoladeo (1981).": "32. Ramsar sites in India: 90+ (the number keeps increasing; check the current figure); the first two were Chilika and Keoladeo (1981).",
"61. Rice: kharif (also rabi in some areas); India largest producer of rice and wheat? India is second in wheat, first in milk, pulses, jute, spices; largest producer and consumer of pulses.": "61. Rice: kharif (also rabi in some areas); India is the largest producer of milk, pulses and jute (and a leading producer of spices), and the second-largest producer of rice, wheat, sugarcane, groundnut and fruits & vegetables.",
"64. Sorghum (jowar), pearl millet (bajra), finger millet (ragi - ragi is a rabi/kharif crop in Karnataka), small millets: Nutri-cereals; International Year of Millets 2023.": "64. Sorghum (jowar), pearl millet (bajra), finger millet (ragi) and small millets are Nutri-cereals; 2023 was the International Year of Millets.",
"71. Horticulture: India second in fruits and vegetables; mango (ANDHRA? UP largest? - check), banana, citrus, apple, grape; potato (UP largest), tomato, onion, cauliflower, cabbage.": "71. Horticulture: India is second in fruits and vegetables; major fruits are mango, banana, citrus, apple and grape; major vegetables are potato (Uttar Pradesh is the largest producer), tomato, onion, cauliflower and cabbage.",
"72. Coconut: Kerala largest; groundnut? no. Arecanut, rubber (Kerala), cocoa, cashew (Maharashtra/Goa/Kerala), spice (black pepper - Kerala, cardamom, turmeric - Telangana/AP, chilli - AP).": "72. Plantation and spice crops: coconut (Kerala largest), arecanut, rubber (Kerala), cocoa, cashew (Maharashtra), black pepper and cardamom (Kerala), turmeric and chilli (Andhra Pradesh/Telangana region).",
"101. CRISPR-Cas9: guide RNA + Cas9 nuclease; genome editing; India's first genome-edited rice (DRR Dhan 100? - check current status); GM mustard DMH-11 (GEAC approved 2022).": "101. CRISPR-Cas9: guide RNA + Cas9 nuclease; genome editing. GM mustard DMH-11 received GEAC environmental-release approval in 2022.",
"130. Lac culture: Kerria lacca; kusum, palas, ber hosts; Ranchi (ICAR-IINRG); lac is the only animal of commercial importance? (insect resin).": "130. Lac culture: Kerria lacca; kusum, palas and ber are host trees; ICAR-IINRG is at Ranchi; lac is a natural resin secreted by the insect.",
"138. Food processing: canning, drying (sun, cabinet, spray, freeze), pasteurisation (HTST 72 C/15 s), UHT (135-150 C/1-2 s), irradiation (gamma, max 10 kGy? - check), HACCP, FSSAI.": "138. Food processing: canning, drying (sun, cabinet, spray, freeze), pasteurisation (HTST 72 C/15 s), UHT (135-150 C/1-2 s), irradiation (gamma), HACCP, FSSAI.",
"141. ICAR: established 1929 (as Imperial Council of Agricultural Research), rechristened ICAR in 1947? - check; headquartered at Krishi Bhawan, New Delhi; Department of Agricultural Research and Education (DARE) since 1973.": "141. ICAR: established in 1929 as the Imperial Council of Agricultural Research, renamed the Indian Council of Agricultural Research in 1947; headquartered at Krishi Bhawan, New Delhi; the Department of Agricultural Research and Education (DARE) has been its administrative department since 1973.",
"143. KVK: started 1974 (Punjab Agricultural University, Ferozepur? - first KVK at Jalandhar? verify), mandates: technology assessment, refinement, demonstration (FLDs), training, extension, SAUs collaboration; funded by ICAR through ZPDs.": "143. KVK: the first KVKs were established in 1974; mandates are technology assessment, refinement, demonstration (FLDs), training and extension in collaboration with SAUs; funded by ICAR through ZPDs.",
}
for a, b in rep.items():
    if a not in s:
        print('MISSING:', a[:60])
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('patched')
