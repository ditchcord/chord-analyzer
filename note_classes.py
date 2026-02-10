from data_classes import *

import copy
import re
from functools import total_ordering # supplies missing greater than functions

########
#CLASSES
########

@total_ordering # fill missing comparator functions
class Interval:
    def __init__(self, interval: str):
        # -- basic attributes (2)
        self.type = interval[0] # major minor diminished perfect augmented
        self.size = int(interval[1]) # 1,2,3,4,5,6,7,8

    # interval in semitones
    def steps(self):
        MmSizes = {2,3,6,7} # major minor diminished augmented

        # no. of semitones for a Major x (size 2,3,6,7) or Perfect x (size 0,4,5,8)
        defaultSteps = {1:0,2:2,3:4,4:5,5:7,6:9,7:11,8:12}
        
        # modifiers are how many extra semitones to change after the defaultSteps
        MmTypeModifiers = {'d':-2,'m':-1,'M':0,'A':1}
        PTypeModifiers = {'d':-1,'P':0,'A':1}

        if self.size in MmSizes:
            return defaultSteps[self.size] + MmTypeModifiers[self.type]
        else: # in PSizes (1,4,5,8) (dim, perfect, aug)
            return defaultSteps[self.size] + PTypeModifiers[self.type]
    
    def __str__(self): # 'm3'
        return f'{self.type}{self.size}'

    def __repr__(self): # "Interval('m3')"
        return f"Interval('{self.type}{self.size}')"
    
    def __eq__(self, other):
        return str(self) == str(other)
    
    def __lt__(self, other): # other must be Interval
        return self.steps() < other.steps()
    
    def __hash__(self):
        return hash(str(self))

# common intervals cache
class I:
    P1 = Interval('P1') # 0 semitones
    m2 = Interval('m2') # 1 semitones
    M2 = Interval('M2') # 2 semitones
    A2 = Interval('A2') # 3 semitones
    m3 = Interval('m3') 
    M3 = Interval('M3') # 4 semitones
    P4 = Interval('P4') # 5 semitones
    A4 = Interval('A4') # 6 semitones
    d5 = Interval('d5')
    P5 = Interval('P5') # 7 semitones
    A5 = Interval('A5') # 8 semitones
    m6 = Interval('m6')
    M6 = Interval('M6') # 9 semitones
    d7 = Interval('d7')
    A6 = Interval('A6') # 10 semitones
    m7 = Interval('m7') 
    M7 = Interval('M7') # 11 semitones
    P8 = Interval('P8') # 12 semitones

