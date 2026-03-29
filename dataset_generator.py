import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    
'study_hours': np.random.randint(1,10,5000),
'attendance': np.random.randint(40,100,5000),
'internal_marks': np.random.randint(30,100,5000),
'assignment': np.random.randint(30,100,5000),
'previous_score': np.random.randint(30,100,5000),
'quiz_marks': np.random.randint(30,100,5000),
'practical_marks': np.random.randint(30,100,5000),
'sleep_hours': np.random.randint(4,9,5000),
'stress': np.random.randint(1,5,5000),
'motivation': np.random.randint(1,5,5000),
'health': np.random.randint(1,5,5000),
'internet_usage': np.random.randint(1,5,5000),
'extra_activities': np.random.randint(0,2,5000),
'parent_support': np.random.randint(1,5,5000),
'study_environment': np.random.randint(1,5,5000)

}

df = pd.DataFrame(data)

df['result'] = (
    df['study_hours'] +
    df['attendance'] +
    df['internal_marks'] +
    df['assignment']
) > 200

df['result'] = df['result'].astype(int)

df.to_csv("dataset.csv",index=False)

print("Dataset Created Successfully")