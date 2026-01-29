import polars as pl
import re
from stringmop.normalization import normalize

from .files import Files
from .worksheet import Column, DfInfo, process_df

PATT_FILE = r'^(?!.*sr)'

FILES_P1 = Files(source='I1_PS_P1')
FILES_P3 = Files(source='I1_PS_P3')
FILES_P4 = Files(source='I1_PS_P4')
FILES_P6 = Files(source='I2_PS_P6')
INCLUDE_WS_NAME_TR = [r'tr']
INCLUDE_WS_NAME_TE = [r'te']
INCLUDE_COL = [r'id.*ccaa', r'etapa', r'id.*programa']
COLUMNS_GENERIC = [
    Column(
        name='exp',
        patt=r'ia_expediente',
        data_type=str
    ),
    Column(
        name='ca',
        patt=r'id.*ccaa',
        data_type=str
    ),
    Column(
        name='area',
        patt=r'cg.*sup.*total',
        data_type=float
    ),
    Column(
        name='consumption_before',
        patt=r'^(?!.*_final_).*_ee_.*consumo.*a$',
        data_type=float
    ),
    Column(
        name='consumption_after_p',
        patt=r'^(?!(?:.*_con_)|(?:.*_final_)).*_ee_.*consumo.*p$',
        data_type=float
    ),
    Column(
        name='consumption_after',
        patt=r'^(?!(?:.*_con_)|(?:.*_final_)).*_ee_.*consumo.*d$',
        data_type=float
    ),
    Column(
        name='money_sr',
        patt=r'^(?!(?:.*_con_)|(?:.*_final_)).*_df_.*ayuda.*solicitada$',
        data_type=float
    ),
    Column(
        name='money_sr_vul',
        patt=r'_df_.*ayuda.*vul.*solicitada',
        data_type=float
    ),
    Column(
        name='money_sr_ami',
        patt=r'_df_.*ayuda.*amianto.*solicitada',
        data_type=float
    ),
    Column(
        name='money_tr',
        patt=r'_df_.*ayuda.*concedida',
        data_type=float
    ),
    Column(
        name='money_tr_vul',
        patt=r'_df_.*ayuda.*vul.*concedida',
        data_type=float
    ),
    Column(
        name='money_tr_ami',
        patt=r'_df_.*ayuda.*amianto.*concedida',
        data_type=float
    ),
    Column(
        name='money_te',
        patt=r'^(?!.*ayuda_vul_).*_df_.*ayuda.*pago$',
        data_type=float
    ),
    Column(
        name='money_te_vul',
        patt=r'_df_.*ayuda_vul.*pago',
        data_type=float
    ),
    Column(
        name='money_te_ami',
        patt=r'_df_.*ayuda_amianto.*pago',
        data_type=float
    ),
    Column(
        name='phase',
        patt=r't[re]_etapa',
        data_type=str
    ),
    Column(
        name='program',
        patt=r'id.*programa',
        data_type=str
    ),
]
COLUMNS_I1 = [
    Column(
        name='resolution',
        patt=r'ia_cod_(?:resolucion|verificacion)',
        data_type=str
    ),
]
COLUMNS_P13_TE = COLUMNS_I1 + COLUMNS_GENERIC[-2:] + [
    Column(
        name='action',
        patt=r'cg.*(?:num|nueva).*viviendas*',
        data_type=int
    )
] + COLUMNS_GENERIC[:-2]
COLUMNS_P13_TR = [
    col for col in COLUMNS_P13_TE
    if col.name != 'consumption_after'
    and 'money_te' not in col.name
]
COLUMNS_P4_TE = [
    col for col in COLUMNS_I1 + COLUMNS_GENERIC
    if not any(s in col.name for s in ['ami', 'vul'])
    and not col.name == 'area'
] + [Column(name='area', patt=r'cg.*sup.*viviendas*', data_type=float)]
COLUMNS_P4_TR = [
    col for col in COLUMNS_P4_TE
    if col.name != 'consumption_after'
    and 'money_te' not in col.name
]
COLUMNS_P6_TE = [
    col for col in COLUMNS_P13_TE
    if col.name not in [
        'consumption_before',
        'resolution',
        ]
    and not any(s in col.name for s in ['ami', 'vul'])
]
COLUMNS_P6_TR = [
    col for col in COLUMNS_P6_TE
    if col.name not in [
        'consumption_after',
        'money_te'
    ]
]
OFFSET_COL = 0
DATE_THRESHOLD = 250600

def process_df_i1i2_ps(date_threshold: int = DATE_THRESHOLD) -> pl.DataFrame:

    files_te = [
        file for file in (
            FILES_P1.items
            + FILES_P3.items
            + FILES_P4.items
            + FILES_P6.items
        )
        if int(file.name.split(' ')[0]) >= date_threshold
        and not re.search(r'_(?:tr|sr)', normalize(file.name))
    ]
    files_tr = [
        file for file in (
            FILES_P1.items
            + FILES_P3.items
            + FILES_P4.items
            + FILES_P6.items
        )
        if int(file.name.split(' ')[0]) >= date_threshold
        and not re.search(r'_(?:te|sr)', normalize(file.name))
    ]

    df_infos_p13_tr = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TR,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P13_TR,
            offset_col=OFFSET_COL
        )
        for file in files_tr
        if not any(s in normalize(file.name) for s in ['p4', 'p6'])
    ]
    df_infos_p13_te = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TE,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P13_TE,
            offset_col=OFFSET_COL
        )
        for file in files_te
        if not any(s in normalize(file.name) for s in ['p4', 'p6'])
    ]
    df_infos_p4_tr = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TR,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P4_TR,
            offset_col=OFFSET_COL
        )
        for file in files_tr
        if 'p4' in normalize(file.name)
    ]
    df_infos_p4_te = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TE,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P4_TE,
            offset_col=OFFSET_COL
        )
        for file in files_te
        if 'p4' in normalize(file.name)
    ]
    df_infos_p6_tr = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TR,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P6_TR,
            offset_col=OFFSET_COL
        )
        for file in files_tr
        if 'p6' in normalize(file.name)
    ]
    df_infos_p6_te = [
        DfInfo(
            file=file,
            include_ws_name=INCLUDE_WS_NAME_TE,
            include_col=INCLUDE_COL,
            columns=COLUMNS_P6_TE,
            offset_col=OFFSET_COL
        )
        for file in files_te
        if 'p6' in normalize(file.name)
    ]
    dfs_te = [
        process_df(
            df_info=df_info,
            slice_ccaa=False
        ).with_columns(
            pl.lit(df_info.file.date)
            .cast(pl.Datetime)
            .alias('date')
        )
        for df_info in (
            df_infos_p13_te
            + df_infos_p4_te
            + df_infos_p6_te
        )
    ]
    df_te = pl.concat(dfs_te, how='diagonal')
    df_tr = pl.concat([
        process_df(
            df_info=df_info,
            slice_ccaa=False
        ).with_columns(
            pl.lit(df_info.file.date)
            .cast(pl.Datetime)
            .alias('date')
        )
        for df_info in (
            df_infos_p13_tr
            + df_infos_p4_tr
            + df_infos_p6_tr
        )
    ], how='diagonal')
    
    df = pl.concat([df_tr, df_te], how='diagonal')

    return df


if __name__ == '__main__':
    df = process_df_i1i2_ps()
    print(
        df
        .with_columns(pl.col(pl.Float64).fill_null(0))
        .filter(
            pl.col('date') == pl.col('date').max(),
            pl.col('consumption_before') == 0
        )
        .head()
    )