@total_ordering # supply missing comparator functions
class Note():
    def __init__(self, noteStr: str):
        # self.letter (str)
        self.letter: str = noteStr[0]

        # self.octave (int | None)
        self.octave: int | None = None
        hasOctave: re.Match = re.search(r'\d', noteStr) # holds bool and index
        if hasOctave:
            octaveStartIndex = hasOctave.start()
            self.octave = int(noteStr[octaveStartIndex:])
        else: octaveStartIndex = -1

        # self.accidental (int)
        accidentalString = noteStr[1:] if octaveStartIndex == -1 else noteStr[1:octaveStartIndex]
        self.accidental: int = len(accidentalString)
        if self.accidental != 0 and accidentalString.startswith('b'):
            self.accidental *= -1

    def absPitch(self) -> int:
        semisFromC = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
        # use octave of 0 if no octave
        octave = 0 if self.octave is None else self.octave
        return 12 + octave*12 + semisFromC[self.letter] + self.accidental
    
    def stripOctave(self): # returns Note
        return Note.noteFromAttributes(self.letter, self.accidental, None)

    # input a Note (w/o octave) and get back the list of Notes (w/ octave) that are within the range
    # eg. Note('A0'), Ranges.rangeDict[0] (soprano)
    def getNotesWithinRange(self, noteRange: range):  
        lowerBound = min(noteRange)
        higherBound = max(noteRange)
        guessNote = Note.noteFromAttributes(self.letter, self.accidental, 0) # 0th octave should be low enough
        
        # move guessNote up and append to result list if its within bounds
        result = []
        while guessNote <= higherBound:
            if lowerBound <= guessNote <= higherBound:
                result.append(copy.copy(guessNote))
            guessNote.octave += 1
            guessNote.update()
        return result
    
    # how many pixels away from C4 is this note? (staff notes rendering)
    def getNoteOffsetY(self, staffLineSpacingHalf: int):
        dOctave = self.octave - 4
        dLetter = Note.letters.index(self.letter) # same as currLetterIndex
        dSpaces = (dOctave * 7) + dLetter
        return -(staffLineSpacingHalf * dSpaces)
    
    def __str__(self):
        octave = '' if self.octave is None else self.octave
        return f'{self.letter}{Note.accidentalString(self.accidental)}{octave}'

    def __repr__(self):
        octave = '' if self.octave is None else self.octave
        return f'Note({self.letter}{Note.accidentalString(self.accidental)}{octave})'
    
    def __hash__(self):
        return hash(str(self))
    
    def __add__(self, other: Interval):
        letters = 'CDEFGAB'

        # letter
        currLetterIndex = letters.index(self.letter) # int
        letterSteps = other.size - 1 # int
        newLetterIndex = (currLetterIndex + letterSteps) % len(letters)
        newLetter = letters[newLetterIndex]
        
        # octave
        if self.octave != None:
            if len(letters) <= currLetterIndex + letterSteps:
                newOctave = (self.octave + 1) # increment octave if alphabet looped over
            else: newOctave = self.octave
        else: newOctave = None
        
        # accidental
        newNoteBeforeAccidental = Note.noteFromAttributes(newLetter, self.accidental, newOctave)
        accidentalDelta = (self.absPitch() + other.steps()) - newNoteBeforeAccidental.absPitch()
        newAccidental = self.accidental + accidentalDelta
        
        return Note.noteFromAttributes(newLetter, newAccidental, newOctave)

    # find interval between two notes discarding octave
    # eg. E - C = M3, C - E = m6, F - B = d5
    def __sub__(self, other):
        letters = 'CDEFGAB'

        # modifiers to change interval type after the default guess
        MmTypeDeltaToType = {-2:'d',-1:'m',0:'M',1:'A'} # M is default guess
        PTypeDeltaToType = {-1:'d',0:'P',1:'A'} # P is default guess

        self.stripOctave(), other.stripOctave()

        # size
        topNoteLetterIndex: int = letters.index(self.letter)
        bottomNoteLetterIndex: int = letters.index(other.letter)
        letterSteps = (topNoteLetterIndex - bottomNoteLetterIndex) % len(letters)
        intervalSize = letterSteps + 1

        # type
        absPitchDelta = (self.absPitch() - other.absPitch()) % 12
        
        if intervalSize in {2,3,6,7}: # Mm
            guessInterval = Interval(f'M{intervalSize}')

            # augmented 7th edge case
            if absPitchDelta == 0 and guessInterval.steps() == 11:
                absPitchDelta = 12
            
            typeDelta = absPitchDelta - guessInterval.steps()
            intervalType = MmTypeDeltaToType[typeDelta]
        else: # P
            guessInterval = Interval(f'P{intervalSize}')
            typeDelta = absPitchDelta - guessInterval.steps()
            intervalType = PTypeDeltaToType[typeDelta]

        return Interval(f'{intervalType}{intervalSize}')

    def __eq__(self, other): 
        if isinstance(other, Note):
            if self.octave is None or other.octave is None: # same letter & accidental only
                return (self.letter == other.letter) and (self.accidental == other.accidental)
            else: # match absPitch if both have octave
                return self.absPitch() == other.absPitch()
        elif isinstance(other, int): 
            return self.absPitch() == other
        else: return False
    
    # compare absPitch with other Note or absPitch int
    def __lt__(self, other):
        if isinstance(other, Note):
            return self.absPitch() < other.absPitch()
        elif isinstance(other, int):
            return self.absPitch() < other
        else: raise TypeError('can only compare Note to a Note or absPitch int')
    
    @staticmethod
    def accidentalString(accidental: int) -> str: # natural: '' sharp: '#' double-flat: 'bb'
        if accidental == 0:
            return ''
        elif accidental < 0:
            return 'b'*abs(accidental)
        else:
            return '#'*abs(accidental)
    
    @staticmethod
    def noteFromAttributes(letter: str, accidental: int, octave: int=None):
        if octave is None: octave = '' 
        noteString = f'{letter}{Note.accidentalString(accidental)}{octave}'
        return Note(noteString)

