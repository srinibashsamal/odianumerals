"""
constants.py
===========

Odia numbers, names, and traditional counting systems.

This file collects commonly used data related to Odia numerals in one place.
It includes how numbers are written in Odia, how they are pronounced, and how
large numbers are traditionally named using the Barnabodha system.

What you'll find here
---------------------
• Odia digit symbols (୦–୯) and their English equivalents (0-9)
• Cardinal number names (0-100) in:
  - Odia script
  - Standard Romanization (ISO 15919)
  - Simple Roman (easy-to-type) form
• Common modern units like ଶହ (ଶତ), ହଜାର (ସହସ୍ର), ଲକ୍ଷ, କୋଟି
• Traditional large-number names used in Barnabodha
• Approximate English meanings for reference
• Words used for decimals
• Ordinal numbers (first, second, third, etc.)
• Commonly used (as well as obsolete) fractions such as half, quarter, three-quarters, five-quarters, etc.

How this module is meant to be used
-----------------------------------
This is a data-only module. It doesn't perform any calculations by itself.
Other parts of the project (like number-to-word converters, Odia digit
formatters, or transliteration tools) can import and use this data as needed.

Sources
-------
- Odia Barnabodha
  https://www.odiaportal.in/2015/09/Download-Chhabila-Madhu-Barnabodha-Odia-eBook-PDF.html
- Wikipedia (Odia Numerals)
  https://en.wikipedia.org/wiki/Odia_numerals
- Learn Oriya Blog
  https://learnoriya.blogspot.com/2012/03/english-number-system-in-oriya-language.html

Compiled & curated by: Srinibash Samal
"""

# ---------------------------------------------------------------------
# Odia Digit Symbols (0–9)
# ---------------------------------------------------------------------

ODIA_DIGITS = {
    "0": "୦",
    "1": "୧",
    "2": "୨",
    "3": "୩",
    "4": "୪",
    "5": "୫",
    "6": "୬",
    "7": "୭",
    "8": "୮",
    "9": "୯",
}

# Reverse mapping: Odia digit → English digit
ENG_DIGITS = {odia: eng for eng, odia in ODIA_DIGITS.items()}

