from note_classes import *

def notesSetToPotentialChords(notesSet: set[NoOctaveNote], bassNote: NoOctaveNote) -> set[Triad | Augmented6th]:
    pass

def notesStringToNotesSet(notesString: str) -> set[NoOctaveNote]:
    notesList = notesString.split(' ')
    noteStringsSet = set(notesList)
    notesSet = [NoOctaveNote(noteStr) for noteStr in noteStringsSet]
    return notesSet

def main():
    notesString = input('Notes in chord separated by a space: ')
    notesSet = notesStringToNotesSet(notesString)
    bassNote = input('Bass note: ')
    potentialChords = notesSetToPotentialChords(notesSet, bassNote)

if __name__ == '__main__':
    main()

