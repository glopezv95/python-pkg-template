from datetime import datetime
import polars as pl

from .files import Files, FileItem
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I5_E')
INCLUDE_WS_NAME = [r'economico']
INCLUDE_COL_AUT = [
    r'(?:cc\.+.*aa\..*|comunidad.*autonoma)',
    r'pirep autonomico'
]
COLUMNS_AUT = [
    Column(
        name='ccaa',
        patt=r'^(?!.*_\d).*none',
        data_type=str
    ),
    Column(
        name='aut_status',
        patt=r'situacion',
        data_type=str
    ),
    Column(
        name='aut_money_te',
        patt=r'transferido*',
        data_type=float
    )
]
INCLUDE_COL_LOC = [
    r'(?:cc\.+.*aa\..*|comunidad.*autonoma)',
    r'pirep local'
]
COLUMNS_LOC = [
    Column(
        name='ccaa',
        patt=r'^(?!.*_\d).*none',
        data_type=str
    ),
    Column(
        name='loc_1_status',
        patt=r'situacion',
        data_type=str
    ),
    Column(
        name='loc_1_money_tr',
        patt=r'^(?!.*_\d).*concedido',
        data_type=float
    ),
    Column(
        name='loc_1_money_te',
        patt=r'^(?!.*_\d).*transferido',
        data_type=float
    ),
    Column(
        name='loc_1_money_re',
        patt=r'^(?!.*_\d).*renuncia',
        data_type=float
    ),
    Column(
        name='loc_2_status',
        patt=r'situacion.*_1',
        data_type=str
    ),
    Column(
        name='loc_2_money_tr',
        patt=r'concedido.*_1',
        data_type=float
    ),
    Column(
        name='loc_2_money_te',
        patt=r'transferido.*_1',
        data_type=float
    ),
    Column(
        name='loc_2_money_re',
        patt=r'renuncia.*_1',
        data_type=float
    )
]
OFFSET_COL = 2
DATE_THRESHOLD = datetime(year=2025, month=6, day=20)

df_info_i5_e_aut_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_AUT,
    columns=COLUMNS_AUT,
    offset_col=OFFSET_COL
)

df_info_i5_e_loc_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL_LOC,
    columns=COLUMNS_LOC,
    offset_col=OFFSET_COL
)

def _join_df_i5_e(file: FileItem) -> pl.DataFrame:

    df_info_aut = DfInfo(
        file=file,
        include_ws_name=INCLUDE_WS_NAME,
        include_col=INCLUDE_COL_AUT,
        columns=COLUMNS_AUT,
        offset_col=OFFSET_COL
    )

    df_info_loc = DfInfo(
        file=file,
        include_ws_name=INCLUDE_WS_NAME,
        include_col=INCLUDE_COL_LOC,
        columns=COLUMNS_LOC,
        offset_col=OFFSET_COL
    )

    return (
        process_df(df_info=df_info_aut)
        .with_columns(
            pl.lit(df_info_aut.file.date)
            .cast(pl.Datetime)
            .alias('date')
        )
        .join(
            process_df(df_info=df_info_loc)
            .with_columns(
                pl.lit(df_info_loc.file.date)
                .cast(pl.Datetime)
                .alias('date')
            ),
            on='ccaa'
        )
        .drop('date_right')
    )
    
def process_df_i5_e(date_threshold: datetime = DATE_THRESHOLD) -> pl.DataFrame:

    return pl.concat([
        _join_df_i5_e(file=file)
        for file in FILES.items
        if file.date >= date_threshold
    ])

if __name__ == '__main__':

    df = process_df(df_info=df_info_i5_e_loc_latest)
    print(df)