# ---------------------------------------------------------------------
# Odia Cardinal Numbers (0–100)
# Format:
# number -> (Odia Script, Standard Romanization, Simplified Romanization)
# ---------------------------------------------------------------------
NUM_DATA = {
    0: ("ଶୂନ", "śūna", "suna"),
    # 0: ("ଶୂନ୍ୟ", "śūnya", "sunya"),
    1: ("ଏକ", "ēka", "ek"),
    2: ("ଦୁଇ", "dui", "dui"),
    3: ("ତିନି", "tini", "tini"),
    4: ("ଚାରି", "cāri", "chari"),
    5: ("ପାଞ୍ଚ", "pāñca", "pancha"),
    6: ("ଛଅ", "cha'a", "chha"),
    7: ("ସାତ", "sāta", "sata"),
    8: ("ଆଠ", "āṭha", "atha"),
    9: ("ନଅ", "na'a", "naa"),
    10: ("ଦଶ", "daśa", "dasha"),
    11: ("ଏଗାର", "ēgāra", "egar"),
    12: ("ବାର", "bāra", "bara"),
    13: ("ତେର", "tēra", "tera"),
    14: ("ଚଉଦ", "cauda", "chauda"),
    15: ("ପନ୍ଦର", "pandara", "pandara"),
    16: ("ଷୋହଳ", "ṣōhaḷa", "sohala"),
    17: ("ସତର", "satara", "satara"),
    18: ("ଅଠର", "aṭhara", "athara"),
    19: ("ଉଣେଇଶି", "uṇēiśi", "unaisha"),
    20: ("କୋଡ଼ିଏ", "koṛiē", "kodiye"),
    21: ("ଏକୋଇଶି", "ēkōiśi", "ekoishi"),
    22: ("ବାଇଶି", "bāiśi", "baishi"),
    23: ("ତେଇଶି", "tēiśi", "teishi"),
    24: ("ଚବିଶି", "cabiśi", "chabishi"),
    25: ("ପଚିଶି", "paciśi", "pachishi"),
    26: ("ଛବିଶି", "chabiśi", "chhabishi"),
    27: ("ସତେଇଶି", "satēiśi", "sataishi"),
    28: ("ଅଠେଇଶି", "aṭhēiśi", "athaishi"),
    29: ("ଅଣତିରିଶି", "aṇatiriśi", "anatirishi"),
    30: ("ତିରିଶି", "tiriśi", "tirishi"),
    # 30: ("ତିରିଶ", "tiriśa", "tirisha"),
    31: ("ଏକତିରିଶି", "ēkatiriśi", "ektirishi"),
    32: ("ବତିଶି", "batiśi", "batishi"),
    33: ("ତେତିଶି", "tētiśi", "tetishi"),
    34: ("ଚଉତିରିଶି", "cautiriśi", "chautirishi"),
    35: ("ପଞ୍ଚତିରିଶି", "pañcatiriśi", "panchatirishi"),
    # 35: ("ପଇଁତିରିଶି", "pa'im̐tiriśi", "paintirishi"),
    36: ("ଛତିଶି", "chatiśi", "chhatishi"),
    37: ("ସଇଁତିରିଶି", "sa'im̐tiriśi", "saintirishi"),
    38: ("ଅଠତିରିଶି", "aṭhatiriśi", "athatirishi"),
    39: ("ଅଣଚାଳିଶି", "aṇacāḷiśi", "anachalishi"),
    40: ("ଚାଳିଶି", "cāḷiśi", "chalishi"),
    # 40: ("ଚାଳିଶ", "cāḷiśa", "chalisha"),
    41: ("ଏକଚାଳିଶି", "ekacāḷiśi", "ekchalishi"),
    42: ("ବୟାଳିଶି", "baẏāḷiśi", "bayalishi"),
    43: ("ତେୟାଳିଶି", "tēẏāḷiśi", "teyalishi"),
    44: ("ଚଉରାଳିଶି", "caurāḷiśi", "chauralishi"),
    45: ("ପଞ୍ଚଚାଳିଶି", "pañcacāḷiśi", "panchachalishi"),
    46: ("ଛୟାଳିଶି", "chaẏāḷiśi", "chayalishi"),
    47: ("ସତଚାଳିଶି", "satacāḷiśi", "satachalishi"),
    48: ("ଅଠଚାଳିଶି", "aṭhacāḷiśi", "athachalishi"),
    49: ("ଅଣଚାଶ", "aṇacāśa", "anachasha"),
    50: ("ପଚାଶ", "pacāśa", "pachasha"),
    51: ("ଏକାବନ", "ēkābana", "ekaban"),
    52: ("ବାଉନ", "bāuna", "bauna"),
    53: ("ତେପନ", "tēpana", "tepana"),
    54: ("ଚଉବନ", "caubana", "chaubana"),
    55: ("ପଞ୍ଚାବନ", "pañcābana", "panchabana"),
    56: ("ଛପନ", "chapana", "chhapana"),
    57: ("ସତାବନ", "satābana", "satabana"),
    58: ("ଅଠାବନ", "aṭhābana", "athabana"),
    59: ("ଅଣଷଠି", "aṇaṣaṭhi", "anashathi"),
    60: ("ଷାଠିଏ", "ṣāṭhiē", "shathiye"),
    61: ("ଏକଷଠି", "ēkaṣaṭhi", "ekashathi"),
    62: ("ବାଷଠି", "bāṣaṭhi", "bashathi"),
    63: ("ତେଷଠି", "tēṣaṭhi", "teshathi"),
    64: ("ଚଉଷଠି", "cauṣaṭhi", "chaushathi"),
    65: ("ପଞ୍ଚଷଠି", "pañcaṣaṭhi", "panchashathi"),
    66: ("ଛଅଷଠି", "cha'aṣaṭhi", "chhashathi"),
    67: ("ସତଷଠି", "sataṣaṭhi", "satashathi"),
    68: ("ଅଠଷଠି", "aṭhaṣaṭhi", "athashathi"),
    69: ("ଅଣସ୍ତରି", "aṇastari", "anastari"),
    70: ("ସତୁରି", "saturi", "saturi"),
    # 70: ("ସତୁରୀ", "saturī", "saturi"),
    71: ("ଏକସ୍ତରି", "ēkastari", "ekastari"),
    72: ("ବାସ୍ତରି", "bāstari", "bastari"),
    73: ("ତେସ୍ତରି", "tēstari", "testari"),
    74: ("ଚଉସ୍ତରି", "caustari", "chaustari"),
    75: ("ପଞ୍ଚସ୍ତରି", "pañcastari", "panchastari"),
    76: ("ଛଅସ୍ତରି", "cha'astari", "chhastari"),
    77: ("ସତସ୍ତରି", "satastari", "satastari"),
    78: ("ଅଠସ୍ତରି", "aṭhastari", "athastari"),
    79: ("ଅଣାଅଶୀ", "aṇāaśī", "anaashi"),
    80: ("ଅଶୀ", "aśī", "ashi"),
    81: ("ଏକାଅଶୀ", "ēkāaśī", "ekaashi"),
    82: ("ବୟାଅଶୀ", "baẏāaśī", "bayaashi"),
    83: ("ତେୟାଅଶୀ", "tēẏāaśī", "teyaashi"),
    84: ("ଚଉରାଅଶୀ", "caurāaśī", "chauraashi"),
    85: ("ପଞ୍ଚାଅଶୀ", "pañcāaśī", "panchaashi"),
    86: ("ଛୟାଅଶୀ", "chaẏāaśī", "chhayaashi"),
    87: ("ସତାଅଶୀ", "satāaśī", "sataashi"),
    88: ("ଅଠାଅଶୀ", "aṭhāaśī", "athaashi"),
    89: ("ଅଣାନବେ", "aṇānabē", "ananabe"),
    90: ("ନବେ", "nabē", "nabe"),
    # 90: ("ନବ୍ବେ", "nabbē", "nabbe"),
    91: ("ଏକାନବେ", "ēkānabē", "ekanabe"),
    92: ("ବୟାନବେ", "baẏānabē", "bayanabe"),
    93: ("ତେୟାନବେ", "tēẏānabē", "teyanabe"),
    94: ("ଚଉରାନବେ", "caurānabē", "chauranabe"),
    95: ("ପଞ୍ଚାନବେ", "pañcānabē", "panchanabe"),
    96: ("ଛୟାନବେ", "chaẏānabē", "chhayanabe"),
    97: ("ସତାନବେ", "satānabē", "satanabe"),
    98: ("ଅଠାନବେ", "aṭhānabē", "athanabe"),
    99: ("ଅନେଶୋତ", "anēśōta", "aneshota"),
    # 99: ("ଅନେଶ୍ୱତ", "anēśwata", "aneshwata"),
    # 99: ("ଅନେଶୁତ", "anēśuta", "aneshuta"),
    # 99: ("ଅନେଶତ", "anēśata", "aneshata"),
    100: ("ଶହେ", "śahē", "shahe"),
    # 100: ("ଶତ", "śata", "shata"),
}
# ---------------------------------------------------------------------
# Common Large Number Units (Modern Usage)
# ---------------------------------------------------------------------

