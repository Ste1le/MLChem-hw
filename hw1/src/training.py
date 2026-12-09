import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, root_mean_squared_error

def plot_prediction(y_true: np.array, y_pred: np.array, save_path: str=None):
    r2 = r2_score(y_true, y_pred)
    # text annotation setup
    plt.title(r"True values vs predicted values ($R^2$ = " + f'{r2:.4f}' + ')')
    plt.xlabel("True values")
    plt.ylabel("Predicted values")
    # plot the scatter and line
    plt.scatter(y_true, y_pred, c='red', marker='o')
    plt.plot(y_true, y_true, 'b--')
    # show the plot!
    plt.savefig(save_path if save_path else 'pred.png')

def train_model(X_train, y_true_train) -> object:
    ### BEGIN YOUR SOLUTION ###
    raise NotImplementedError()
    ### END YOUR SOLUTION ###

def evaluate_model(model: LinearRegression, X, y_true, mode: str, save_path: str=None):
    ### BEGIN YOUR SOLUTION ###
    raise NotImplementedError()
    ### END YOUR SOLUTION ###