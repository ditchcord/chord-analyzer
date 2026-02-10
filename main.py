from note_classes import *

def findTriads(rootNote: Note, notesSet: set[Note], bassNote: Note) -> set[Triad]:
    notesSet = copy.copy(notesSet)
    notesSet.remove(rootNote)

    # get note interval from rootNote to every note in the set
    thirdIntervals: set[Interval] = set()
    fifthIntervals: set[Interval] = set()
    adds: set[Interval] = set()
    for note in notesSet:
        interval: Interval = note - rootNote
        # get valid 3rds
        if interval in {I.m3, I.M3}:
            thirdIntervals.add(interval)
        # get valid 5ths
        elif interval in {I.d5, I.P5, I.A5}:
            fifthIntervals.add(interval)
        # dump everything else into adds
        else:
            adds.add(note - rootNote)
    
    triads: set[Triad] = set()
    if thirdIntervals == set(): thirdIntervals.add(None)
    if fifthIntervals == set(): fifthIntervals.add(None)
    for thirdInterval in thirdIntervals:
        for fifthInterval in fifthIntervals:
            triads.add(Triad(rootNote, thirdInterval, fifthInterval, adds, bassNote))

    return triads

def findAugmented6ths(tonicNote: Note, notesSet: set[Note], bassNote: Note) -> set[Augmented6th]:
    notesSet = copy.copy(notesSet)
    notesSet.remove(tonicNote)

    # get note interval from rootNote to every note in the set
    aug4Found = False
    min6Found = False
    nationalityIntervals: set[Note] = set()
    adds = set()
    for note in notesSet:
        interval: Interval = note - tonicNote
        if interval == I.A4: aug4Found = True
        elif interval == I.m6: min6Found = True
        elif interval in {I.m3, I.A2, I.M2}:
            # get valid color (nationality) notes
            nationalityIntervals.add(interval)
        else: # dump everything else into adds
            adds.add(interval)
    
    # return nothing if either aug4 and min6 are not found
    if not (aug4Found and min6Found):
        return set()
    
    # add a aug6 chord for every nationality note found
    aug6thChords: set[Augmented6th] = set()
    if nationalityIntervals == set(): nationalityIntervals.add(None) # make italian if no nationality notes
    for nationalityInterval in nationalityIntervals:
        aug6thChords.add(Augmented6th(tonicNote, nationalityInterval, adds, bassNote))
    
    return aug6thChords
    



def notesSetToPotentialChords(notesSet: set[Note], bassNote: Note) -> set[Triad | Augmented6th]:
    potentialChords: set[Triad | Augmented6th] = set()
    for note in notesSet: # try every note as the root note (triad) and tonic note (aug6)
        triads: set[Triad] = findTriads(note, notesSet, bassNote)
        for triad in triads:
            if (triad.thirdInterval is not None or triad.fifthInterval is not None): # keep triads with at least a 3rd or 5th
                potentialChords.add(triad)

        augmented6ths: set[Augmented6th] = findAugmented6ths(note, notesSet, bassNote)
        potentialChords = potentialChords.union(augmented6ths)
    
    return potentialChords
        
def notesStringToNotesSet(notesString: str) -> set[Note]:
    notesList = notesString.split(' ')
    notesSet = {Note(noteStr).stripOctave() for noteStr in notesList}
    return notesSet

def main():
    notesString: str = input('Notes in chord separated by a space: ')
    bassNote: Note = Note(input('Bass note: '))
    notesSet: set[Note] = notesStringToNotesSet(notesString)
    potentialChords: set[Triad | Augmented6th] = notesSetToPotentialChords(notesSet, bassNote)
    print(potentialChords)

if __name__ == '__main__':
    main()

