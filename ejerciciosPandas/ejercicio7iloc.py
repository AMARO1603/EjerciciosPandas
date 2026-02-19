import pandas as pd

wow_data = {
    'Jugador': ['Arthas', 'Sylvanas', 'Thrall', 'Jaina', 'Uther'],
    'Nivel': [80, 80, 75, 70, 60],
    'Poder_Ataque': [1500, 1450, 1200, 1100, 900],
    'Defensa': [900, 600, 850, 400, 1000],
    'Reino': ['Icecrown', 'Silvermoon', 'Orgrimmar', 'Dalaran', 'Stormwind']
}
df_wow = pd.DataFrame(wow_data)

sub_mapa = df_wow.iloc[0:3, 1:4]

print('Mostar los siguiente sub-mapas\n', sub_mapa)
