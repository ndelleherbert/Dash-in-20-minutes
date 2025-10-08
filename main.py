import pandas as pd
from dash import Dash, html,dash_table,dcc
import plotly.express as px

app = Dash(__name__)

#incoperate data
df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv')

#Layout app
app.layout = [
    html.Div(children="Hello World! This is Dash in 20 minutes."),
    html.Div(children=f"Dataframe shape: {df.shape}"),

    #  Display the csv daata
    dash_table.DataTable(data=df.to_dict('records'), page_size =10),

    #render the interactive graph
    dcc.Graph(
        figure=px.histogram(
            df, x="continent", y="lifeExp",histfunc='avg', color="continent", title='Average Life Expectancy by Continent'
            ))
    ]




#output result
if __name__ == '__main__':
   app.run(debug=True)
