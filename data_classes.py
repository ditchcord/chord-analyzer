# NON-DEPENDANT DATA classes (2)
class ChordStyles:
    triads = {'M', 'm','dim'} # major, minor, diminished
    sevenths = {'Mm7','m7','m7b5','dim7'} # dominant, minor, half dim, full dim

    # membership checking for setting numeral case (eg. iii or III)
    majorChords = {'M','Mm7'}
    minorChords = {'m','dim','m7','m7b5','dim7'}

    # diminished chords (for dim chord legality checks)
    dimChords = {'dim','m7b5','dim7'}