# data class
class Ranges:
    rangeDict = {0: range(Note('C4').absPitch(), Note('A5').absPitch()+1), # S: C4-A5
                 1: range(Note('G3').absPitch(), Note('E5').absPitch()+1), # A: G3-E5
                 2: range(Note('C3').absPitch(), Note('A4').absPitch()+1), # T: C3-A4
                 3: range(Note('E2').absPitch(), Note('C4').absPitch()+1)} # B: E2-C4

class KeySig: # DO NOT MUTATE KegSig objects
    orderOfSharps = ['F','C','G','D','A','E','B']
    orderOfFlats = ['B','E','A','D','G','C','F']
    
    # relativeScale is a tuple LUT of scale degree definitions based on interval from the tonic
    # program only supports 7 note scales where each scale degree interval has to have the sequential interval number
    # {modeName : (relativeScale)}
    relativeScaleDict = {
        'major' : (I.M2,I.M3,I.P4,I.P5,I.M6,I.M7),
        'minorHarmonic' : (I.M2,I.m3,I.P4,I.P5,I.m6,I.M7),
        'minorMelodicAscending' : (I.M2,I.m3,I.P4,I.P5,I.M6,I.M7),
        
        'dorian' : (I.M2,I.m3,I.P4,I.P5,I.M6,I.m7),
        'phrygian' : (I.m2,I.m3,I.P4,I.P5,I.m6,I.m7),
        'lydian' : (I.M2,I.M3,I.A4,I.P5,I.M6,I.M7),
        'mixolydian' : (I.M2,I.M3,I.P4,I.P5,I.M6,I.m7),
        'aeolian' : (I.M2,I.m3,I.P4,I.P5,I.m6,I.m7),
        'locrian' : (I.m2,I.M3,I.P4,I.d5,I.m6,I.m7),
    }
    
    # extra characters appended to key sig label
    AppendToKeySigLabelDict = { 
        'major' : '',
        'minorHarmonic' : 'm',
        'minorMelodicAscending' : 'm-asc',
        
        'dorian' : '-dor',
        'phrygian' : '-phr',
        'lydian' : '-lyd',
        'mixolydian' : '-mix',
        'aeolian' : '-aeo',
        'locrian' : '-loc',

        'majorPentatonic' : '-5',
        'minorPentatonic' : 'm-5',

        'wholeTone' : '-WT',
    }

    def __init__(self, tonic: Note, modeName: str):
        # -- basic attributes (2)
        self.tonic = tonic
        self.modeName = modeName

        # -- calculated attributes (3)
        # (1) self.relativeScale - tuple of intervals from tonic
        self.relativeScale: tuple = KeySig.relativeScaleDict[modeName]
        
        # (2) self.scale - list of Notes in scale degree order [Note('C0'),Note('D0')...]
        self.scale = [tonic]
        for interval in self.relativeScale:
            nextScaleDegree = self.tonic + interval
            self.scale.append(nextScaleDegree)

        # (3) self.fifths - number of sharps/flats to be rendered in the key sig (negative is flat)
        # accidental type that appears most in scale will be the chosen one
        # only accidentals up to the first gap in circle of fifths will be added
        # eg. FCGDE --> FCGD (because A is missing)
        
        # 1) get lists of sharps and flats in the scale 
        flats: list[str] = []
        sharps: list[str] = []
        for note in self.scale:
            if 0 < note.accidental:
                # list comprehension to add letter multiple times if double accidental
                sharps.extend([note.letter for _ in range(note.accidental)])
            elif note.accidental < 0:
                flats.extend([note.letter for _ in range(abs(note.accidental))])

        # 2) move sharps and flats out of those lists and into an ordered list, stopping once a gap is found
        orderedFlats: list[str] = []
        doubleBreak = False
        while 0 < len(flats):
            for fifth in KeySig.orderOfFlats: # ['B','E','A','D','G','C','F']
                if fifth in flats:
                    flats.remove(fifth)
                    orderedFlats.append(fifth)
                else: 
                    doubleBreak = True
                    break
            if doubleBreak: break

        orderedSharps: list[str] = []
        doubleBreak = False
        while 0 < len(sharps):
            for fifth in KeySig.orderOfSharps: # [F,C,G,D,A,E,B]
                if fifth in sharps:
                    sharps.remove(fifth)
                    orderedSharps.append(fifth)
                else:
                    doubleBreak = True
                    break
            if doubleBreak: break

        # 3) choose the accidental type that is more common
        if len(orderedSharps) < len(orderedFlats):
            self.fifths = -1 * len(orderedFlats)
        else:
            self.fifths = len(orderedSharps)

        # (4) self.diatonicChords


    def __str__(self):
        letter = self.tonic.letter
        appendix = KeySig.appendToKeySigLabelDict[self.mode]
        return f'{letter}{Note.accidentalString(self.tonic.accidental)}{appendix}'
    
    def __repr__(self):
        return f"KeySig({repr(self.tonic)},'{self.mode}')"
    
    def __hash__(self):
        return hash(repr(self))
    
    # when there's no chord defined, add note candidates have all notes available
    # return a list of Note objects
    def getAllDiatonicNotesWithinRange(self, noteRange: range):
        # get lowest diatonic note that is in range
        result = []
        guessNote = None
        guessOctave = 0
        while (guessNote is None) or (guessNote <= max(noteRange)):
            for scaleDegree in range(7): # 0-6
                guessNote = Note.noteFromAttributes(self.scale[scaleDegree].letter, self.scale[scaleDegree].accidental, guessOctave) 
                if guessNote in noteRange:
                    result.append(guessNote)
            guessOctave += 1
        return result