UNITS = {
    100: ("ଶହ", "śaha", "saha"),
    # 100: ("ଶତ", "śata", "shata"),
    1_000: ("ହଜାର", "hajāra", "hajara"),
    # 1_000: ("ସହସ୍ର", "sahasra", "sahasra"),
    1_00_000: ("ଲକ୍ଷ", "lakṣa", "lakhya"),
    1_00_00_000: ("କୋଟି", "kōṭi", "koti"),
}

# ---------------------------------------------------------------------
# Traditional Large Numeric Units (Barnabodha System)
# ---------------------------------------------------------------------
# Format:
# numeric_value -> (Odia Script, Standard Romanization, Simplified Romanization)
# ---------------------------------------------------------------------

BARNABODHA_UNITS = {
    100: ("ଶତ", "śata", "shata"),
    1_000: ("ସହସ୍ର", "sahasra", "sahasra"),
    10_000: ("ଅୟୁତ", "aẏuta", "ayuta"),
    1_00_000: ("ଲକ୍ଷ", "lakṣa", "lakhya"),
    10_00_000: ("ନିୟୁତ", "niẏuta", "niyuta"),
    1_00_00_000: ("କୋଟି", "kōṭi", "koti"),
    10_00_00_000: ("ଅର୍ବୁଦ", "arbuda", "arbuda"),
    # 10_00_00_000: ("ଅର୍ବ", "arba", "arba"),
    1_00_00_00_000: ("ବୃନ୍ଦ", "brunda", "brunda"),
    10_000_000_000: ("ଖର୍ବ", "kharba", "kharba"),
    100_000_000_000: ("ନିଖର୍ବ", "nikharba", "nikharba"),
    1_000_000_000_000: ("ଶଙ୍ଖ", "śaṅkha", "shankha"),
    10_000_000_000_000: ("ପଦ୍ମ", "padma", "padma"),
    100_000_000_000_000: ("ସାଗର", "sāgara", "sagara"),
    1_000_000_000_000_000: ("ଅନ୍ତ୍ୟ", "antẏa", "antya"),
    10_000_000_000_000_000: ("ମଧ୍ୟ", "madhẏa", "madhya"),
    100_000_000_000_000_000: ("ପରାର୍ଦ୍ଧ", "parārddha", "pararddha"),
}

