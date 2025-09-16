import dash
from dash import html, dcc, Input, Output
import pandas as pd
from dash import dash_table

dash.register_page(__name__, path="/country")

matches = pd.read_csv(r"") # вставить путь до файла matches_1930_2022.csv
world_cup = pd.read_csv(r"") # вставить путь до файла fifa_ranking.csv

matches = matches.dropna(subset=["Year"])
matches["Year"] = matches["Year"].astype(int)

teams = sorted(set(matches["home_team"]).union(set(matches["away_team"])))

year_min, year_max = matches["Year"].min(), matches["Year"].max()

layout = html.Div([
    html.H2("Анализ по стране"),

    dcc.Dropdown(teams, id="country-dropdown", placeholder="Выберите страну"),

    html.Label("Фильтр по годам:"),
    dcc.RangeSlider(
        id="year-slider",
        min=year_min,
        max=year_max,
        step=1,
        value=[year_min, year_max],
        marks={str(year): str(year) for year in range(year_min, year_max+1, 4)},
        tooltip={"placement": "bottom", "always_visible": False}
    ),

    html.Br(),
    html.Div(id="country-output"),
    html.Br(),
    html.Div(id="match-table-output"),
    html.Br(),
    html.H4("Лучшие бомбардиры по годам:"),
    html.Ul([html.Li(f"{row['Year']}: {row['TopScorrer']}") for index, row in world_cup.iterrows()])
])

# Callback
@dash.callback(
    Output("country-output", "children"),
    Output("match-table-output", "children"),
    Input("country-dropdown", "value"),
    Input("year-slider", "value")
)
def update_country_info(team, year_range):
    if not team:
        return html.Div("Выберите страну из списка."), None

    year_start, year_end = year_range

    df = matches[
        ((matches["home_team"] == team) or (matches["away_team"] == team)) and
        (matches["Year"] >= year_start) and
        (matches["Year"] <= year_end)
    ]

    total = len(df)

    wins = sum((df["home_team"] == team) and (df["home_score"] > df["away_score"])) + \
           sum((df["away_team"] == team) and (df["away_score"] > df["home_score"]))

    draws = sum(df["home_score"] == df["away_score"])
    losses = total - wins - draws

    stats = html.Ul([
        html.Li(f"Период: {year_start} - {year_end}"),
        html.Li(f"Матчей сыграно: {total}"),
        html.Li(f"Побед: {wins}"),
        html.Li(f"Ничьих: {draws}"),
        html.Li(f"Поражений: {losses}"),
    ])

    match_table = dash_table.DataTable(
        columns=[
            {"name": "Дата", "id": "Date"},
            {"name": "Стадия", "id": "Round"},
            {"name": "Хозяева", "id": "home_team"},
            {"name": "Счет", "id": "Score"},
            {"name": "Гости", "id": "away_team"},
            {"name": "Год", "id": "Year"},
        ],
        data=df.sort_values("Date", ascending=False).to_dict("records"),
        page_size=10,
        style_table={"overflowX": "auto"},
        style_cell={"textAlign": "left"},
    )

    return stats, match_table
