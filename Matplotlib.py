#Matplotlib- 'pip3 install matplotlib"
import matplotlib
print(matplotlib.__version__)

import matplotlib.pyplot as plt
import numpy as np
xpoints = np.array([1,11])
ypoints = np.array([3,10])
plt.plot(xpoints,ypoints)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
ypoints=np.array([3,8,1,10]) #Since no X values are given, matplotlib automatically uses default values,X = [0, 1, 2, 3].
plt.plot(ypoints,marker='*',color='red',markerfacecolor= 'black',markeredgecolor='silver',markersize=30,linestyle = 'dashed')
plt.grid(color='green', linestyle='--', linewidth=1)
plt.gca().set_facecolor("lightyellow")
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100])
y=np.array([240,250,260,270,280])
plt.plot(x,y)
plt.title("Sports watch data")
plt.xlabel(("Average pulse"))
plt.ylabel(("Calorie burnage"))
plt.grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100])
y=np.array([240,250,260,270,280])
plt.scatter(x,y)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array(["A","B","C","D"])
y=np.array([3,8,1,10])
plt.bar(x,y)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.random.normal(170,10,250)
plt.hist(x)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
y=np.array([35,25,25,15])
mylabels=["apple","banana","cherry","dates"]
mycolors=["red","yellow","hotpink","#9F3E3E"]
plt.pie(y,labels= mylabels,colors=mycolors)
plt.show()