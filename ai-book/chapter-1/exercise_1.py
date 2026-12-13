#Ts vs Js: step through manually

import numpy as np 

examples = np.array([ 
    [
        [ 1,  1,  1, -1],
        [-1,  1, -1, -1],
        [-1,  1, -1, -1], #T shifted left
        [-1,  1, -1, -1]
    ], 
    [
        [-1,  1,  1,  1],
        [-1, -1,  1, -1], #T shifted right
        [-1, -1,  1, -1],
        [-1, -1,  1, -1]
    ],
    [
        [-1, -1,  1, -1],
        [-1, -1,  1, -1],
        [ 1, -1,  1, -1], #J shifted left
        [ 1,  1,  1, -1]
    ],
    [
        [-1, -1, -1,  1],
        [-1, -1, -1,  1],
        [-1,  1, -1,  1], #J shifted right
        [-1,  1,  1,  1]
    ]
])

labels = np.array([1, 1, -1, -1]) #T's should output positive values, and J's negative values.
training_inputs = np.hstack((examples.reshape(-1, 16), np.ones((len(labels), 1)))) #one row for each training example, las value of each row is our bias, set to 1. Why to 1? It works.
# print(training_inputs)

weights = np.zeros(17) 
learningRate = 1.0
trainedScores = []

for i in range(12):
    perceptron_score = np.dot([training_inputs[i % 4]], weights) #Compute perceptron output
    if (labels[i % 4] > 0):
        weights = weights + learningRate*training_inputs[i % 4] 
    else:
        weights = weights - learningRate*training_inputs[i % 4] 
    if i > 7:
        trainedScores.append(perceptron_score)

trainedScores = np.array(trainedScores)

for i in trainedScores:
    print(i[0])

