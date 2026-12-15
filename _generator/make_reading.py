"""Builds data/reading.json from the text copied off ieltstrainingonline (raw/reading.txt in the scratch folder).

Usage: python -X utf8 -I _generator/make_reading.py <path to reading.txt>
Passage text is taken line by line; only typographic quote marks are tidied. The question groups are
written here by hand (the website prints them as plain lines).
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1]).read_text(encoding='utf-8').split('\n')
OUT = Path(__file__).resolve().parent.parent / 'data' / 'reading.json'


def tidy(s):
    s = s.strip()
    s = s.replace('"', "'")
    s = re.sub(r"(?<=\w)'(?=\w)", '’', s)  # apostrophes inside words
    s = re.sub(r"(?<![\w’.,;:!?)])'", '‘', s)  # opening single quote
    s = s.replace("'", '’')  # the rest close a quote or follow a plural
    return s


def find(text, start=0):
    for i in range(start, len(SRC)):
        if SRC[i].strip() == text:
            return i
    raise SystemExit('not found: ' + text)


def para_block(first, last):
    return [tidy(x) for x in SRC[first:last] if x.strip()]


# Passage 1
a = find("Georgia O'Keeffe")
b = find('Questions 1–7')
p1 = {'n': 1, 'title': tidy("Georgia O'Keeffe"), 'sub': '', 'paras': [{'l': '', 't': t} for t in para_block(a + 1, b)]}

# Passage 2: letter on its own line, then the paragraph
a = find('Adapting to the effects of climate change')
b = find('Questions 14–17')
lines = [x.strip() for x in SRC[a + 1:b] if x.strip()]
paras2 = []
for i in range(0, len(lines), 2):
    assert re.fullmatch(r'[A-F]', lines[i]), lines[i]
    paras2.append({'l': lines[i], 't': tidy(lines[i + 1])})
p2 = {'n': 2, 'title': 'Adapting to the effects of climate change', 'sub': '', 'paras': paras2}

# Passage 3: title, standfirst, then letter + paragraph
a = find('A new role for livestock guard dogs')
b = find('Questions 27–31')
lines = [x.strip() for x in SRC[a + 1:b] if x.strip()]
sub = tidy(lines[0])
lines = lines[1:]
paras3 = []
for i in range(0, len(lines), 2):
    assert re.fullmatch(r'[A-G]', lines[i]), lines[i]
    paras3.append({'l': lines[i], 't': tidy(lines[i + 1])})
p3 = {'n': 3, 'title': 'A new role for livestock guard dogs', 'sub': sub, 'paras': paras3}

# ---------------------------------------------------------------- questions
p1['groups'] = [
    {
        'type': 'notes', 'from': 1, 'to': 7, 'head': 'Questions 1–7',
        'instr': ['Complete the notes below.', 'Choose **ONE WORD ONLY** from the passage for each answer.'],
        'lines': [
            {'k': 'title', 't': 'The life and work of Georgia O’Keeffe'},
            {'k': 'b', 't': 'studied art, then worked as a [[1]] in various places in the USA'},
            {'k': 'b', 't': 'created drawings using [[2]] which were exhibited in New York City'},
            {'k': 'b', 't': 'moved to New York and became famous for her paintings of the city’s [[3]]'},
            {'k': 'b', 't': 'produced a series of innovative close-up paintings of [[4]]'},
            {'k': 'b', 't': 'went to New Mexico and was initially inspired to paint the many [[5]] that could be found there'},
            {'k': 'b', 't': 'continued to paint various features that together formed the dramatic [[6]] of New Mexico for over forty years'},
            {'k': 'b', 't': 'travelled widely by plane in later years, and painted pictures of clouds and [[7]] seen from above'},
        ],
    },
    {
        'type': 'tfng', 'from': 8, 'to': 13, 'head': 'Questions 8–13',
        'instr': ['Do the following statements agree with the information given in Reading Passage 1?'],
        'legend': [
            ['TRUE', 'if the statement agrees with the information'],
            ['FALSE', 'if the statement contradicts the information'],
            ['NOT GIVEN', 'if there is no information on this'],
        ],
        'items': [
            {'n': 8, 't': tidy("Georgia O'Keeffe's style was greatly influenced by the changing fashions in art over the seven decades of her career.")},
            {'n': 9, 't': 'When O’Keeffe finished high school, she had already made her mind up about the career that she wanted.'},
            {'n': 10, 't': 'Alfred Stieglitz first discovered O’Keeffe’s work when she sent some abstract drawings to his gallery in New York City.'},
            {'n': 11, 't': 'O’Keeffe was the subject of Stieglitz’s photographic work for many years.'},
            {'n': 12, 't': 'O’Keeffe’s paintings of the patio of her house in Abiquiú were among the artist’s favourite works.'},
            {'n': 13, 't': 'O’Keeffe produced a greater quantity of work during the 1950s to 1970s than at any other time in her life.'},
        ],
    },
]

p2['groups'] = [
    {
        'type': 'select', 'from': 14, 'to': 17, 'head': 'Questions 14–17',
        'instr': [
            'Reading Passage 2 has six paragraphs, **A–F**.',
            'Which paragraph contains the following information?',
            'Choose the correct letter, **A–F**.',
        ],
        'letters': list('ABCDEF'),
        'items': [
            {'n': 14, 't': 'how a type of plant functions as a natural protection for coastlines'},
            {'n': 15, 't': 'a prediction about how long it could take to stop noticing the effects of climate change'},
            {'n': 16, 't': 'a reference to the fact that a solution is particularly cost-effective'},
            {'n': 17, 't': 'a mention of a technology used to locate areas most in need of intervention'},
        ],
    },
    {
        'type': 'sentences', 'from': 18, 'to': 22, 'head': 'Questions 18–22',
        'instr': ['Complete the sentences below.', 'Choose **ONE WORD ONLY** from the passage for each answer.'],
        'items': [
            {'n': 18, 't': 'The stormwater-management programme in Miami Beach has involved the installation of efficient [[18]].'},
            {'n': 19, 't': 'The construction of [[19]] was the first stage of a project to ensure the success of mangroves in Indonesia.'},
            {'n': 20, 't': 'As a response to rising floodwaters in the Mekong Delta, a not-for-profit organisation has been building houses that can [[20]].'},
            {'n': 21, 't': 'Rising sea levels in Bangladesh have made it necessary to introduce various [[21]] that are suitable for areas of high salt content.'},
            {'n': 22, 't': 'A project in LA has increased the number of [[22]] on the city’s streets.'},
        ],
    },
    {
        'type': 'select', 'from': 23, 'to': 26, 'head': 'Questions 23–26',
        'instr': [
            'Look at the following statements (Questions 23–26) and the list of people below.',
            'Match each statement with the correct person, **A–E**.',
        ],
        'boxTitle': 'List of People',
        'options': {'A': 'Yanira Pineda', 'B': 'Susanna Tol', 'C': 'Elizabeth English', 'D': 'Raisa Chowdhury', 'E': 'Greg Spotts'},
        'letters': list('ABCDE'),
        'items': [
            {'n': 23, 't': 'It is essential to adopt strategies which involve and help residents of the region.'},
            {'n': 24, 't': 'Interventions which reduce heat are absolutely vital for our survival in this location.'},
            {'n': 25, 't': 'More work will need to be done in future decades to deal with the impact of rising water levels.'},
            {'n': 26, 't': 'The number of locations requiring action to adapt to flooding has grown in recent years.'},
        ],
    },
]

p3['groups'] = [
    {
        'type': 'select', 'from': 27, 'to': 31, 'head': 'Questions 27–31',
        'instr': [
            'Reading Passage 3 has seven paragraphs, **A–G**.',
            'Which paragraph contains the following information?',
            'Choose the correct letter, **A–G**.',
            '**NB** You may use any letter more than once.',
        ],
        'letters': list('ABCDEFG'),
        'items': [
            {'n': 27, 't': 'an example of how one predator has been protected by the introduction of livestock guard dogs'},
            {'n': 28, 't': 'an optimistic suggestion about the possible positive developments in the use of livestock guard dogs'},
            {'n': 29, 't': 'a description of how the methods used by livestock guard dogs help to keep predators away'},
            {'n': 30, 't': 'claims by different academics that the use of livestock guard dogs is a successful way of protecting farmers’ herds'},
            {'n': 31, 't': 'a reference to how livestock guard dogs gain their skills'},
        ],
    },
    {
        'type': 'select', 'from': 32, 'to': 36, 'head': 'Questions 32–36',
        'instr': [
            'Look at the following statements (Questions 32–36) and the list of people below.',
            'Match each statement with the correct person, **A–E**.',
        ],
        'boxTitle': 'List of People',
        'options': {'A': 'Dan Macon', 'B': 'Silvia Ribeiro', 'C': 'Linda van Bommel', 'D': 'Julie Young', 'E': 'Bethany Smith'},
        'letters': list('ABCDE'),
        'items': [
            {'n': 32, 't': 'The use of guard dogs may save the lives of both livestock and wild animals.'},
            {'n': 33, 't': 'Claims of a change in behaviour from those using livestock guard dogs may not be totally accurate.'},
            {'n': 34, 't': 'There may be negative results if the use of livestock guard dogs is not sufficiently widespread.'},
            {'n': 35, 't': 'Livestock guard dogs are the best way of protecting farm animals, as long as the dogs are appropriately handled.'},
            {'n': 36, 't': 'Teaching a livestock guard dog how to do its work needs a different focus from teaching a house guard dog.'},
        ],
    },
    {
        'type': 'summary', 'from': 37, 'to': 40, 'head': 'Questions 37–40',
        'instr': ['Complete the summary below.', 'Choose **ONE WORD ONLY** from the passage for each answer.'],
        'title': 'Unintended ecological effects of using guard dogs',
        'text': 'In Namibia, livestock guard dogs have been used to protect domestic animals from attacks by cheetahs. This has led to a rise in the deaths of other predators, particularly [[37]]. In addition, it has been suggested that the dogs could have [[38]] which may affect other species, and that they may reduce the amount of [[39]] available to certain wild animals. On the other hand, these dogs may help birds by protecting their nests. These might otherwise be threatened by predators such as [[40]].',
    },
]

OUT.write_text(json.dumps({'passages': [p1, p2, p3]}, ensure_ascii=False, indent=1), encoding='utf-8')
print('written', OUT)
for p in (p1, p2, p3):
    print(p['n'], p['title'], len(p['paras']), 'paragraphs')
