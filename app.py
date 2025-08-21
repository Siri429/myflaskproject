from flask import Flask ,render_template,request
from flask_mysqldb import MySQL
from datetime import date

app = Flask(__name__)
app.secret_key = 'siri'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Vishnu@123'
app.config['MYSQL_DB'] = 'user_table'

mysql = MySQL(app)
@app.route('/')
def appointment():
    return render_template('online.html')

@app.route('/receipt')
def receipt():
    return render_template('receipt.html')


@app.route('/register', methods=['POST','GET'])
def register():
    registered_date = date.today().strftime('%Y-%m-%d')
    time_slots=[]
    doctor=''
    if request.method=='POST':
        name=request.form['name']
        age=request.form['age']
        blood_group=request.form['blood_group']
        weight=request.form['weight']
        doctor=request.form['doctor']
        day=request.form['dd']
        month=request.form['month']
        year=request.form['year']
        
        if doctor=='DR.ABHI(NEURO)':
            time_slots=['9.00 AM - 11.00 AM']
        elif doctor=="DR.MADHAVI(DENTIST)":
            time_slots=['10.00 AM - 12.00 PM']
        elif doctor=='DR.ASHWATH(ORTHO)':
            time_slots=['1.00 PM - 3.00 PM']
        elif doctor=='DR.ADVI(CARDIO)':
            time_slots=['2.00 PM - 4.00 PM']
        elif doctor=='DR.AVANTHI(GYNACOLOGIST)':
            time_slots=['5.00 PM - 6.00 PM']

               

        cur=mysql.connection.cursor()
        cur.execute("INSERT INTO  PATIENTS(NAME,AGE,BLOOD_GROUP,WEIGHT,DOCTOR,DATE) VALUES (%s, %s, %s, %s ,%s,%s)",
                    (name, age, blood_group, weight,doctor, registered_date))


        mysql.connection.commit()
        cur.close()

        return render_template('receipt.html', time_slots=time_slots , selected_doctor=doctor , name=name,
                               age=age,
                               weight=weight,
                               blood_group=blood_group,
                               doctor=doctor,
                               registered_date=registered_date,
                               day=day,
                               month=month,
                               year=year)
                            
    return render_template('register.html', time_slots=[] , selected_doctor='')
if __name__=='__main__':
    app.run(debug=True)