class Augmented6th:
    # colorInterval can ONLY be m3 (german) or A2 (swiss) or M2 (french)
    def __init__(self, tonicNote: Note, nationalityInterval: Interval|None = None, 
                 adds: set[Interval]=set(), bassNote: Note|None = None):
        # -- basic attributes (4)
        self.tonicNote: Note = tonicNote.stripOctave()
        self.nationalityInterval: Interval = nationalityInterval
        self.adds: list[Interval] = adds
        self.bassNote: Note = self.tonicNote if bassNote is None else bassNote.stripOctave() # assign root to bass if unspecified

    def __str__(self):
        match self.nationalityInterval:
            case None: nationality = 'It'
            case I.m3: nationality = 'Gr'
            case I.A2: nationality = 'Sw'
            case I.M2: nationality = 'Fr'
        
        printedAdds = '' if self.adds == set() else 'add'
        for interval in self.adds:
            printedAdds += str(interval)
        
        printedBassNote = '' if self.bassNote == self.tonicNote else f'/{self.bassNote}'

        return f'{self.tonicNote}-{nationality}+6{printedAdds}{printedBassNote}'

    def __repr__(self): # NOT actual repr
        return str(self)
    
    def __hash__(self):
        return hash(str(self))

class Triad:
    # self.thirdInterval only m3 or M3
    # self.fifthInterval: any 5 interval
    # self.adds include ALL notes outside the main triad
    def __init__(self, rootNote: Note, thirdInterval: Interval|None = None, fifthInterval: Interval|None = None, 
                 adds: set[Interval]=set(), bassNote: Note|None = None):
        # -- basic attributes (5)
        self.rootNote: Note = rootNote.stripOctave()
        self.thirdInterval: Interval|None = thirdInterval # must be m3, M3, None
        self.fifthInterval: Interval|None = fifthInterval
        self.adds: list[Interval] = sorted(adds, key=lambda x: x.steps())
        self.bassNote: Note = rootNote if bassNote is None else bassNote.stripOctave() # assign root to bass if unspecified
        
    def __str__(self): # Cmd5m7-2
        match self.thirdInterval:
            case I.m3: printedMajorMinor = 'm'
            case I.M3: printedMajorMinor = 'M'
            case None: printedMajorMinor = '5'
        
        # remove '5' if no third and no perfect 5th
        if printedMajorMinor == '5' and self.fifthInterval != I.P5:
            printedMajorMinor = ''

        match self.fifthInterval:
            case I.P5: printedFifthNote = ''
            case None: printedFifthNote = '(no 5th)' 
            case _: printedFifthNote = self.fifthInterval
        
        # delete '5' printedThirdInterval if no 5th
        if printedFifthNote == '(no 5th)' and printedMajorMinor == '5': printedMajorMinor = ''

        printedAdds = ''
        for interval in self.adds:
            printedAdds += str(interval)
        
        printedBassNote = '' if self.bassNote == self.rootNote else f'/{self.bassNote}'


        return f'{self.rootNote}{printedMajorMinor}{printedFifthNote}{printedAdds}{printedBassNote}'

    def __repr__(self): # NOT actual repr
        return str(self)
    
    def __hash__(self):
        return hash(str(self))

    def printNotesInChord(self):
        print(f'bass:{self.bass}, root:{self.root}, 3rd:{self.third}, 5th:{self.fifth}, 7th:{self.seventh}')
    
    # take in a Chord eg. Chord(Note('C0'),'m',0)
    # output a RelativeChord object eg. RelativeChord(1,'M',0)
    def chordToRelativeChord(self, keySig: KeySig):
        # search the scale dictionary until the root is found
        foundScaleDegree = None
        for scaleDegree in keySig.scale:
            if keySig.scale[scaleDegree] == self.root:
                foundScaleDegree = scaleDegree
                break
        if foundScaleDegree == None:
            raise ValueError('chord root not found in the scale')
        return RelativeChord(foundScaleDegree, self.style, self.inversion)

