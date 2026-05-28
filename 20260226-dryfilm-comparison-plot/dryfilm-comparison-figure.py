import json
import matplotlib.pyplot as plt
import numpy as np
def get_data(file_path, header = False, sample_rate = 1) :
    data = np.loadtxt(file_path, skiprows=int(header), delimiter = ",")

    x = []
    y = []
    for i in range(len(data)):
        x.append(i/sample_rate*1000)
        y.append(-data[i])

    return (x, y)
def my_normalize(data) :
    y = data
    half_index  = int(len(y) // 2)
    min_value = np.mean(y[-half_index:-1])
    peak_value = np.mean(y[0:half_index]) - min_value
    y = (y-min_value)/peak_value
    return y

start=1975
end = -1800
plt.rcParams['font.family'] = 'Linux Biolinum'

plt.rcParams['legend.fontsize'] = 18 # Legend

plt.rcParams['xtick.labelsize'] = 18 # Legend

plt.rcParams['ytick.labelsize'] = 18 # Legend
uncoated = np.loadtxt("./uncoated-fluorescence.csv", skiprows=1, delimiter = ",")
uncoated[:,1] = my_normalize(uncoated[:, 1])*0.7-0.25
uncoated[:, 0] = (uncoated[:, 0]-uncoated[0,0])*1000
x, y = get_data("./1903-1910_avg.csv", True, 2000)
x = np.array(x[start:len(x) + end])-x[start]
y = (my_normalize(y)-0.1)*1.1 +  0.25
y = y[start:len(y) + end]
plt.figure(figsize=(8, 6))
plt.plot(uncoated[:,0], uncoated[:,1], marker='o', linestyle='-', label = "Uncoated", color = (255/255, 158/255, 27/255))
plt.plot(x, y, marker='o', linestyle='-', label = "Coated",color = (104/255, 172/255, 229/255)  )
plt.xlabel("Time (ms)", fontsize = 18)
plt.ylabel("Fluorescence (a.u.)", fontsize = 18)
plt.legend()
plt.title("Fluorescence decay in coated and uncoated cell", fontsize = 24)



# Save the plot as a PNG file
output_path= "dryfilm-comparison-offset.pdf"
plt.savefig(output_path)
plt.show()

