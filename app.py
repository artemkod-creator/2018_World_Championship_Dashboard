import dash
from dash import html
import dash_bootstrap_components as dbc

app = dash.Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

app.layout = html.Div([
    html.H1("Дашборд по ЧМ-2022", style={'textAlign': 'center'}),
    dbc.Nav(
        [
            dbc.NavLink(" Главная", href="/", active="exact"),
            dbc.NavLink("Статистика по странам", href="/country", active="exact"),
        ],
        pills=True,
        className="mb-3",
    ),
    dash.page_container
])

if __name__ == "__main__":
    app.run(debug=True)
