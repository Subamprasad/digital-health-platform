import pandas as pd
import numpy as np

def generate_realistic_data(n_rows=2000):
    """Generates a realistic dataset matching the Kaggle schema."""
    np.random.seed(42)
    
    countries = ['USA', 'India', 'UK', 'Canada', 'Australia', 'Germany', 'France', 'Brazil', 'Japan', 'China']
    genders = ['Male', 'Female', 'Non-binary']
    platforms = ['Instagram', 'TikTok', 'Facebook', 'Twitter', 'Snapchat', 'LinkedIn']
    academic_levels = ['High School', 'Undergraduate', 'Graduate', 'PhD']
    relationships = ['Single', 'In a Relationship', 'Married', 'Divorced']
    
    # Base data
    data = {
        'Student_ID': range(1001, 1001 + n_rows),
        'Age': np.random.randint(18, 30, n_rows),
        'Gender': np.random.choice(genders, n_rows, p=[0.48, 0.48, 0.04]),
        'Academic_Level': np.random.choice(academic_levels, n_rows, p=[0.1, 0.6, 0.25, 0.05]),
        'Country': np.random.choice(countries, n_rows),
        'Most_Used_Platform': np.random.choice(platforms, n_rows),
        'Relationship_Status': np.random.choice(relationships, n_rows),
    }
    
    df = pd.DataFrame(data)
    
    # Generate correlated numerical data
    # Logic: 
    # - Younger people use more social media
    # - More usage -> Less sleep, Lower Mental Health, Higher Addiction Score
    
    def get_usage(age):
        base = 10 - (age - 18) * 0.2 # Younger = more usage
        noise = np.random.normal(0, 2)
        return max(0.5, min(18, base + noise))

    df['Avg_Daily_Usage_Hours'] = df['Age'].apply(get_usage).round(1)
    
    def get_sleep(usage):
        base = 8 - (usage * 0.15)
        noise = np.random.normal(0, 1)
        return max(3, min(10, base + noise))
        
    df['Sleep_Hours_Per_Night'] = df['Avg_Daily_Usage_Hours'].apply(get_sleep).round(1)
    
    def get_addiction_score(usage):
        # Scale 1-5
        base = 1 + (usage / 4)
        noise = np.random.normal(0, 0.5)
        return int(max(1, min(5, round(base + noise))))
        
    df['Addicted_Score'] = df['Avg_Daily_Usage_Hours'].apply(get_addiction_score)
    
    def get_mental_health(usage, sleep):
        # Scale 1-10
        base = 10 - (usage * 0.3) - ((8 - sleep) * 0.5)
        noise = np.random.normal(0, 1.5)
        return int(max(1, min(10, round(base + noise))))
        
    df['Mental_Health_Score'] = df.apply(lambda x: get_mental_health(x['Avg_Daily_Usage_Hours'], x['Sleep_Hours_Per_Night']), axis=1)
    
    # Conflicts depend on usage and relationship status
    def get_conflicts(row):
        base = row['Avg_Daily_Usage_Hours'] * 0.5
        if row['Relationship_Status'] in ['In a Relationship', 'Married']:
            base += 2
        noise = np.random.normal(0, 2)
        return int(max(0, round(base + noise)))
        
    df['Conflicts_Over_Social_Media'] = df.apply(get_conflicts, axis=1)
    
    # Academic Impact depends on usage and sleep
    def get_academic_impact(row):
        risk_score = row['Avg_Daily_Usage_Hours'] * 2 + (10 - row['Sleep_Hours_Per_Night']) * 3
        # Threshold
        if risk_score > 15 + np.random.normal(0, 3):
            return 'Yes'
        return 'No'
        
    df['Affects_Academic_Performance'] = df.apply(get_academic_impact, axis=1)
    
    return df

if __name__ == "__main__":
    print("Generating synthetic dataset...")
    df = generate_realistic_data()
    df.to_csv("social_media_addiction.csv", index=False)
    print("Dataset saved to social_media_addiction.csv")
