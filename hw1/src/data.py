from typing import Tuple, Union
import numpy as np
import pandas as pd

R = 8.314    # ideal gas constant
KCAL_TO_KJ = 4.184    # energy unit conversion

def prepare_data(in_df: pd.DataFrame, temperature: float=298.0) -> Tuple[pd.DataFrame, pd.Series]:
    ### BEGIN YOUR SOLUTION ###
    raise NotImplementedError()
    ### END YOUR SOLUTION ###

def normalize(
    X_train: Union[pd.DataFrame, np.array], X_test: Union[pd.DataFrame, np.array]
) -> Tuple[np.array, np.array]:
    from sklearn.preprocessing import StandardScaler
    ### BEGIN YOUR SOLUTION ###
    raise NotImplementedError()
    ### END YOUR SOLUTION ###