from .files import Files
from .worksheet import Column, DfInfo, process_df

FILES = Files(source='I5_E')
INCLUDE_WS_NAME = [r'fisico']
INCLUDE_COL = [r'(?:cc\.+.*aa\..*|comunidad.*autonoma)', r'pirep autonomico']
COLUMNS = [
    Column(
        name='ccaa',
        patt=r'^(?!.*_\d).*none',
        data_type=str
    ),
    Column(
        name='aut_1_act_sp',
        patt=r'^(?!.*_\d)(?:n\.*o)*.*actuacion(?:es)*',
        data_type=int
    ),
    Column(
        name='aut_1_sup_sr',
        patt=r'^(?!.*_\d).*\bm\b.*planificados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_tr',
        patt=r'^(?!.*(?:_\d|riesgo)).*\bm\b.*adjudicados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_te',
        patt=r'^(?!.*(?:_\d|pirep)).*\bm\b.*ejecutados*',
        data_type=float
    ),
    Column(
        name='aut_1_sup_tep',
        patt=r'^(?!.*_\d).*\bm\b.*ejecutados*.*pirep',
        data_type=float
    ),
    Column(
        name='aut_2_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_1',
        data_type=int
    ),
    Column(
        name='aut_2_sup_sr',
        patt=r'.*\bm\b.*planificados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_tr',
        patt=r'^(?!.*riesgo).*\bm\b.*adjudicados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_te',
        patt=r'^(?!.*pirep).*\bm\b.*ejecutados*.*_1',
        data_type=float
    ),
    Column(
        name='aut_2_sup_tep',
        patt=r'.*\bm\b.*ejecutados*.*pirep.*_1',
        data_type=float
    ),
    Column(
        name='loc_1_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_2',
        data_type=int
    ),
    Column(
        name='loc_1_sup_sr',
        patt=r'.*\bm\b.*planificados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_tr',
        patt=r'^(?!.*riesgo).*\bm\b.*adjudicados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_te',
        patt=r'^(?!.*pirep).*\bm\b.*ejecutados*.*_2',
        data_type=float
    ),
    Column(
        name='loc_1_sup_tep',
        patt=r'.*\bm\b.*ejecutados*.*pirep.*_2',
        data_type=float
    ),
    Column(
        name='loc_2_act_sp',
        patt=r'(?:n\.*o)*.*actuacion(?:es)*.*_3',
        data_type=int
    ),
    Column(
        name='loc_2_sup_sr',
        patt=r'.*\bm\b.*planificados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_tr',
        patt=r'^(?!.*riesgo).*\bm\b.*adjudicados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_te',
        patt=r'^(?!.*pirep).*\bm\b.*ejecutados*.*_3',
        data_type=float
    ),
    Column(
        name='loc_2_sup_tep',
        patt=r'.*\bm\b.*ejecutados*.*pirep.*_3',
        data_type=float
    ),
]
OFFSET_COL = 2

df_info_i5_f_latest = DfInfo(
    file=FILES.last_item,
    include_ws_name=INCLUDE_WS_NAME,
    include_col=INCLUDE_COL,
    columns=COLUMNS,
    offset_col=OFFSET_COL
)

if __name__ == '__main__':

    df = process_df(df_info=df_info_i5_f_latest)
    print(df)