from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense, ReLU

#testing visualizer from book
#just tesing the activation function of relu 
#also testing the visualizer

"""
model = Sequential()
model.add(Dense(10, input_shape=(13,)))
model.add(ReLU())  #relu is an activation function that turns any negatives into zero also used to create more linear relationships
model.add(Dense(10))
model.add(ReLU())
model.add(Dense(1)) #here is the output layer and we don;t use relu on the output
""" 

#^^^^ can be rewritten as
model = Sequential()
model.add(Dense(10, input_shape=(13,), activation='relu'))
model.add(Dense(10, activation='relu'))
model.add(Dense(1))  #output layer


#here is a built in visualizer to see if you built what you actually are meaning to build
model.summary()

#this is the cool part where we use gradient decent and mean square error and root mean square propterty to
#calculate loss difference and get closer to convergence (where the loss platautes and we have a model that can pretidct stuff)
model.compile(loss='mse', optimizer='rmsprop')

