from note_classes import RelativeChord

class RelativeChords:
    # --MAJOR--
    # tonic (anything can go after it)
    majorTonic = [
    RelativeChord(1,'M',0),RelativeChord(1,'M',1),RelativeChord(1,'M',2),
    RelativeChord(3,'m',0),RelativeChord(3,'m',1),RelativeChord(3,'m',2),
    RelativeChord(6,'m',0),RelativeChord(6,'m',1),RelativeChord(6,'m',2)]
    
    minorTonic = [
    RelativeChord(1,'m',0),RelativeChord(1,'m',1),RelativeChord(1,'m',2),
    RelativeChord(3,'M',0),RelativeChord(3,'M',1),RelativeChord(3,'M',2),
    RelativeChord(6,'M',0),RelativeChord(6,'M',1),RelativeChord(6,'M',2)]
    
    # tonic mixture (anything except original can go after it)
    majorTonicMixture = [
    # RelativeChord(1,'m',0),RelativeChord(1,'m',1),RelativeChord(1,'m',2), # i, originally I
    RelativeChord(3,'M',0,-1),RelativeChord(3,'M',0,-1),RelativeChord(3,'M',0,-1), # bIII, originally iii 
    RelativeChord(6,'M',0,-1),RelativeChord(6,'M',1,-1),RelativeChord(6,'M',2,-1)] # bVI, originally vi
                         
    minorTonicMixture = [
    RelativeChord(1,'M',0), # I, originally i (root position only)
    RelativeChord(3,'m',0,1),RelativeChord(3,'m',1,1),RelativeChord(3,'m',2,1), # #iii, originally III
    RelativeChord(6,'m',0,1),RelativeChord(6,'m',1,1),RelativeChord(6,'m',2,1)] # #vi, originally VI 
    
    # predominant (predominant or dom can go after it)
    majorPredominant = [
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # major neapolitan
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # minor neapolitan
    RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2),
    RelativeChord(2,'m7',0),RelativeChord(2,'m7',1),RelativeChord(2,'m7',2),RelativeChord(2,'m7',3),
    RelativeChord(4,'M',0),RelativeChord(4,'M',1),RelativeChord(4,'M',2)]
    
    minorPredominant = [
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # major neapolitan
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # minor neapolitan
    RelativeChord(2,'dim',0),RelativeChord(2,'dim',1),RelativeChord(2,'dim',2),
    RelativeChord(2,'dim7',0),RelativeChord(2,'dim7',1),RelativeChord(2,'dim7',2),RelativeChord(2,'dim7',3),
    RelativeChord(4,'m',0),RelativeChord(4,'m',1),RelativeChord(4,'m',2),
    RelativeChord(4,'M',0),RelativeChord(4,'M',1),RelativeChord(4,'M',2)]
    
    # predominant mixture (predominant [except original] or dom can go after it)
    majorPredominantMixture = [
    RelativeChord(2,'dim',0),RelativeChord(2,'dim',1),RelativeChord(2,'dim',2), # ii°, originally ii 
    RelativeChord(2,'dim7',0),RelativeChord(2,'dim7',1),RelativeChord(2,'dim7',2),RelativeChord(2,'dim7',3), # ii°7, originally ii
    RelativeChord(2,'m7b5',0),RelativeChord(2,'m7b5',1),RelativeChord(2,'m7b5',2),RelativeChord(2,'m7b5',3), # iiØ7, originally ii
    RelativeChord(4,'m',0),RelativeChord(4,'m',1),RelativeChord(4,'m',2)] # iv mixture IV original

    minorPredominantMixture = [
    RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2), # ii, originally ii°
    RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2)] # IV, originally iv
    
    # dominant (dominant or tonic can go after it)
    majorDominant = [
    RelativeChord(5,'M',0),RelativeChord(5,'M',1),RelativeChord(5,'M',2),
    RelativeChord(5,'Mm7',0),RelativeChord(5,'Mm7',1),RelativeChord(5,'Mm7',2),RelativeChord(5,'Mm7',3),
    RelativeChord(7,'dim',0),RelativeChord(7,'dim',1),RelativeChord(7,'dim',2),
    RelativeChord(7,'dim7',0),RelativeChord(7,'dim7',1),RelativeChord(7,'dim7',2),RelativeChord(7,'dim7',3),
    RelativeChord(7,'m7b5',0),RelativeChord(7,'m7b5',1),RelativeChord(7,'m7b5',2),RelativeChord(7,'m7b5',3)]

    minorDominant = [
    RelativeChord(5,'M',0),RelativeChord(5,'M',1),RelativeChord(5,'M',2),
    RelativeChord(5,'Mm7',0),RelativeChord(5,'Mm7',1),RelativeChord(5,'Mm7',2),RelativeChord(5,'Mm7',3),
    RelativeChord(7,'dim',0),RelativeChord(7,'dim',1),RelativeChord(7,'dim',2),
    RelativeChord(7,'dim7',0),RelativeChord(7,'dim7',1),RelativeChord(7,'dim7',2),RelativeChord(7,'dim7',3),
    RelativeChord(7,'m7b5',0),RelativeChord(7,'m7b5',1),RelativeChord(7,'m7b5',2),RelativeChord(7,'m7b5',3),
    RelativeChord(7,'M',0,-1),RelativeChord(7,'M',1,-1),RelativeChord(7,'M',2,-1), # bVII
    RelativeChord(7,'Mm7',0,-1),RelativeChord(7,'Mm7',1,-1),RelativeChord(7,'Mm7',2,-1),RelativeChord(7,'Mm7',3,-1), # bVII7
    ]

    # dominant mixture (dominant [except original] or tonic can go after it)
    majorDominantMixture = [
    # RelativeChord(7,'M',0,-1),RelativeChord(7,'M',1,-1),RelativeChord(7,'M',2,-1), # bVII, originally vii°
    # RelativeChord(7,'Mm7',0,-1),RelativeChord(7,'Mm7',1,-1),RelativeChord(7,'Mm7',2,-1),RelativeChord(7,'Mm7',3,-1), # bVII7, originally vii°
    ]

    # just V and V7 chords (for neapolitan and cad64 tendencies)
    fiveChords = [
    RelativeChord(5,'M',0),RelativeChord(5,'M',1),RelativeChord(5,'M',2),
    RelativeChord(5,'Mm7',0),RelativeChord(5,'Mm7',1),RelativeChord(5,'Mm7',2),RelativeChord(5,'Mm7',3)]

    # all mixture chords
    majorMixture = [
    # RelativeChord(1,'m',0),RelativeChord(1,'m',1),RelativeChord(1,'m',2), # i, originally I
    RelativeChord(3,'M',0,-1),RelativeChord(3,'M',0,-1),RelativeChord(3,'M',0,-1), # bIII, originally iii 
    RelativeChord(6,'M',0,-1),RelativeChord(6,'M',1,-1),RelativeChord(6,'M',2,-1), # bVI, originally vi
    RelativeChord(2,'dim',0),RelativeChord(2,'dim',1),RelativeChord(2,'dim',2), # ii°, originally ii 
    RelativeChord(2,'dim7',0),RelativeChord(2,'dim7',1),RelativeChord(2,'dim7',2),RelativeChord(2,'dim7',3), # ii°7, originally ii
    RelativeChord(2,'m7b5',0),RelativeChord(2,'m7b5',1),RelativeChord(2,'m7b5',2),RelativeChord(2,'m7b5',3), # iiØ7, originally ii
    RelativeChord(4,'m',0),RelativeChord(4,'m',1),RelativeChord(4,'m',2), # iv mixture IV original
    # RelativeChord(7,'M',0,-1),RelativeChord(7,'M',1,-1),RelativeChord(7,'M',2,-1), # bVII, originally vii°
    # RelativeChord(7,'Mm7',0,-1),RelativeChord(7,'Mm7',1,-1),RelativeChord(7,'Mm7',2,-1),RelativeChord(7,'Mm7',3,-1) # bVII7, originally vii°
    ]

    minorMixture = [
    RelativeChord(1,'M',0), # I, originally i (root position only)
    # RelativeChord(3,'m',0,1),RelativeChord(3,'m',1,1),RelativeChord(3,'m',2,1), # #iii, originally III
    # RelativeChord(6,'m',0,1),RelativeChord(6,'m',1,1),RelativeChord(6,'m',2,1), # #vi, originally VI 
    # RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2), # ii, originally ii°
    # RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2)] # IV, originally iv
    ]

    # --MINOR--
    minorTonic = [
    RelativeChord(1,'m',0),RelativeChord(1,'m',1),RelativeChord(1,'m',2),
    RelativeChord(3,'M',0),RelativeChord(3,'M',1),RelativeChord(3,'M',2),
    RelativeChord(6,'M',0),RelativeChord(6,'M',1),RelativeChord(6,'M',2)]
                         
    minorTonicMixture = [
    RelativeChord(1,'M',0), # I, originally i (root position only)
    RelativeChord(3,'m',0,1),RelativeChord(3,'m',1,1),RelativeChord(3,'m',2,1), # #iii, originally III
    RelativeChord(6,'m',0,1),RelativeChord(6,'m',1,1),RelativeChord(6,'m',2,1)] # #vi, originally VI 
    
    minorPredominant = [
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # major neapolitan
    RelativeChord(2,'M',0,-1),RelativeChord(2,'m',1,-1), # minor neapolitan
    RelativeChord(2,'dim',0),RelativeChord(2,'dim',1),RelativeChord(2,'dim',2),
    RelativeChord(2,'dim7',0),RelativeChord(2,'dim7',1),RelativeChord(2,'dim7',2),RelativeChord(2,'dim7',3),
    RelativeChord(4,'m',0),RelativeChord(4,'m',1),RelativeChord(4,'m',2),
    RelativeChord(4,'M',0),RelativeChord(4,'M',1),RelativeChord(4,'M',2)]

    minorPredominantMixture = [
    RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2), # ii, originally ii°
    RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2)] # IV, originally iv

    minorMixture = [
    RelativeChord(1,'M',0), # I, originally i (root position only)
    RelativeChord(7,'M',0,-1),RelativeChord(7,'M',1,-1),RelativeChord(7,'M',2,-1), # bVII
    RelativeChord(7,'Mm7',0,-1),RelativeChord(7,'Mm7',1,-1),RelativeChord(7,'Mm7',2,-1),RelativeChord(7,'Mm7',3,-1), # bVII7
    # RelativeChord(3,'m',0,1),RelativeChord(3,'m',1,1),RelativeChord(3,'m',2,1), # #iii, originally III
    # RelativeChord(6,'m',0,1),RelativeChord(6,'m',1,1),RelativeChord(6,'m',2,1), # #vi, originally VI 
    # RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2), # ii, originally ii°
    # RelativeChord(2,'m',0),RelativeChord(2,'m',1),RelativeChord(2,'m',2)] # IV, originally iv
    ]

    # --Other categories--
    dominant = [
    RelativeChord(5,'M',0),RelativeChord(5,'M',1),RelativeChord(5,'M',2),
    RelativeChord(5,'Mm7',0),RelativeChord(5,'Mm7',1),RelativeChord(5,'Mm7',2),RelativeChord(5,'Mm7',3),
    RelativeChord(7,'dim',0),RelativeChord(7,'dim',1),RelativeChord(7,'dim',2),
    RelativeChord(7,'dim7',0),RelativeChord(7,'dim7',1),RelativeChord(7,'dim7',2),RelativeChord(7,'dim7',3),
    RelativeChord(7,'m7b5',0),RelativeChord(7,'m7b5',1),RelativeChord(7,'m7b5',2),RelativeChord(7,'m7b5',3)]

    # just V and V7 chords (for neapolitan and cad64 tendencies)
    fiveChords = [
    RelativeChord(5,'M',0),RelativeChord(5,'M',1),RelativeChord(5,'M',2),
    RelativeChord(5,'Mm7',0),RelativeChord(5,'Mm7',1),RelativeChord(5,'Mm7',2),RelativeChord(5,'Mm7',3)]