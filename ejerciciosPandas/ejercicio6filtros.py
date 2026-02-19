import pandas as pd

servidores = {
    'Hostname': ['SRV-01', 'SRV-02', 'SRV-03', 'SRV-04', 'SRV-05'],
    'Latencia_ms': [15, 250, 12, 300, 20],
    'RAM_Uso_%': [45, 88, 30, 95, 50],
    'Estado': ['Online', 'Online', 'Online', 'Offline', 'Online']
}
df_red = pd.DataFrame(servidores)

nodos_criticos = df_red[(df_red['Latencia_ms'] > 200)
                        | (df_red['RAM_Uso_%'] > 80)]


print('Filtrado Crítico:\n', nodos_criticos)


servidoresOnline = df_red[df_red['Estado'] != 'Offline']


print('\nServidores Online:\n', servidoresOnline  )