# ---------------------------------------------------------------------
# Approximate English Equivalents
# ---------------------------------------------------------------------


ENG_NUMBER_WORDS = {
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty",
    21: "twenty-one",
    22: "twenty-two",
    23: "twenty-three",
    24: "twenty-four",
    25: "twenty-five",
    26: "twenty-six",
    27: "twenty-seven",
    28: "twenty-eight",
    29: "twenty-nine",
    30: "thirty",
    31: "thirty-one",
    32: "thirty-two",
    33: "thirty-three",
    34: "thirty-four",
    35: "thirty-five",
    36: "thirty-six",
    37: "thirty-seven",
    38: "thirty-eight",
    39: "thirty-nine",
    40: "forty",
    41: "forty-one",
    42: "forty-two",
    43: "forty-three",
    44: "forty-four",
    45: "forty-five",
    46: "forty-six",
    47: "forty-seven",
    48: "forty-eight",
    49: "forty-nine",
    50: "fifty",
    51: "fifty-one",
    52: "fifty-two",
    53: "fifty-three",
    54: "fifty-four",
    55: "fifty-five",
    56: "fifty-six",
    57: "fifty-seven",
    58: "fifty-eight",
    59: "fifty-nine",
    60: "sixty",
    61: "sixty-one",
    62: "sixty-two",
    63: "sixty-three",
    64: "sixty-four",
    65: "sixty-five",
    66: "sixty-six",
    67: "sixty-seven",
    68: "sixty-eight",
    69: "sixty-nine",
    70: "seventy",
    71: "seventy-one",
    72: "seventy-two",
    73: "seventy-three",
    74: "seventy-four",
    75: "seventy-five",
    76: "seventy-six",
    77: "seventy-seven",
    78: "seventy-eight",
    79: "seventy-nine",
    80: "eighty",
    81: "eighty-one",
    82: "eighty-two",
    83: "eighty-three",
    84: "eighty-four",
    85: "eighty-five",
    86: "eighty-six",
    87: "eighty-seven",
    88: "eighty-eight",
    89: "eighty-nine",
    90: "ninety",
    91: "ninety-one",
    92: "ninety-two",
    93: "ninety-three",
    94: "ninety-four",
    95: "ninety-five",
    96: "ninety-six",
    97: "ninety-seven",
    98: "ninety-eight",
    99: "ninety-nine",
    100: "one hundred",
}

LARGE_ENG_NUMBER_WORDS = {
    1_000: "one thousand",
    100_000: "one lakh",
    10_000_000: "one crore",
}

LARGE_NUMBER_WORDS = {
    1_000: "one thousand",
    # 100_000: "one hundred thousand",
    100_000: "one lakh",
    1_000_000: "one million",
    # 10_000_000: "ten million",
    10_000_000: "one crore",
    1_000_000_000: "one billion",
    1_000_000_000_000: "one trillion",
    1_000_000_000_000_000: "one quadrillion",
}
# ---------------------------------------------------------------------
# Decimal Terminology
# ---------------------------------------------------------------------

