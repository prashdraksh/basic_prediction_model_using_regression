from flask import Flask,render_template,request
# from sklearn.preprocessing import StandardScaler
import pickle

app=Flask(__name__)

model=pickle.load(open('models/algerian_model.pkl','rb'))
scalar=pickle.load(open('models/scalar.pkl','rb'))



@app.route("/")
def index():
    return render_template('index.html')

@app.route("/home",methods=['GET','POST'])
def home():
    if request.method=='POST':
        Temperature=float(request.form.get('Temperature'))
        RH=float(request.form.get('RH'))
        Ws=float(request.form.get('Ws'))
        Rain=float(request.form.get('Rain'))
        FFMC=float(request.form.get('FFMC'))
        DMC=float(request.form.get('DMC'))
        ISI=float(request.form.get('ISI'))
        Classes=float(request.form.get('Classes'))
        Region=float(request.form.get('Region'))

        new_Scaled_data=scalar.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
        result=model.predict(new_Scaled_data)
        print(result)
        return render_template('home.html',result=result[0])
    else:
        return render_template('home.html')

if __name__ == "__main__":
    app.run(debug=True)

