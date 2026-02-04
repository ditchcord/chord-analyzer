from data_classes import *

import copy
from functools import total_ordering # supplies missing greater than functions

########
#CLASSES
########

class Interval: # DO NOT MUTATE Interval objects
    MmSizes = {2,3,6,7} # major minor diminished augmented
    PSizes = {1,4,5,8} # perfect diminished augmented

    # no. of semitones for a Major x (size 2,3,6,7) or Perfect x (size 0,4,5,8)
    defaultSteps = {1:0,2:2,3:4,4:5,5:7,6:9,7:11,8:12}
    
    # modifiers are how many extra semitones to change after the defaultSteps
    MmTypeModifiers = {'d':-2,'m':-1,'M':0,'A':1}
    PTypeModifiers = {'d':-1,'P':0,'A':1}

    def __init__(self, interval: str):    
        # -- basic attributes (2)
        self.type = interval[0] # major minor diminished perfect augmented
        self.size = int(interval[1]) # 1,2,3,4,5,6,7,8

        # -- calculated attributes (2)
        # self.steps - interval in semitones
        if self.size in Interval.MmSizes:
            self.steps =  Interval.defaultSteps[self.size] + Interval.MmTypeModifiers[self.type]
        else: # in PSizes
            self.steps = Interval.defaultSteps[self.size] + Interval.PTypeModifiers[self.type]
        
        # self.letterSteps - no. of letters to move up {1:0,2:1,3:2,4:3,5:4,6:5,7:6,8:7}
        if self.size == 0:
            self.letterSteps = 0
        else:
            self.letterSteps = self.size - 1
    
    def __str__(self): # 'm3'
        return f'{self.type}{self.size}'

    def __repr__(self): # "Interval('m3')"
        return f"Interval('{self.type}{self.size}')"

# common intervals cache
class I:
    P1 = Interval('P1') # 0 semitones
    m2 = Interval('m2') # 1 semitones
    M2 = Interval('M2') # 2 semitones
    m3 = Interval('m3') # 3 semitones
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
    
class NoOctaveNote(): # Mutable because no calculated attributes
    letters = 'CDEFGAB'
    semisFromC = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    
    def __init__(self, letter: str, accidental: int):  
        # -- basic attributes (2)
        self.letter = letter # 'C'
        self.accidental = accidental # <0: flat, 0: natural, >0: sharp
    
    def acciString(self): # natural: '' sharp: '#' double-flat: 'bb' (used for __str__)
        if self.accidental == 0:
            return ''
        elif self.accidental < 0:
            return 'b'*abs(self.accidental)
        else:
            return '#'*abs(self.accidental)
    
    # input a NoOctaveNote and get back the list of Notes (with octave) that are within the range
    # NoOctaveNote('A',0), Ranges.rangeDict[0] (soprano)
    def getNotesWithinRange(self, noteRange: range):  
        lowerBound = min(noteRange)
        higherBound = max(noteRange)
        guessNote = Note(self.letter, self.accidental, 0) # 0th octave should be low enough
        
        # move guessNote up and append to result list if its within bounds
        result = []
        while guessNote <= higherBound:
            if lowerBound <= guessNote <= higherBound:
                result.append(copy.copy(guessNote))
            guessNote.octave += 1
            guessNote.update()
        return result
    
    def __str__(self): # Ab
        return f'{self.letter}{self.acciString()}'

    def __repr__(self): # Note('A', -1)
        return f"NoOctaveNote('{self.letter}',{self.accidental})"
    
    # equal with NoOctaveNote or Note if same letter & accidental
    def __eq__(self, other):
        if isinstance(other, NoOctaveNote):
            return str(self) == str(other)
        if isinstance(other, Note):
            return (self.letter == other.letter) and (self.accidental == other.accidental)
        return False
    
    def __hash__(self):
        return hash(str(self))
    
    def __add__(self, other: Interval):
        # do all calculations with a real Note so that accidental and absPitch will work
        noteWithOctave = Note(self.letter, self.accidental, 0)
        
        # letter
        currLetterIndex = Note.letters.index(noteWithOctave.letter) # int
        lettSteps = other.letterSteps # int
        newLetterIndex = (currLetterIndex + lettSteps) % len(Note.letters)
        newLetter = Note.letters[newLetterIndex]
        
        # octave
        # increment octave if alphabet looped over
        if len(Note.letters) <= currLetterIndex + lettSteps:
            newOctave = (noteWithOctave.octave + 1) 
        else: newOctave = noteWithOctave.octave
        
        # accidental
        # get the absPitch of the new note before adjusting accidental and find the discrepancy
        noteBeforeAccidental = Note(newLetter, noteWithOctave.accidental, newOctave)
        acciDelta = (noteWithOctave.absPitch + other.steps) - noteBeforeAccidental.absPitch
        newAccidental = noteWithOctave.accidental + acciDelta
        
        return NoOctaveNote(newLetter, newAccidental)

