from .files import Files
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I1_AG')
INCLUDE_WS_NAME = [r'(?:resumen\s*errp|cuadro|p1|errp)']
INCLUDE_COL = [r'cc\.+.*aa\.+.*', 'errp', 'cuantía']
COLUMNS = [
    Column(
        name='ccaa',
        patt=r'cc.*aa',
        data_type=str
    ),
    Column(
        name='errp_sp',
        patt=r'(?:n(?:\.*| )o)* errp presentados*',
        data_type=int
    ),
    Column(
        name='errp_te',
        patt=r'(?:n(?:\.*| )o)* errp_1',
        data_type=int
    ),
    Column(
        name='act_tr',
        patt=r'^(?!.*_\d)(?:n(?:\.*| )o)*.*actuacion(?:es)*',
        data_type=int
    ),
    Column(
        name='act_te',
        patt=r'(?:n(?:\.*| )o)* actuacion(?:es)*_1',
        data_type=int
    ),
    Column(
        name='ha_tr',
        patt=r'^(?!.*_\d)(?:n(?:\.*| )o)* has*',
        data_type=float
    ),
    Column(
        name='ha_te',
        patt=r'(?:n(?:\.*| )o)* has*.*_1',
        data_type=float
    ),
    Column(
        name='money_sp',
        patt=r'(?:fondos*|cuantia).*asignad(?:o|a)s*',
        data_type=float
    ),
    Column(
        name='money_sr',
        patt=r'(?:fondos*|cuantia).*solicitad(?:o|a)s*',
        data_type=float
    ),
    Column(
        name='money_re',
        patt=r'(?:fondos*|cuantia).*pendiente',
        data_type=float
    ),
    Column(
        patt=r'^(?!.*pendiente)(?:fondos*|cuantia).*convocatoria', name='money_tr_convo',
        data_type=float
    ),
    Column(
        name='money_tr_conce',
        patt=r'(?:fondos*|cuantia).*concesion',
        data_type=float
    ),
    Column(
        name='money_te',
        patt=r'(?:fondos*|cuantia).*firmados*',
        data_type=float
    ),
]
OFFSET_COL = 0

df_info_i1_ac_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)

if __name__ == '__main__':

    df = process_df(df_info=df_info_i1_ac_latest)
    print(df)