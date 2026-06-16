import pandas as pd from sklearn.ensemble import	RandomForestClassifier	import
pickle
#Load dataset data = pd.read_csv("crop_da ta.csv")
# Features and label
X = data[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']] y = data['label']
	#	Train model model	=
RandomForestClassifier() model.fit(X, y)
	#	Save	model
pickle.dump(model,
open("model.pkl",	"wb")) print("Model	trained	and	saved successfully!") from flask	import Flask,	render_template,	request import pickle import numpy as np
	app = Flask(	name	)
	#	Load	trained	model model =
	pickle.load(open("model.pkl",	"rb"))
	@app.route('/')	def	home():	return
render_template('index.html')
@app.route('/predict', methods=['POST'])
def predict(): try:
N = float(request.form['N']) P = float(request.form['P'])
K = float(request.form['K']) temperature =
float(request.form['temperature']) humidity = float(request.form['humidity']) ph = float(request.form['ph'])	rainfall	=
float(request.form['rainfall'])
Test Case ID	TC_01
Test	Case
Name	Crop Recommendation with Valid Inputs
Objective	To check if the system recommends the correct crop based on valid soil and environmental inputs
features = np.array([[N, P, K, temperature, humidity, ph, rainfall]]) prediction
= model.predict(features)
return render_template('result.html', prediction=prediction[0])
except:
return "Error in input! Please enter valid values."
