import numpy as np
import matplotlib.pyplot as plt

import magnetFunctions as mf
import structuralFunctions as sf

# Cable Parameters
nTurns = 30 # Turns per winding pack
# All units in mm
heightCable = .3370 #mm
widthCable =  1.15 #mm

# Magnetic Field
fakeField = [18,16,14,12,10,8,6,4,2] # Moving radially outwards
operatingCurrent = 48000 # 48kA

# Structural Inputs
yieldFOS = 1.2 # NASA 5012, a bit of a WAG for now
SS316CryoYield = 95000
maxStress = SS316CryoYield/yieldFOS
SS316Youngs = 3e7 #psi

#############################
# Basic Wall Sizing, Wall Per Wall
#############################

adjustedField = mf.divideField(fakeField,nTurns)
# print(f"Adjusted Field Values per Turn [T]: {adjustedField}") #Looks Good

cableLoads = mf.lorentzLoads(adjustedField, operatingCurrent) #lbf across whole cable face, 1" into the page
# print(f"Cable Loads [lbf]: {cableLoads}") #Looks Good

cableMoments = cableLoads*(widthCable ** 2)/8 #lbf*in
# print(f"Cable Moments [lbf*in]: {cableMoments}")

requiredWallThicknesses = sf.sizeWalls(cableMoments, maxStress)
# print(f"Required Wall Thicknesses [in]: {requiredWallThicknesses}")

totalThickness = np.sum(requiredWallThicknesses)
# print(f"Total Wall Thickness (in): {totalThickness}")
metricThickness = totalThickness*25.4
# print(f"Total Wall Thickness (mm): {metricThickness}")

packThickness = heightCable*nTurns + totalThickness
# print(f"Total Winding Pack Thickness (mm): {packThickness}")

# # Plot the Results for Clarity
# turns = np.arange(nTurns)

# fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(10, 8))
# fig.suptitle('Wall Thickness and Cable Loads vs. Turn Number (Turn Number Increasing Radially Outward)', fontsize=16)

# # Plot 1: Wall Thickness
# ax1.bar(turns, requiredWallThicknesses, color='skyblue')
# ax1.set_ylabel('Wall Thickness (in)', color='skyblue')
# ax1.tick_params(axis='y', labelcolor='skyblue')
# ax1.set_title('Required Wall Thicknesses')
# ax1.grid(True, axis='y')

# # Plot 2: Cable Loads
# ax2.bar(turns, cableLoads, color='lightcoral')
# ax2.set_xlabel('Turn Number')
# ax2.set_ylabel('Cable Loads (lbf)', color='lightcoral')
# ax2.tick_params(axis='y', labelcolor='lightcoral')
# ax2.set_title('Cable Loads')
# ax2.grid(True, axis='y')

# plt.tight_layout(rect=[0, 0.03, 1, 0.95]) 
# plt.show()

########################
# Packaged Wall Sizing #
########################

# Group some cables together for a given wall thickness for a more efficient load path
# Be mindful of the reduction in Ic in HTS due to stress, that may be the limiting case here




targetWall = [0.25,0.375,0.5,0.625,0.75] #in, target minimum wall thickness

# SIMPLY SUPPORTED BEAM CASE
print('Simply Supported Beam Case')
print()

startIndex = 0
wallNumber = 1

wallIndex = []
wallArray = []
groupLoads = []

for index, walls in enumerate(targetWall):
    print(f"Target Wall Thickness [in]: {targetWall[index]}")
    while startIndex < len(cableLoads) -1:
        tempLoad, tempIndex, tempWall = sf.wallGrouperSimple(cableLoads, startIndex , targetWall[index], widthCable, maxStress)
        print(f"Wall Number: {wallNumber} -- Load [lbf]: {tempLoad}, After Turn Number: {tempIndex}, Wall Thickness: {tempWall}")
        wallIndex.append(tempIndex)
        wallArray.append(tempWall)
        groupLoads.append(tempLoad)
        startIndex = tempIndex + 1
        wallNumber += 1
    
    packagedWallTotalThickness = sum(wallArray)
    print(f"Total Thickness of Structural Support Walls [in]: {packagedWallTotalThickness}")
    print(f"Total Thickness of Structural Support Walls [mm]: {packagedWallTotalThickness*25.4}")
    print(f"Total Winding Pack Thickness [in]: {packagedWallTotalThickness + heightCable*nTurns}")
    print(f"Total Winding Pack Thickness [mm]: {(packagedWallTotalThickness + heightCable*nTurns)*25.4}")
    wallIndex = []
    wallArray = []
    groupLoads = []
    startIndex = 0
    wallNumber = 1
    print()

# CANTILEVERED BEAM CASE
print()
print('Cantilevered Beam Case')
print()

startIndex = 0
wallNumber = 1

wallIndex = []
wallArray = []
groupLoads = []

for index, walls in enumerate(targetWall):
    print(f"Target Wall Thickness [in]: {targetWall[index]}")
    while startIndex < len(cableLoads) -1:
        tempLoad, tempIndex, tempWall = sf.wallGrouperCantilevered(cableLoads, startIndex , targetWall[index], widthCable, maxStress)
        print(f"Wall Number: {wallNumber} -- Load [lbf]: {tempLoad}, After Turn Number: {tempIndex}, Wall Thickness: {tempWall}")
        wallIndex.append(tempIndex)
        wallArray.append(tempWall)
        groupLoads.append(tempLoad)
        startIndex = tempIndex + 1
        wallNumber += 1
    
    packagedWallTotalThickness = sum(wallArray)
    print(f"Total Thickness of Structural Support Walls [in]: {packagedWallTotalThickness}")
    print(f"Total Thickness of Structural Support Walls [mm]: {packagedWallTotalThickness*25.4}")
    print(f"Total Winding Pack Thickness [in]: {packagedWallTotalThickness + heightCable*nTurns}")
    print(f"Total Winding Pack Thickness [mm]: {(packagedWallTotalThickness + heightCable*nTurns)*25.4}")
    wallIndex = []
    wallArray = []
    groupLoads = []
    startIndex = 0
    wallNumber = 1
    print()