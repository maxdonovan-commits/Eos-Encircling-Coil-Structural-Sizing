import numpy as np

# Create the best fit array for each turn in the magnet across a given field
def divideField(field, N):
        fieldData = np.asarray(field, dtype = float)
        fieldLength = len(fieldData)

        x_original = np.arange(fieldLength)

        try:
                coefficients = np.polyfit(x_original, fieldData, 1)
                slope = coefficients[0]
                intercept = coefficients[1]
        except:
                return
        
        x_new = np.linspace(0, fieldLength - 1, N)
        y_new = slope * x_new + intercept

        return y_new

# Size the wall thickness to react loads between turns based on field and Lorentz loads, assuming a 1" distance in 3D
def lorentzLoads(field, current):
        metricLoads = field*current # N/m into the page
        imperialLoads = metricLoads*0.00571
        return imperialLoads