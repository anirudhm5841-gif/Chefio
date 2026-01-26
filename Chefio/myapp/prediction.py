import os
import numpy as np
import pandas as pd  # For handling csv data
from tensorflow.keras.models import load_model,Model  # For loading the model
from tensorflow.keras.preprocessing import image # For image preprocessing
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense

#Remove the print statements later | i used them for debugging

#lasy load like this | or use a microservice like fastapi

# Base directory of this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print("Base Directory:", BASE_DIR)

# Model path
MODEL_PATH = os.path.join(BASE_DIR, "ml", "food_cnn_model.h5")

# Cache the model 
_model = None

# target variable to hold the model class names should be same as training labels | order matters (standard practice)
class_names=[
    'Biryani','Chapati','Dosa','Idli','Pongal',
    'Poori','Rasam','Sambar','Upma','Vada'
]
# ever feel to add more classes later, just retrain and update this list accordingly

#Auxilary  Function to load the model | with fallback mechanism | not loaded until called | avoids runserver errors
def get_model():
    global _model
    if _model is not None:
        return _model

    # First attempt: normal load | since your model is broken, this will likely fail
    try:
        _model = tf.keras.models.load_model(MODEL_PATH, compile=False)
        print("Model loaded normally")
        return _model

    except Exception as e:
        print("Normal load failed, falling back:", e)
    # used only because your model file is broken | ideally should not be needed | retrain and save model properly ( friendly recommentation 😁)
    # Second attempt: rebuild model architecture and load weights | weights-only load | if you add more layers, update here too | 
    base_model = MobileNetV2(
        input_shape=(128,128,3),
        include_top=False,
        weights=None
    )
    base_model.trainable = False    # Freeze base model layers | since we are only doing inference

    model = Sequential([
        base_model,
        GlobalAveragePooling2D(),
        Dense(128, activation="relu"),
        Dense(10, activation="softmax") #10 classes | update if you have more classes in future
    ])

    model.load_weights(MODEL_PATH) # Load weights into the new model architecture | entire model is not trained here | only weights are loaded (weights = learned patterns from training)
    _model = model
    print("Model recovered via weights-only load") 

    return _model

# Main Prediction Function

def predict_food(img_path):
  #load the recipe data
  csv_path=os.path.join(BASE_DIR,'ml','indian_food_recipes.csv')
  df = pd.read_csv(csv_path)

  #image preprocessing happens here
  img=image.load_img(img_path,target_size=(128,128)) # actual training size of the image | image being passed resized to this size
  x=image.img_to_array(img)/255.0
  x=np.expand_dims(x,axis=0)

  # load the model
  model=get_model()

  #optional guarding against multiple inputs
  if isinstance(x, (list, tuple)):
    x = x[0]

  #predicting the class
  pred = model(x, training=False).numpy()

  idx=np.argmax(pred[0])
  confidence=pred[0][idx]  *100  # confidence score in percentage

  predicted_food=class_names[idx]

  print("\n Predicted Dish:",predicted_food)
  print(f"Confidence:{confidence:.2f}%")

  recipe=df[df['name'].str.lower()==predicted_food.lower()]
  if recipe.empty:
    print("Recipe not found in csv")
    return
  print("\n Recipe Found:",recipe)
  recipe=recipe.iloc[0]
  return (recipe,predicted_food) #returning the entire recipe row from csv | later can format it as needed  | also returning predicted food name

  


