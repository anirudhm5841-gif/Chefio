Architecture of the project:
Chefio


├───myapp
│   ├───data
│   ├───migrations
│   │   └───__pycache__
│   ├───ml
│   └───__pycache__
├───static
│   ├───admin
│   │   └───assets
│   │       ├───css
│   │       ├───fonts
│   │       │   └───flat-icon
│   │       ├───images
│   │       │   ├───blog
│   │       │   │   ├───cat-post
│   │       │   │   ├───main-blog
│   │       │   │   └───popular-post
│   │       │   ├───blog-details
│   │       │   ├───elements
│   │       │   └───logo
│   │       ├───js
│   │       │   └───vendor
│   │       └───sass
│   │           ├───base
│   │           ├───layout
│   │           ├───module
│   │           └───setting
│   └───img
└───templates
    ├───admin_form
    └───user_form


# Chefio
A web application that utilizes a machine learning model to predict Indian dishes from images. Built with Django and TensorFlow/Keras, it offers a user-friendly interface for uploading images and receiving dish predictions.

## Features
- Image upload functionality
- Machine learning model integration for dish prediction
- User-friendly web interface

# tech stack
- Django (Backend Framework)
- TensorFlow/Keras (Machine Learning)
- HTML/CSS (Frontend)
- Bootstrap (Frontend Framework)

## package requirements
- Django
- TensorFlow
- numpy
- pandas
- 

# version
- Python 3.8+
- Django 3.2+
- TensorFlow 2.5+

## ideal compo package versions
- Django==3.2.18
- tensorflow==2.5.0
- numpy==1.19.5
- pandas==1.1.5
- python latest version does hurt ,but for compatibility, use python 3.8 to 3.10 or tensorflow compatible versions

## virtual environment setup
1. Create a virtual environment:
   ```bash
   py 'version' -m venv env
   ```

2. Activate the virtual environment:
   - On Windows:
     ```bash
     .\env\Scripts\activate
     ```
    - On macOS/Linux:
      ```bash
      source env/bin/activate
      ```


3. Install the required packages:
    ```bash
    pip install pandas numpy tensorflow django
    ```
4. create superuser for admin panel
   ```bash
   python manage.py createsuperuser
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```

## model retraining
ml folder contains the model training script and dataset information. You can retrain the model using your own dataset or modify the existing one.
it also contains the saved model file used for predictions.
To retrain the model, run the training script in the ml folder. | data required
Make sure to update the model path in prediction.py if you save the model with a different name or location.
## also note
- update the csv file containing the class names if you retrain the model with different classes.

## model loading fix
- if you face issues loading the model, refer to the comments in myapp/prediction.py for a workaround.
