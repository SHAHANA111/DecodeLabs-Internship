import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

VOCABULARY = ["Python", "Machine Learning", "Web Development", "Cloud Computing", "Data Science"]

# tem dataset
items_database = {
    "Course A: Intro to Python & Data Science": [1, 1, 0, 0, 1],
    "Course B: Full-Stack Web Development":     [0, 0, 1, 1, 0],
    "Course C: Advanced Machine Learning Hub":  [0, 1, 0, 0, 1],
    "Course D: Cloud Architecture Foundations": [0, 0, 0, 1, 0],
    "Course E: Django & Backend Web Engines":   [1, 0, 1, 0, 0]
}

def get_user_vector():
    """Prompt the user for their interests and build a preference vector."""
    print("Welcome to the DecodeLabs AI Recommendation Engine!")
    print("Please select your interests from our verified vocabulary attributes.\n")
    
    user_vector = []
    for trait in VOCABULARY:
        while True:
            response = input(f"Are you interested in '{trait}'? (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                user_vector.append(1)
                break
            elif response in ['no', 'n']:
                user_vector.append(0)
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
                
    return np.array(user_vector).reshape(1, -1)

def generate_recommendations(user_vector):
    """Calculate similarity scores and rank items."""
    scores = {}
    
    for item_name, item_vector in items_database.items():
        item_vector_arr = np.array(item_vector).reshape(1, -1)
        
        similarity = cosine_similarity(user_vector, item_vector_arr)[0][0]
        scores[item_name] = similarity
        
    ranked_recommendations = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return ranked_recommendations


if __name__ == "__main__":
    user_pref_vector = get_user_vector()
    
    recommendations = generate_recommendations(user_pref_vector)
    
    print("\n=============================================")
    print("      YOUR PERSONALIZED RECOMMENDATIONS      ")
    print("=============================================\n")
    
    has_match = False
    for rank, (item, score) in enumerate(recommendations, 1):
        if score > 0: 
            print(f"{rank}. {item} (Match Confidence: {score*100:.1f}%)")
            has_match = True
            
    if not has_match:
        print("No exact matches found for your combination. Try selecting a broader set of skills!")


        # my output 
        
# Are you interested in 'Python'? (yes/no): yes
# Are you interested in 'Machine Learning'? (yes/no): yes
# Are you interested in 'Web Development'? (yes/no): no
# Are you interested in 'Cloud Computing'? (yes/no): no
# Are you interested in 'Data Science'? (yes/no): no

# =============================================
#       YOUR PERSONALIZED RECOMMENDATIONS      
# =============================================

# 1. Course A: Intro to Python & Data Science (Match Confidence: 81.6%)
# 2. Course C: Advanced Machine Learning Hub (Match Confidence: 50.0%)
# 3. Course E: Django & Backend Web Engines (Match Confidence: 50.0%)
# PS D:\python_practice\DecodeLab> 