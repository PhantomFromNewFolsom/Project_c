from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, BooleanField, FileField
from wtforms.validators import DataRequired
#  класс, который является flask-формой для заполнения информации о товаре


class MarketForm(FlaskForm):
    title = StringField('Наименование объекта/явления', validators=[DataRequired()])
    description = StringField('Описание', validators=[DataRequired()])
    img = FileField('Изображение')
    submit = SubmitField('Опубликовать')
