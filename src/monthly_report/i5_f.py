from datetime import datetime
import polars as pl

from .files import Files
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I5_E')
INCLUDE_WS_NAME = [r'fisico']
INCLUDE_COL = [r'(?:cc\.+.*aa\..*|comunidad.*autonoma)', r'pirep autonomico']
COLUMNS = [
    Column(
        name='ccaa',
        patt=r'^(?!.*\d).*none',
        data_type=str
    ),
    Column(
        name='aut_1_act_sp',
        patt=r'^(?!.*_\d)(?:n\.*o)*.*actuacion(?:es)*',
        data_type=int
    ),
    Column(
        name='aut_1_sup_sr',
        patt=r'^(?!.*_\d).*\bm2\b.*planificados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_tr',
        patt=r'^(?!.*(?:_\d|riesgo)).*\bm2\b.*adjudicados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_te',
        patt=r'^(?!.*(?:_\d|pirep)).*\bm2\b.*ejecutados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_tep',
        patt=r'^(?!.*_\d).*\bm2\b.*ejecutados*.*pirep',
        data_type=float
    ),
    Column(
        name='aut_2_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_1',
        data_type=int
    ),
    Column(
        name='aut_2_sup_sr',
        patt=r'.*\bm2\b.*planificados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_tr',
        patt=r'^(?!.*riesgo).*\bm2\b.*adjudicados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_te',
        patt=r'^(?!.*pirep).*\bm2\b.*ejecutados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_tep',
        patt=r'.*\bm2\b.*ejecutados*.*pirep.*_1',
        data_type=float
    ),
    Column(
        name='loc_1_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_2',
        data_type=int
    ),
    Column(
        name='loc_1_sup_sr',
        patt=r'.*\bm2\b.*planificados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_tr',
        patt=r'^(?!.*riesgo).*\bm2\b.*adjudicados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_te',
        patt=r'^(?!.*pirep).*\bm2\b.*ejecutados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_tep',
        patt=r'.*\bm2\b.*ejecutados*.*pirep.*_2',
        data_type=float
    ),
    Column(
        name='loc_2_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_3',
        data_type=int
    ),
    Column(
        name='loc_2_sup_sr',
        patt=r'.*\bm2\b.*planificados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_tr',
        patt=r'^(?!.*riesgo).*\bm2\b.*adjudicados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_te',
        patt=r'^(?!.*pirep).*\bm2\b.*ejecutados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_tep',
        patt=r'.*\bm2\b.*ejecutados*.*pirep.*_3',
        data_type=float
    ),
]
OFFSET_COL = 2
DATE_THRESHOLD = datetime(year=2025, month=6, day=20)

df_info_i5_f_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)

def process_df_i5_f(date_threshold: datetime = DATE_THRESHOLD) -> pl.DataFrame:
    
    df_infos = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME,
            include_col=INCLUDE_COL,
            columns=COLUMNS,
            offset_col=OFFSET_COL
        )
        for file in FILES.items
        if file.date >= date_threshold
    ]

    return pl.concat([
        process_df(
            df_info=df_info,
            keep_only_alphanumeric_on_cols=True,
            slice_ccaa=True
        ).with_columns(
            pl.lit(df_info.file.date)
            .cast(pl.Datetime)
            .alias('date')
        )
        for df_info in df_infos
    ])

if __name__ == '__main__':

    df = process_df(df_info=df_info_i5_f_latest, keep_only_alphanumeric_on_cols=True)
    print(df)