class RelativeChord: # ALWAYS run update() when editing basic attributes
    # index each consecutive interval in a chord stack until the style of the chord is discovered
    ChordStyleTree = {
                      'P5': {'leaf':'5'},
                      'M3': {'leaf':'M', # major triad (implied P5)
                             'A5': {'leaf':'M(A5)',
                                    'M7':{'leaf':'M7(#5)'},
                                    'm7':{'leaf':'M7(#5,b7)'},
                                    'd7':{'leaf':'M7(#5,bb7)'}},
                             'P5': {'leaf':'M', # major triad
                                    'M7':{'leaf':'M7'}, # major 7
                                    'm7':{'leaf':'M7(b7)'}, # dominant 7
                                    'd7':{'leaf':'M7(bb7)'}},
                             'd5': {'leaf':'M(b5)',
                                    'M7':{'leaf':'M7(b5)'},
                                    'm7':{'leaf':'M7(b5,b7)'},
                                    'd7':{'leaf':'M7(b5,bb7)'}}},
                      'm3': {'leaf':'m', # minor (implied P5)
                             'A5': {'leaf':'M(A5)',
                                    'M7':{'leaf':'m7(#5,#7)'},
                                    'm7':{'leaf':'m7(#5)'},
                                    'd7':{'leaf':'m7(#5,b7)'}},
                             'P5': {'leaf':'m', # minor
                                    'M7':{'leaf':'m7(#7)'}, 
                                    'm7':{'leaf':'m7'}, # minor 7
                                    'd7':{'leaf':'m7(b7)'}},                        
                             'd5': {'leaf':'mb5', # diminished
                                    'M7':{'leaf':'m7(b5,#7)'},
                                    'm7':{'leaf':'m7(b5)'}, # half diminished 7
                                    'd7':{'leaf':'m7(b5,b7)'}}}, # fully diminished 7
    }

    # LUTs for converting relativeChord to numeral for printing the chord analysis
    numeralsLUT = {1:'I',2:'II',3:'III',4:'IV',5:'V',6:'VI',7:'VII'}
    triadInversionsLUT = {0:'',1:'6',2:'64'}
    seventhInversionsLUT = {0:'7',1:'65',2:'43',3:'2'}                                            
    
    # self.accidental is for non-diatonic chords like bII
    # self.chordStack lists third, fifth, etc. as intervals from root
    # eg. [I.M3, I.P5, I.m7] for dominant 7
    def __init__(self, scaleDegree: int, chordStack: list[Interval], inversion: int, accidental: int=0):
        # -- basic attributes (4)
        self.scaleDegree = scaleDegree
        self.chordStack = chordStack
        self.inversion = inversion
        self.accidental = accidental

        # -- calculated attributes (3)
        # self.style
        # self.repr
        # self.numeral
        self.update()

    def update(self):
        self.updateStyle()
        self.updateNumeral()
        self.updateRepr()

    def updateStyle(self):
        self.style = None
        strChordStack = [str(interval) for interval in self.chordStack[:4]] # strings version of chordStack
        while strChordStack != []: # try to find a style for the highest chord extension
            try:
                chordStyleTree = copy.deepcopy(RelativeChord.ChordStyleTree) # iterative indexing will mutate this
                for strInterval in strChordStack:
                    chordStyleTree = chordStyleTree[strInterval]
                self.style: str = chordStyleTree['leaf']
                break # found
            except:
                strChordStack.pop() # try again but with a smaller chord stack

    # eg. RelativeChord(5,'Mm7',1) --> ('V','65')
    # eg. RelativeChord(2,'M',1,-1) --> ('bII','6')
    def updateNumeral(self):
        # accidental (if applicable)
        if self.accidental < 0:
            accidentalString = 'b' * abs(self.accidental)
        elif 0 < self.accidental:
            accidentalString = '#' * self.accidental
        else: accidentalString = ''
        # numeral
        numeral = RelativeChord.numeralsLUT[self.scaleDegree]
        if self.style in ChordStyles.minorChords: numeral = numeral.lower()
        # dim sign °
        if self.style in ['dim', 'dim7']:
            dim = '°'
        elif self.style == 'm7b5':
            dim = 'ø'
        else: dim = ''
        # inversion
        if '7' in self.style: inversion = RelativeChord.seventhInversionsLUT[self.inversion]
        else: inversion: str = RelativeChord.triadInversionsLUT[self.inversion]
        self.numeral: tuple = f'{accidentalString}{numeral}{dim}', inversion
    
    def updateRepr(self):
        if self.accidental == 0:
            self.repr = f'RelativeChord({self.scaleDegree},{self.style},{self.inversion})'
        else:
            self.repr = f'RelativeChord({self.scaleDegree},{self.style},{self.inversion},{self.accidental})'

    # take in a KeySig and RelativeChord object, return a Chord object
    def relativeChordToChord(self, keySig: KeySig):
        root: Note = copy.copy(keySig.scale[self.scaleDegree])
        root.accidental += self.accidental # add extra accidental if applicable
        return Chord(root, self.style, self.inversion)
    
    def __str__(self):
        if self.numeral[1] == '': # no inversion label
            return self.numeral[0]
        return '-'.join(self.numeral) # 'bII-6'
    
    def __repr__(self):
        return self.repr
    
    def __hash__(self):
        return hash(repr(self))
    