DASHAMIK = ("ଦଶମିକ", "daśamika", "dashamika")

# ---------------------------------------------------------------------
# Odia Ordinals
# Format:
# number -> (Odia Script, Standard Romanization, Simplified Romanization)
# ---------------------------------------------------------------------
ORDINAL_DATA = {
    1: ("ପ୍ରଥମ", "prathama", "prathama"),
    2: ("ଦ୍ୱିତୀୟ", "dwitīẏa", "dwitiya"),
    3: ("ତୃତୀୟ", "tr̥tīẏa", "trutiya"),
    4: ("ଚତୁର୍ଥ", "caturtha", "chaturtha"),
    5: ("ପଞ୍ଚମ", "pañcama", "panchama"),
    6: ("ଷଷ୍ଠ", "ṣaṣṭha", "shashtha"),
    7: ("ସପ୍ତମ", "saptama", "saptama"),
    8: ("ଅଷ୍ଟମ", "aṣṭama", "ashtama"),
    9: ("ନବମ", "nabama", "nabama"),
    10: ("ଦଶମ", "daśama", "dashama"),
    11: ("ଏକାଦଶ", "ēkādaśa", "ekadasha"),
    12: ("ଦ୍ୱାଦଶ", "dwādaśa", "dwadasha"),
    13: ("ତ୍ରୟୋଦଶ", "traẏōdaśa", "trayodasha"),
    14: ("ଚତୁର୍ଦ୍ଦଶ", "caturddaśa", "chaturddasha"),
    15: ("ପଞ୍ଚଦଶ", "pañcadaśa", "panchadasha"),
    16: ("ଷୋଡ଼ଶ", "ṣōṛaśa", "shorasha"),
    #: 16: ("ଷୋଡଶ", "ṣōḍaśa", "shodasha"),
    17: ("ସପ୍ତଦଶ", "saptadaśa", "saptadasha"),
    18: ("ଅଷ୍ଟାଦଶ", "aṣtādaśa", "ashtadasha"),
    19: ("ଊନବିଂଶ", "ūnabiṁśa", "unabinsha"),
    20: ("ବିଂଶ", "biṁśa", "binsha"),
    30: ("ତ୍ରିଂଶ", "triṁśa", "trinsha"),
    40: ("ଚତ୍ୱାରିଂଶ", "catwāriṁśa", "catwarinsha"),
    50: ("ପଞ୍ଚାଶତ୍ତମ", "pañcāśattama", "panchashattam"),
    60: ("ଷଷ୍ଠିତମ", "ṣaṣṭhitama", "shashthitama"),
    70: ("ସପ୍ତତିତମ", "saptatitama", "saptatitama"),
    80: ("ଅଶୀତିତମ", "aśītitama", "ashititama"),
    90: ("ନବତିତମ", "nabatitama", "nabatitama"),
    100: ("ଶତତମ", "śatatama", "shatatama"),
    1000: ("ସହସ୍ରତମ", "sahasratama", "sahasratama"),
    100000: ("ଲକ୍ଷତମ", "lakṣatama", "lakshatama"),
    10000000: ("କୋଟିତମ", "kōṭitama", "kotitama"),
}


ORDINAL_SUFFIX = ("ତମ", "tama", "tama")

# Suffixes for numeric ordinals (e.g., 1st -> ୧ମ)
ORDINAL_NUMERIC_SUFFIXES = {
    1: "ମ",  # Prathama -> 1-ma
    2: "ୟ",  # Dwitiya  -> 2-ya
    3: "ୟ",  # Trutiya  -> 3-ya
    4: "ର୍ଥ",  # Chaturtha -> 4-rtha
    5: "ମ",  # Panchama -> 5-ma
    6: "ଷ୍ଠ",  # Shashtha -> 6-shtha
    7: "ମ",  # Saptama
    8: "ମ",  # Ashtama
    9: "ମ",  # Nabama
    10: "ମ",  # Dashama
}

# Suffixes for 11th-18th (e.g., 11ଶ)
ORDINAL_NUMERIC_TEENS_SUFFIX = "ଶ"

# General fallback suffix
ORDINAL_NUMERIC_DEFAULT = "ମ"

