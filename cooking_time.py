import streamlit as st
import pickle
import pandas as pd
import numpy as np

#Load trained model
model = pickle.load(open("Cooking_Time_Prediction.pkl", "rb"))


#Ingredient category mapping
ingredient_categories = {
    #Protein
    "chicken": "protein",

    #Vegetables
    "onion": "vegetable",
    "carrot": "vegetable",
    "pepper": "vegetable",
    "beans": "vegetable",
    "potato": "vegetable",
    "tomato": "vegetable",
    "mushroom":"vegetable",

    #Carbs
    "pasta": "carb",

    #Dairy
    "cheese": "dairy"
}
cooking_methods = ["bake","boil","fry","grill","steam"]

#Streamlit

st.title("Cooking Time Prediction")

#User input fields
Total_weights = st.number_input("Total Weight (g)", min_value=0)
number_of_steps = st.number_input("Number of Steps", min_value=1)
Temperature = st.number_input("Temperature", min_value=0)
complexity_level = st.number_input("Complexity Level (1-3)", min_value=1, max_value=3)
method_complexity =st.number_input("method_complexity(1-4)",min_value=1,max_value=4)


#Ingredients input
ingredient_list = list(ingredient_categories.keys())
selected_ingredients = st.multiselect("Select Ingredients", ingredient_list)

ingredient_grams = {}
for ing in selected_ingredients:
    grams = st.number_input(f"Enter weight for {ing} (grams)", min_value=0)
    ingredient_grams[ing] = grams
selected_method = st.selectbox("Select Cooking Method", cooking_methods)



feature_columns = [
'Total_weights','number_of_steps', 'Temperature',
'complexity_level',
'protein_count', 'vegetable_count','carb_count', 'dairy_count',
'protein_g','vegetable_g','carb_g','dairy_g',
'beans','carrot','cheese','chicken','mushroom','onion',
'pasta','pepper','potato','tomato',
'tomato_g','chicken_g','pepper_g','cheese_g','carrot_g',
'potato_g','pasta_g','onion_g','beans_g','mushroom_g',
'cooking_method_bake', 'cooking_method_boil', 'cooking_method_fry',
'cooking_method_grill', 'cooking_method_steam','method_complexity'
]

X_new = pd.DataFrame(np.zeros((1, len(feature_columns))), columns=feature_columns)

# Fill numeric fields
X_new["Total_weights"] = Total_weights
X_new["number_of_steps"] = number_of_steps
X_new["Temperature"] = Temperature
X_new["complexity_level"] = complexity_level
X_new["method_complexity"]= method_complexity

#Calculate ingredient groups
group_counts = {
    "protein": 0, "vegetable": 0, "carb": 0,
    "dairy": 0
}
group_grams = {
    "protein": 0, "vegetable": 0, "carb": 0,
    "dairy": 0
}


for ing, grams in ingredient_grams.items():
    if ing not in ingredient_categories:
        continue   

    group = ingredient_categories[ing]
    group_counts[group] += 1
    group_grams[group] += grams

# Fill into dataframe
for group in group_counts:
    X_new[f"{group}_count"] = group_counts[group]
    X_new[f"{group}_g"] = group_grams[group]

method_col = "cooking_method_" + selected_method
X_new[method_col] = 1


# Predict
if st.button("Predict Cooking Time"):
    predicted_time = model.predict(X_new)[0]
    st.success(f"Predicted Cooking Time: {predicted_time:.2f} minutes")
