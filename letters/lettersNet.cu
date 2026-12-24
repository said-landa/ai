#include <iostream>

int main() {
    std::cout << "Neural network initialized." << std::endl;
    const int inputSize = 784; //our neural network will see a letter as 784 numbers. 
    const int hiddenSize = 128; //hyperparameter--a design choice we make. Too few neurons may limit what the network can learn. More neurons increase computational cost and learning capacity.
    const int outputSize = 26; //well treat uppercase and lowercase versions of a letter as the same cateogry

    float inputs[inputSize] = {}; 
    float hidden[hiddenSize] = {};
    float outputs[outputSize] = {};

    float hiddenWeights[hiddenSize][inputSize] = {}; //two-dimensional array
    float hiddenBiases[hiddenSize] = {}


    return 0;
}