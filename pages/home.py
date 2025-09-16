import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

dash.register_page(__name__, path="/")

world_cup = pd.read_csv(r"") # вставить путь до файла world_cup.csv
fifa_ranking = pd.read_csv(r"") # вставить путь до файла fifa_ranking.csv

champions = world_cup["Champion"].value_counts().reset_index()
champions.columns = ["Team", "Wins"]

confed_map = dict(zip(fifa_ranking["team"], fifa_ranking["association"]))
champions["Confederation"] = champions["Team"].map(confed_map)

confed_wins = champions.groupby("Confederation")["Wins"].sum().reset_index()


fig_champions = px.bar(champions, x="Team", y="Wins", title=" Кол-во побед по странам")
fig_confed = px.pie(confed_wins, names="Confederation", values="Wins", title="Победы по конфедерациям")

layout = html.Div([
    html.H2("Общая статистика ЧМ"),
    dcc.Graph(figure=fig_champions),
    dcc.Graph(figure=fig_confed),
])