# English Ordinal Words
ENG_ORDINAL_WORDS = {
    1: "first",
    2: "second",
    3: "third",
    4: "fourth",
    5: "fifth",
    6: "sixth",
    7: "seventh",
    8: "eighth",
    9: "ninth",
    10: "tenth",
    11: "eleventh",
    12: "twelfth",
    13: "thirteenth",
    14: "fourteenth",
    15: "fifteenth",
    16: "sixteen",
    17: "seventeenth",
    18: "eighteenth",
    19: "nineteenth",
    20: "twentieth",
    30: "thirtieth",
    40: "fortieth",
    50: "fiftieth",
    60: "sixtieth",
    70: "seventieth",
    80: "eightieth",
    90: "ninetieth",
}

FRACTIONS = {
    0.25: ("ଚଉଠ", "cauṭha", "chautha"), # quarter
    # 0.25: ("ପାଆ", "pā'ā", "paa"), # quarter
		# 0.25: ("ପାଉ", "pāu", "pau"), # quarter
    0.5: ("ଅଧା", "adhā", "adha"), # half
    0.75: ("ପାଉଣା", "pāuṇā", "pauna"), # three-quarters (chiefly used & preferred for dues/wages, standard & formal variant)
    # 0.75: ("ପଉଣା", "pauṇā", "pauna"), # three-quarters (colloquial & pronunciation variant)
    # 0.75: ("ପୌନ", "pauna", "pauna"), # three-quarters (uncommon, chiefly influenced by Hindustani [Hindi-Urdu/Dehlavi/Kauravi] पौना/پونا)
    # 0.75: ("ତିନିପା", "tinipā", "tinipa"), # three-quarters
    # 0.75: ("ତିନି ପାଆ", "tini pā'ā", "tini paa"), # three-quarters
    1.25: ("ସଉଆ", "sauā", "saua"), # five-quarters (standard & formal variant)
    # 1.25: ("ସୱା", "sawā", "sawa"), # five-quarters (modern colloquial & pronunciation variant, chiefly influenced by Hindustani [Hindi-Urdu/Dehlavi/Kauravi] सवा/سوا)
    # 1.25: ("ସବା", "sabā", "saba"), # five-quarters (older literary & nativized variant)
    1.5: ("ଦେଢ଼", "dēṛha", "dedha"), # one & a half
    2.5: ("ଅଢ଼େଇ", "aṛhēi", "adhei"), # two & a half
    "quarter_to": ("ପାଉଣେ", "pāuṇē", "paune") # three-quarters (contextual, time-related)
    "quarter_past": ("ସଉଆ", "sauā", "saua") # five-quarters (contextual, time-related, standard & formal variant)
    # "quarter_past": ("ସୱା", "sawā", "sawa") # five-quarters (contextual, time-related, modern colloquial & pronunciation variant, chiefly influenced by Hindustani [Hindi-Urdu/Dehlavi/Kauravi] सवा/سوا)
    # "quarter_past": ("ସବା", "sabā", "saba") # five-quarters (contextual, time-related, older literary & nativized variant)
    "half_past": ("ସାଢ଼େ", "sāṛhē", "sadhe"), # half (contextual, time-related)

# Obsolete fraction symbols
    "୵": ("ଏକଣା", "ēkaṇā", "ekana"), # one-sixteenth (obsolete, chiefly accounting-related)
    # "୵": ("ଏକ ଅଣା", "ēka aṇā", "eka ana"), # one-sixteenth (obsolete, chiefly accounting-related)
    # "୵": ("କଡ଼ା", "kaṛā", "kada"), # one-sixteenth (obsolete, chiefly land revenue- & accounting- & traditional weight/volume-related)
    # "୵": ("ଗଣ୍ଡା", "gaṇḍā", "ganda"), # one-sixteenth (obsolete, chiefly land revenue- & accounting- & traditional weight/volume-related)
    "୶": ("ଦୁଅଣା", "duaṇā", "duana"), # one-eighth (obsolete, chiefly accounting-related)
    # "୶": ("ଦୁଇ ଅଣା", "dui aṇā", "dui ana"), # one-eighth (obsolete, chiefly accounting-related)
    # "୶": ("ଅଧ ପାଆ", "adha pā'ā", "adha paa"), # one-eighth (obsolete, chiefly accounting- & traditional weight/volume-related)
    "୷": ("ତିଅଣା", "tiaṇā", "tiana"), # three-sixteenth (obsolete, chiefly accounting-related)
    # "୷": ("ତିନି ଅଣା", "tini aṇā", "tini ana"), # three-sixteenth (obsolete, chiefly accounting-related)
    # "୷": ("ଉଣା ପାଆ", "uṇā pā'ā", "una paa"), # three-sixteenth (obsolete, chiefly accounting- & traditional weight/volume-related)
    "୲": ("ଚଉଠ", "cauṭha", "chautha"), # quarter (obsolete)
    # "୲": ("ପାଆ", "pā'ā", "paa"), # quarter (obsolete)
		# "୲": ("ପାଉ", "pāu", "pau"), # quarter (obsolete)
    "୳": ("ଅଧା", "adhā", "adha"), # half (obsolete)
    "୴": ("ପାଉଣା", "pāuṇā", "pauna"), # three-quarters (obsolete, chiefly used & preferred for dues/wages, standard & formal variant)
    # "୴": ("ପଉଣା", "pauṇā", "pauna"), # three-quarters (obsolete, colloquial & pronunciation variant)
    # "୴": ("ପୌନ", "pauna", "pauna"), # three-quarters (obsolete, uncommon, chiefly influenced by Hindustani [Hindi-Urdu/Dehlavi/Kauravi] पौना/پونا)
    # "୴": ("ତିନିପା", "tinipā", "tinipa"), # three-quarters (obsolete)
    # "୴": ("ତିନି ପାଆ", "tini pā'ā", "tini paa"), # three-quarters (obsolete)
}


