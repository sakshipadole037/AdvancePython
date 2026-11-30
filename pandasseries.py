import pandas as pd
import numpy as np

class PandasOperations:

    def perform_operations(self):

        # Create a Series of 10 random numbers
        data = np.random.randint(1, 100, 10)
        s = pd.Series(data)

        print("Original Series:")
        print(s)

        # Indexing
        print("\nElement at index 3:")
        print(s[3])

        # Filtering
        print("\nNumbers greater than 50:")
        print(s[s > 50])

        # Statistical operations
        print("\nMean:", s.mean())
        print("Median:", s.median())
        print("Minimum:", s.min())
        print("Maximum:", s.max())


obj = PandasOperations()
obj.perform_operations()