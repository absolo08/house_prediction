from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
model = joblib.load('aboh.pkl')

@app.route('/', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        try:
            lotsize = float(request.form['lotsize'])
            bedrooms = float(request.form['bedrooms'])
            bathrms = float(request.form['bathrms'])
            stories = float(request.form['stories'])
            garagepl = float(request.form['garagepl'])

            driveway_yes = 1 if 'driveway_yes' in request.form else 0
            recroom_yes = 1 if 'recroom_yes' in request.form else 0
            fullbase_yes = 1 if 'fullbase_yes' in request.form else 0
            gashw_yes = 1 if 'gashw_yes' in request.form else 0
            airco_yes = 1 if 'airco_yes' in request.form else 0
            prefarea_yes = 1 if 'prefarea_yes' in request.form else 0
        

            features = np.array([[lotsize, bedrooms, bathrms, stories, garagepl,
                                  driveway_yes, recroom_yes, fullbase_yes,
                                  gashw_yes, airco_yes, prefarea_yes]])

            prediction = model.predict(features)
            price = round(prediction[0], 2)

            return render_template('index.html', prediction=f'Estimated price: {price}')
        except Exception as e:
            print(f"Error: {e}")  # optional: log the error
            return render_template('index.html', prediction='Invalid input, please enter numbers.')
    else:
        return render_template('index.html', prediction='')

if __name__ == '__main__':
    app.run(debug=True)