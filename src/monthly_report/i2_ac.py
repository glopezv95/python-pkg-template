from .files import Files
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I2_AG')
INCLUDE_WS_NAME = [r'(?:tablas|p6)']
INCLUDE_COL = [r'cc.*aa', r'cid']
COLUMNS = [
    Column(
        name='ccaa',
        patt=r'cc.*aa',
        data_type=str
    ),
    Column(
        name='act_sp',
        patt=r'^(?!.*%)(?:n.+o)*.*objetivo*.*viviendas*',
        data_type=int
    ),
    Column(
        name='act_sr',
        patt=r'^(?!.*%)(?:n.+o)*.*viviendas*.*estudio*',
        data_type=int
    ),
    Column(
        name='act_te',
        patt=r'^(?!.*%)(?:n.+o)*.*viviendas*.*firmadas*',
        data_type=int
    ),
    Column(
        name='porc_sr',
        patt=r'%.*viviendas*.*estudio*',
        data_type=float
    ),
    Column(
        name='porc_te',
        patt=r'%.*viviendas*.*firmadas*',
        data_type=float
    )
]
OFFSET_COL=0

df_info_i2_ac_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)

if __name__ == '__main__':

    df = process_df(df_info=df_info_i2_ac_latest)
    print(df)