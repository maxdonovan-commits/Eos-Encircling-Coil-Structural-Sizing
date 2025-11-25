#Size walls based on bending moment and allowable yield stress of 20K SS316L        
def sizeWalls(moment, stress):
        wallThickness = (moment*6/stress) ** 0.5
        return wallThickness

#Choose a standard pin size for wall connection
def sizePins():
       limitED = 1.5 #Edge/Diameter lower limit for sizing pins

       return

# Group walls together for minimal required structure, taking advantage of h^3 relationship in MOI
# Assumes simply supported
def wallGrouperSimple(loadArray, initialIndex, target, widthCable, maxStress):
        i = initialIndex
        wallGood = False
        load = loadArray[i]
        while not wallGood:
                moment = load*(widthCable ** 2)/8
                wall = sizeWalls(moment, maxStress)
                if wall < target:
                        i += 1
                        if i >= len(loadArray):
                                wallGood = True
                        else:
                            load = load + loadArray[i]
                else:
                        wallGood = True

        return load, i, wall

def wallGrouperCantilevered(loadArray, initialIndex, target, widthCable, maxStress):
        i = initialIndex
        wallGood = False
        load = loadArray[i]
        while not wallGood:
                moment = load*(widthCable ** 2)/2 #Needs to be updated for cantilevered beam
                wall = sizeWalls(moment, maxStress)
                if wall < target:
                        i += 1
                        if i >= len(loadArray):
                                wallGood = True
                        else:
                            load = load + loadArray[i]
                else:
                        wallGood = True

        return load, i, wall       