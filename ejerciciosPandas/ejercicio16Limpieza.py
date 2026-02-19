import pandas as pd

acceso_data = {
    'Timestamp': ['10:00', '10:01', '10:00', '10:05', '10:06', '10:05'],
    'IP_Origen': ['192.168.1.1', '192.168.1.5', '192.168.1.1', None, '10.0.0.1', None],
    'Estado': ['Allow', 'Deny', 'Allow', 'Deny', 'Allow', 'Deny']
}
df_firewall = pd.DataFrame(acceso_data)

df_firewall.drop_duplicates(inplace=True)

df_firewall['IP_Origen'] = df_firewall['IP_Origen'].fillna('0.0.0.0')

ver_estado = df_firewall[df_firewall['Estado'] == 'Deny']


print('Fila Deny\n', ver_estado)
