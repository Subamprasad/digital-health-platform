import pandas as pd
import numpy as np
import os

DATA_PATH = "social_media_addiction.csv"

def generate_dummy_data(n_rows=1000):
    """Generates a dummy dataset if the real one is missing."""
    np.random.seed(42)
    
    countries = ['USA', 'India', 'UK', 'Canada', 'Australia', 'Germany', 'France', 'Brazil', 'Japan', 'China']
    genders = ['Male', 'Female', 'Non-binary']
    platforms = ['Instagram', 'TikTok', 'Facebook', 'Twitter', 'Snapchat', 'LinkedIn']
    academic_levels = ['High School', 'Undergraduate', 'Graduate', 'PhD']
    relationships = ['Single', 'In a Relationship', 'Married', 'Divorced']
    
    data = {
        'Student_ID': range(1, n_rows + 1),
        'Age': np.random.randint(18, 30, n_rows),
        'Gender': np.random.choice(genders, n_rows),
        'Academic_Level': np.random.choice(academic_levels, n_rows),
        'Country': np.random.choice(countries, n_rows),
        'Avg_Daily_Usage_Hours': np.random.uniform(1, 15, n_rows).round(1),
        'Most_Used_Platform': np.random.choice(platforms, n_rows),
        'Affects_Academic_Performance': np.random.choice(['Yes', 'No'], n_rows, p=[0.6, 0.4]),
        'Sleep_Hours_Per_Night': np.random.uniform(4, 10, n_rows).round(1),
        'Mental_Health_Score': np.random.randint(1, 11, n_rows),
        'Relationship_Status': np.random.choice(relationships, n_rows),
        'Conflicts_Over_Social_Media': np.random.randint(0, 10, n_rows),
        'Addicted_Score': np.random.randint(1, 6, n_rows) # Assuming 1-5 scale or similar
    }
    
    # Add some correlation for realism
    df = pd.DataFrame(data)
    
    # Higher usage -> Lower mental health (roughly)
    df['Mental_Health_Score'] = df.apply(lambda x: max(1, min(10, int(x['Mental_Health_Score'] - (x['Avg_Daily_Usage_Hours'] / 5)))), axis=1)
    
    # Higher usage -> More conflicts
    df['Conflicts_Over_Social_Media'] = df.apply(lambda x: max(0, int(x['Conflicts_Over_Social_Media'] + (x['Avg_Daily_Usage_Hours'] / 3))), axis=1)
    
    return df

def load_data():
    """Loads the dataset or generates dummy data if not found."""
    if os.path.exists(DATA_PATH):
        try:
            df = pd.read_csv(DATA_PATH)
            # Basic cleaning if necessary
            return df
        except Exception as e:
            print(f"Error loading data: {e}")
            return generate_dummy_data()
    else:
        # Return dummy data for development
        return generate_dummy_data()