@total_ordering # supplies missing greater than functions
class Note(NoOctaveNote): # ALWAYS run updateNote() after editing basic attributes
    def __init__(self, letter: str, accidental: int, octave: int):
        # -- basic attributes (3)
        self.letter: str = letter # {'C','D','E','F','G','A','B'}
        self.accidental: int = accidental # <0: flat, 0: natural, >0: sharp
        self.octave: int = octave

        # calculated attributes (2)
        # self.absPitch (semitones from C-1)
        # self.repr
        self.update()
    
    # run every time a basic attribute changes
    def update(self):
        self.absPitch = 12 + self.octave*12 + Note.semisFromC[self.letter] + self.accidental
        self.repr = f"Note('{self.letter}',{self.accidental},{self.octave})"
    
    # how many pixels away from C4 is this note? (staff notes rendering)
    def getNoteOffsetY(self, staffLineSpacingHalf: int):
        dOctave = self.octave - 4
        dLetter = Note.letters.index(self.letter) # same as currLetterIndex
        dSpaces = (dOctave * 7) + dLetter
        return -(staffLineSpacingHalf * dSpaces)
    
    def __str__(self): # Ab4
        return f'{self.letter}{self.acciString()}{self.octave}'

    def __repr__(self): # Note('A', -1, 4)
        return self.repr
    
    # equal with Note if same absPitch
    # equal with NoOctaveNote if same letter & accidental
    # equal with int if absPitch is that int
    def __eq__(self, other): 
        if isinstance(other, Note):
            return self.absPitch == other.absPitch
        if isinstance(other, NoOctaveNote):
            return (self.letter == other.letter) and (self.accidental == other.accidental)
        elif isinstance(other, int):
            return self.absPitch == other
        else: return False
    
    # compare absPitch with other Note or absPitch int
    def __lt__(self, other):
        if isinstance(other, Note):
            return self.absPitch < other.absPitch
        elif isinstance(other, int):
            return self.absPitch < other
        else: raise TypeError('can only compare Note to a Note or absPitch')
    
    def __add__(self, other: Interval):
        if not isinstance(other, Interval):
            raise TypeError('can only add Interval object to a Note')
    
        # letter
        currLetterIndex = Note.letters.index(self.letter) # int
        lettSteps = other.letterSteps # int
        newLetterIndex = (currLetterIndex + lettSteps) % len(Note.letters)
        newLetter = Note.letters[newLetterIndex]
        
        # octave
        # increment octave if alphabet looped over
        if len(Note.letters) <= currLetterIndex + lettSteps:
            newOctave = (self.octave + 1) 
        else: newOctave = self.octave
        
        # accidental
        # get the absPitch of the new note before adjusting accidental and find the discrepancy
        noteBeforeAccidental = Note(newLetter, self.accidental, newOctave)
        acciDelta = (self.absPitch + other.steps) - noteBeforeAccidental.absPitch
        newAccidental = self.accidental + acciDelta
        return Note(newLetter, newAccidental, newOctave)
    
    def __hash__(self): # doesn't get inherited?
        return hash(repr(self))

