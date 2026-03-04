import pandas as pd
import numpy as np
from sklearn.utils import shuffle

def augment_data(input_file, output_file, num_new_samples_per_disease=50):
    print(f"Loading data from {input_file}...")
    df = pd.read_csv(input_file)
    
    original_count = len(df)
    print(f"Original dataset size: {original_count} samples")
    
    diseases = df['prognosis'].unique()
    print(f"Found {len(diseases)} unique diseases")
    
    new_samples = []
    
    for disease in diseases:
        disease_df = df[df['prognosis'] == disease]
        
        symptom_cols = df.columns[:-1]
        symptom_probs = disease_df[symptom_cols].mean()
        
        core_symptoms = symptom_probs[symptom_probs > 0.5].index.tolist()
        
        for _ in range(num_new_samples_per_disease):
            base_sample = disease_df.sample(1).iloc[0].copy()
            active_symptoms = [col for col in symptom_cols if base_sample[col] == 1]
            
            if len(active_symptoms) > 3:
                drop_count = np.random.randint(1, 3)
                drop_symptoms = np.random.choice(active_symptoms, drop_count, replace=False)
                for sym in drop_symptoms:
                    base_sample[sym] = 0
            
            if np.random.random() < 0.1:
                non_core = [col for col in symptom_cols if col not in core_symptoms]
                if non_core:
                    noise_sym = np.random.choice(non_core)
                    base_sample[noise_sym] = 1
            
            new_samples.append(base_sample)
    
    new_df = pd.DataFrame(new_samples)
    
    combined_df = pd.concat([df, new_df], ignore_index=True)
    
    combined_df = shuffle(combined_df, random_state=42)
    
    final_count = len(combined_df)
    print(f"Generated {len(new_samples)} new samples")
    print(f"Final dataset size: {final_count} samples")
    
    # Save
    combined_df.to_csv(output_file, index=False)
    print(f"Saved augmented dataset to {output_file}")
    
    return combined_df

if __name__ == "__main__":
    augment_data('Training.csv', 'Training_Augmented.csv', num_new_samples_per_disease=100)
