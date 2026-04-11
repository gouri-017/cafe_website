import csv
import os
from dotenv import load_dotenv
from flask_bootstrap import Bootstrap
from os import getenv
from flask import Flask, render_template, flash, url_for,redirect
from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,BooleanField,SelectField
from wtforms.fields.simple import URLField
load_dotenv()
from wtforms.validators import DataRequired, Length,EqualTo,Email,URL
app=Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
Bootstrap(app)

coffee_rating_list=['✘','☕☕☕☕️','☕☕☕️','☕☕️','☕']
wifi_rating_list = ['✘','💪💪💪💪💪','💪💪💪💪','💪💪💪','💪💪','💪']
power_outlet_rating_list =['✘','🔌🔌🔌🔌🔌','🔌🔌🔌🔌','🔌🔌🔌','🔌🔌','🔌']
class CafeForm(FlaskForm):
  cafe = StringField('Cafe name', validators=[DataRequired()])
  location = URLField('Location', validators=[DataRequired(),URL( message=" Invalid URL")])
  open_time = StringField('Open time', validators=[DataRequired()])
  close_time = StringField('Close time', validators=[DataRequired()])
  coffee_rating = SelectField('Coffee Rating', choices=coffee_rating_list, validators=[DataRequired()])
  wifi_rating = SelectField('Wifi Rating', choices=wifi_rating_list, validators=[DataRequired()])
  power_outlet_rating = SelectField('Power Outlet Rating', choices=power_outlet_rating_list, validators=[DataRequired()])
  submit = SubmitField("Submit")


@app.route('/')
def home():
  return render_template('index.html')

@app.route('/add', methods=['POST','GET'])
def add():
  form = CafeForm()
  if form.validate_on_submit():
    new_data = f"\n{form.cafe.data},{form.location.data}, {form.open_time.data}," \
               f" {form.close_time.data}, {form.coffee_rating.data}, {form.wifi_rating.data}, " \
               f"{form.power_outlet_rating.data}"

    with open('cafe-data.csv', "a", newline='', encoding="utf8") as csv_file:
      csv_file.write(new_data)
      csv_file.close()
    return redirect(url_for('cafes'))


  return render_template('add.html', form=form)


@app.route('/cafes')
def cafes():
  with open('cafe-data.csv', newline='',encoding="utf8") as csv_file:
    csv_data = csv.reader(csv_file, delimiter=',')
    list_of_rows = []
    for row in csv_data:
      list_of_rows.append(row)

  return render_template('cafes.html',
                         cafes=list_of_rows)

if __name__ =="__main__":
  app.run(debug=True)