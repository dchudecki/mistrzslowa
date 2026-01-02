# spółgłoski w polskim alfabecie (duże litery)
CONSONANTS = set([
    'B','C','Ć','D','F','G','H','J','K','L','Ł','M',
    'N','Ń','P','R','S','Ś','T','W','Z','Ź','Ż'
])

# samogłoski w polskim alfabecie (duże litery)
VOWELS = set(['A','Ą','E','Ę','I','O','Ó','U','Y'])

# mapowanie do ogonków (przydatne przy kostkach OGONEK)
OGONKI = {
    'Ą':'A',
    'Ę':'E',
    'Ć':'C',
    'Ł':'L',
    'Ń':'N',
    'Ó':'O',
    'Ś':'S',
    'Ź':'Z',
    'Ż':'Z'
}