# ALWAYS run updateSatbList() if only sop,alto,ten changed or bass octave changed
# ALWAYS run updateChord() after keySig or relativeChord changed
# run updateInversion() instead of updateSatbList() if bass note letter/accidental changed
class VoicedChord:
    def __init__(self, soprano: Note | None = None, 
                       alto: Note | None = None, 
                       tenor: Note | None = None, 
                       bass: Note | None = None, 
                       relativeChord: RelativeChord | None = None, 
                       keySig: KeySig | None = None):
        
        # -- basic attributes (6)
        self.soprano = soprano
        self.alto = alto
        self.tenor = tenor
        self.bass = bass
        self.relativeChord = relativeChord
        self.keySig = keySig

        # -- calculated attributes (2)
        # self.satbList [s,a,t,b]
        # self.chord (Chord object)
        self.updateSatbList()
        self.updateChord()

    def updateSatbList(self):
        self.satbList = [self.soprano, self.alto, self.tenor, self.bass]

    # also updates self.satbList
    def updateInversion(self):
        self.updateSatbList()

        # get noOctaveNote version of self.bass and set the self.chord.bass to it
        self.chord.bass = Note.noteFromAttributes(self.bass.letter, self.bass.accidental)
        # update the inversion in the chord and relativeChord
        components = [self.chord.root, self.chord.third, self.chord.fifth, self.chord.seventh]
        inversion = components.index(self.chord.bass)
        self.chord.inversion = inversion
        self.relativeChord.inversion = inversion
        self.relativeChord.update()

    def updateChord(self):
        if self.relativeChord is None:
            self.chord = None
        else:
            self.chord = self.relativeChord.relativeChordToChord(self.keySig)

    def isI64(self):
        if self.keySig is None: return None
        elif ((self.keySig.mode == 'M') and (self.relativeChord == RelativeChord(1,'M',2)) or
            (self.keySig.mode == 'm') and (self.relativeChord == RelativeChord(1,'m',2))):
            return True
        else:
            return False

    def __repr__(self):
        return f'VoicedChord({repr(self.soprano)},{repr(self.alto)},{repr(self.tenor)},{repr(self.bass)},\
{repr(self.relativeChord)},{repr(self.keySig)}'
    
    def __hash__(self):
        return hash(repr(self))

# -------------

def test():
    print('note_classes test')

    L = []
    L.append(Note('Gb') - Note('F#')) # d2
    print(L[-1])
    L.append(Note('F#') - Note('Gb')) # ddddddddd7
    print(L[-1])

if __name__ == '__main__':
    test()