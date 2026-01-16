import polars as pl

from .files import Files
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I1I2_HQ')
INCLUDE_WS_NAME = [r'^(?!.*vul).*p3.*p4']
INCLUDE_COL_P1 = [r'(?:p|programa).*(?:1|edif)']
INCLUDE_COL_P3 = [r'(?:p|programa).*3']
INCLUDE_COL_P4 = [r'(?:p|programa).*4']
INCLUDE_COL_P5 = [r'(?:p|programa).*5']
INCLUDE_COL_P6 = [r'(?:p|programa).*6']
COLUMNS = [
    Column(
        name='ccaa',
        patt=r'(?:cc\.+.*aa\.+|comunidad.*autonoma)',
        data_type=str
    ),
    Column(
        name='exp_sr',
        patt=r'(?:expedientes*|solicitud(?:es)*).*sr',
        data_type=int
    ),
    Column(
        name='exp_tr',
        patt=r'(?:expedientes*|solicitud(?:es)*).*tr',
        data_type=int
    ),
    Column(
        name='exp_te',
        patt=r'(?:expedientes*|solicitud(?:es)*).*te',
        data_type=int
    ),
    Column(
        name='act_sr',
        patt=r'actuacion(?:es)*.*sr',
        data_type=int
    ),
    Column(
        name='act_tr',
        patt=r'actuacion(?:es)*.*tr',
        data_type=int
    ),
    Column(
        name='act_te',
        patt=r'actuacion(?:es)*.*te',
        data_type=int
    ),
    Column(
        name='money_sr',
        patt=r'importe.*sr',
        data_type=float
    ),
    Column(
        name='money_tr',
        patt=r'importe.*tr',
        data_type=float
    ),
    Column(
        name='money_te',
        patt=r'importe.*te',
        data_type=float
    )
]
OFFSET_COL = 1

df_info_i1i2_p1_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_P1,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)
df_info_i1i2_p3_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_P3,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)
df_info_i1i2_p4_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_P4,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)
df_info_i1i2_p5_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_P5,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)
df_info_i1i2_p6_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_P6,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)

if __name__ == '__main__':

    df_p1 = process_df(df_info=df_info_i1i2_p1_latest)
    df_p3 = process_df(df_info=df_info_i1i2_p3_latest)
    df_p4 = process_df(df_info=df_info_i1i2_p4_latest)
    df_p5 = process_df(df_info=df_info_i1i2_p5_latest)
    df_p6 = process_df(df_info=df_info_i1i2_p6_latest)
    
    print('\n', FILES.last_item.name)
    print('-' *(len(FILES.last_item.name) +1))
    print(df_p6.select(pl.col('exp_sr')).sum())