# data class
class Ranges:
    rangeDict = {0: range(Note('C',0,4).absPitch, Note('A',0,5).absPitch+1), # S: C4-A5
                 1: range(Note('G',0,3).absPitch, Note('E',0,5).absPitch+1), # A: G3-E5
                 2: range(Note('C',0,3).absPitch, Note('A',0,4).absPitch+1), # T: C3-A4
                 3: range(Note('E',0,2).absPitch, Note('C',0,4).absPitch+1)} # B: E2-C4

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

    def __init__(self, tonic: NoOctaveNote, modeName: str):
        # -- basic attributes (2)
        self.tonic = tonic
        self.modeName = modeName

        # -- calculated attributes (3)
        # (1) self.relativeScale - tuple of intervals from tonic
        self.relativeScale: tuple = KeySig.relativeScaleDict[modeName]
        
        # (2) self.scale - list of NoOctaveNotes in scale degree order [NoOctaveNote(C,0),NoOctaveNote(D,0)...]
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
        for noOctaveNote in self.scale:
            if 0 < noOctaveNote.accidental:
                # list comprehension to add letter multiple times if double accidental
                sharps.extend([noOctaveNote.letter for _ in range(noOctaveNote.accidental)])
            elif noOctaveNote.accidental < 0:
                flats.extend([noOctaveNote.letter for _ in range(abs(noOctaveNote.accidental))])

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
        return f'{letter}{self.tonic.acciString()}{appendix}'
    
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
                guessNote = Note(self.scale[scaleDegree].letter, self.scale[scaleDegree].accidental, guessOctave) 
                if guessNote in noteRange:
                    result.append(guessNote)
            guessOctave += 1
        return result

class Augmented6th:
    pass

class NonTriad: # any chord with [m3 or M3] missing, or NO 5th
    pass

class Triad:
    # self.thirdInterval for detecting m, M, or 5 chord
    # self.fifthInterval: intervals if 5th is different eg. b5, #5
    # self.adds include ALL notes outside the main triad
    def __init__(self, rootNote: NoOctaveNote, thirdInterval: Interval | None, fifthInterval: Interval=Interval('P5'), 
                 bassNote: NoOctaveNote=None, adds: list[NoOctaveNote]=[]):
        # -- basic attributes (5)
        self.rootNote = rootNote
        self.thirdInterval = thirdInterval # must be m3, M3, None
        self.bassNote = rootNote if bassNote==None else bassNote # assign root to bass if unspecified
        self.fifthInterval = fifthInterval
        self.adds = adds


    def __str__(self): # Cdim7-2
        return f'{self.root}{self.style}-{self.inversion}'

    def __repr__(self):
        return f"Chord({repr(self.root)},'{self.style}',{self.inversion})"
    
    def __hash__(self):
        return hash(repr(self))

    def printNotesInChord(self):
        print(f'bass:{self.bass}, root:{self.root}, 3rd:{self.third}, 5th:{self.fifth}, 7th:{self.seventh}')
    
    # take in a Chord eg. Chord(NoOctaveNote('C',0),'m',0)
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
        
        print(self.style)

    # eg. RelativeChord(5,'Mm7',1) --> ('V','65')
    # eg. RelativeChord(2,'M',1,-1) --> ('bII','6')
    def updateNumeral(self):
        # accidental (if applicable)
        if self.accidental < 0:
            acciString = 'b' * abs(self.accidental)
        elif 0 < self.accidental:
            acciString = '#' * self.accidental
        else: acciString = ''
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
        self.numeral: tuple = f'{acciString}{numeral}{dim}', inversion
    
    def updateRepr(self):
        if self.accidental == 0:
            self.repr = f'RelativeChord({self.scaleDegree},{self.style},{self.inversion})'
        else:
            self.repr = f'RelativeChord({self.scaleDegree},{self.style},{self.inversion},{self.accidental})'

    # take in a KeySig and RelativeChord object, return a Chord object
    def relativeChordToChord(self, keySig: KeySig):
        root: NoOctaveNote = copy.copy(keySig.scale[self.scaleDegree])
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
        self.chord.bass = NoOctaveNote(self.bass.letter, self.bass.accidental)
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
    pass
    # KeySig test
    # a = KeySig(NoOctaveNote('G',0), 'lydian')
    # print(a.tonic, a.relativeScale, a.scale, a.fifths)
    # print('z', KeySig.getAllDiatonicNotesWithinRange(a, Ranges.rangeDict[0]))

if __name__ == '__main__':
    test()