import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class CustomerChurnAnalysis:

    def perform_analysis(self):

        # Load dataset
        df = pd.read_csv("customer_churn.csv")

        print("Original Dataset:")
        print(df.head())

        # Check missing values
        print("\nMissing Values:")
        print(df.isnull().sum())

        # Remove duplicate records
        df = df.drop_duplicates()

        # Handle missing values
        for col in df.columns:
            if df[col].dtype == "object":
                df[col] = df[col].fillna(df[col].mode()[0])
            else:
                df[col] = df[col].fillna(df[col].mean())

        print("\nCleaned Dataset:")
        print(df.head())

        # Summary statistics
        print("\nSummary Statistics:")
        print(df.describe(include="all"))

        # Churn analysis
        if "Churn" in df.columns:
            print("\nChurn Count:")
            print(df["Churn"].value_counts())

            df["Churn"].value_counts().plot(
                kind="bar", title="Customer Churn Analysis"
            )
            plt.xlabel("Churn")
            plt.ylabel("Number of Customers")
            plt.show()

        # Visualisation
        df.select_dtypes(include=np.number).hist(
            figsize=(10, 8)
        )
        plt.tight_layout()
        plt.show()


obj = CustomerChurnAnalysis()
obj.perform_analysis()