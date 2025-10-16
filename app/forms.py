from flask_wtf import FlaskForm
from flask import session
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired
from flask_wtf.file import FileField, FileAllowed


class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class UploadForm(FlaskForm):
    file = FileField('Image File', validators=[DataRequired()])
    title = StringField('Title')
    category = SelectField('Category', choices=[('category1', 'Category 1'), ('category2', 'Category 2')], validators=[DataRequired()])
    submit = SubmitField('Upload')
