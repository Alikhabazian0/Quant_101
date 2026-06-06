# exposing the model using an API
from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# loading the model
model = joblib.load('C:\\Users\\user\\Downloads\\Data Science projects\\Deployment & AI Agents\\rf_model.pkl')

# define a route for making predictions
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json() # get input data from post request
    input_data = np.array(data['input']).reshape(1, -1)
    prediction = model.predict(input_data)
    return jsonify({'prediction': int(prediction[0])})

if __name__ == '__main__':
    app.run(debug=True)