# ---------------------------------------------------------------------
# Mathematical Operations
# ---------------------------------------------------------------------

# Format: (Odia Script, Standard Romanization, Simplified Romanization)
MATH_OPERATORS = {
    "+": ("ମିଶାଣ", "miśāṇa", "mishana"),
    "-": ("ଫେଡ଼ାଣ", "phēṛāṇa", "phedana"),
    "*": ("ଗୁଣନ", "guṇana", "gunana"),
    "x": ("ଗୁଣନ", "guṇana", "gunana"),
    "/": ("ହରଣ", "haraṇa", "harana"),
    "÷": ("ହରଣ", "haraṇa", "harana"),
    "//": ("ଭାଗଶଫଳ", "bhāgaphaḷa", "bhagaphala"),
    "%": ("ଭାଗଶେଷ", "bhāgaśēṣa", "bhagashesha"),
    # "%": ("ଅବଶେଷ", "abaśēṣa", "abashesha"),
    "**": ("ଘାତାଙ୍କନ", "ghātāṅkana", "ghatankana"),
    # "**": ("ଘାତ", "ghāta", "ghata"),
}

MATH_EQUALS = ("ସମାନ", "samāna", "samana")

# Action-based verbs (e.g., "Five added to five")
MATH_VERBS = {
    "+": ("ମିଶାଇଲେ", "miśāilē", "mishaile"),
    "-": ("ଫେଡ଼ିଲେ", "phēṛilē", "phedile"),
    "*": ("ଗୁଣିଲେ", "guṇilē", "gunile"),
    "x": ("ଗୁଣିଲେ", "guṇilē", "gunile"),
    "/": ("ହରିଲେ", "harilē", "harile"),
    "÷": ("ହରିଲେ", "harilē", "harile"),
    "//": ("ଭାଗଫଳ ନେଲେ", "bhāgaphaḷa nēlē", "bhagaphala nele"),
    "%": ("ଭାଗଶେଷ ନେଲେ", "bhāgaśēṣa nēlē", "bhagashesa nele"),
    # "%": ("ଅବଶେଷ ନେଲେ", "abaśēṣa nēlē", "abashesha nele"),
    "**": ("ଘାତାଙ୍କନ ନେଲ", "ghātāṅkana nēlē", "ghatankana nele"),
    # "**": ("ଘାତ କଲେ", "ghāta kalē", "ghata kale"),
}
