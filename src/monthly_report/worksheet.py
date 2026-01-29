
from typing import Optional, Sequence, Any
from fastexcel import read_excel
import re
from stringmop.normalization import normalize
from stringmop.fuzz import fuzz_replace
import polars as pl
from collections import defaultdict

from .types import FileItem, Column, DfInfo
from .settings import CCAA, YELLOW, RESET

def _get_ws_name(
        file: FileItem,
        include: list[str],
        exclude: Optional[list[str]] = None
        ) -> str:

    wb = read_excel(source=file.path)
    ws_generator = (
        name for name in wb.sheet_names
        if all(
            re.search(normalize(s), normalize(name))
            for s in include
        ) and not any(
            re.search(normalize(s), normalize(name))
            for s in exclude or []
        )
    )

    try:
        return next(ws_generator)
    except:
        ws_default = wb.sheet_names[0]
        print(
            YELLOW,
            f'Worksheet not found in Workbook. ',
            f'Falling back to default',
            RESET,
            sep=''
        )
        print(f'{file.name=}')
        print(f'{include=}')
        print(f'{exclude=}')
        print(f'{ws_default=}')

        return ws_default

def _get_header_idx(
        file: FileItem,
        df: pl.DataFrame,
        include: list[str],
        exclude: Optional[list[str]] = None
        ) -> Optional[int]:
    
    generator = (
        i for i, row in enumerate(df.iter_rows())
        if all(
            any(
                re.search(normalize(s), normalize(str(val)))
                for val in row
            )
            for s in include
        )
        and not any(
            any(
                re.search(normalize(s), normalize(str(val)))
                for val in row
            )
            for s in exclude or []
        )
    )

    try:
        return next(generator)
    except:
        print(
            YELLOW,
            'No header row found complying with conditions. ',
            RESET,
            sep=''
        )
        print(f'{file.name=}')
        print(f'{include=}')
        print(f'{exclude=}')

        return
    
def _format_header_values(
        values: Sequence[Any],
        keep_only_alphanumeric: bool
        ) -> list[str]:
    return [
        normalize(str(val), keep_only_alphanumeric=keep_only_alphanumeric)
        for val in values
    ]

def _filter_header(
        file: FileItem,
        df: pl.DataFrame,
        offset_col: int,
        keep_only_alphanumeric: bool,
        include: list[str],
        exclude: Optional[list[str]] = None,
        ) -> pl.DataFrame:

    header_idx = _get_header_idx(
        file=file, df=df,
        include=include, exclude=exclude
    )

    header_values = (
        df.row(header_idx +offset_col)
        if header_idx is not None
        else df.columns
    )
    header_row = _deduplicate_values(
        _format_header_values(
            values=header_values,
            keep_only_alphanumeric=keep_only_alphanumeric
        )
    )
    df.columns = header_row
    
    return (
        df.slice(header_idx +1 +offset_col)
        if header_idx is not None else df
    )

def _filter_cols(
        file: FileItem,
        df: pl.DataFrame,
        columns: list[Column],
        keep_only_alphanumeric: bool
        ) -> pl.DataFrame:
    
    exclude_cols = [
        col for col in df.columns
        if not any(
            re.search(
                normalize(c.patt),
                normalize(
                    col,
                    keep_only_alphanumeric=keep_only_alphanumeric
                )
            )
            for c in columns
        )
    ]

    df_filtered = df.select(pl.exclude(exclude_cols))

    if len(df_filtered.columns) != len(df.columns) - len(exclude_cols):
        print(
            YELLOW,
            'Not all column patterns found in df.columns items.',
            RESET
        )
        print(f'{file.name=}')
        print(f'{df.columns=}')
        print(f'{columns=}')

    return df_filtered

def _deduplicate_values(values_src: Sequence[Any]) -> list[str]:

    counts: dict[str, int] = defaultdict(int)
    values_dst: list[str] = []

    for value in values_src:
        value = str(value)
        n = counts[value]
        values_dst.append(value if n == 0 else f'{value}_{n}')
        counts[value] += 1

    return values_dst

def extract_df(
        file: FileItem,
        include_ws_name: list[str],
        include_col: list[str],
        columns: list[Column],
        keep_only_alphanumeric: bool,
        slice_ccaa: bool,
        offset_col: int = 0,
        ) -> pl.DataFrame:

    df: pl.DataFrame = pl.read_excel(
        source=file.path,
        sheet_name=_get_ws_name(
            file=file,
            include=include_ws_name
        ),
        infer_schema_length=0
    )

    df = _filter_header(
        file=file,
        df=df,
        include=include_col,
        offset_col=offset_col,
        keep_only_alphanumeric=keep_only_alphanumeric
    )
    df = (
            _filter_cols(
            file=file,
            df=df,
            columns=columns,
            keep_only_alphanumeric=keep_only_alphanumeric
        )
        .rename({
                col: c.name
                for col in df.columns
                for c in columns
                if re.search(normalize(c.patt), normalize(col))
            })
        .select([pl.col(c.name) for c in columns])
    )
    
    return df.slice(0, 19) if slice_ccaa else df

def transform_df(
        file: FileItem,
        df: pl.DataFrame,
        columns: list[Column],
        slice_ccaa: bool
        ) -> pl.DataFrame:
    
    if slice_ccaa:
        ccaa_col = fuzz_replace(
            strs_src=[
                normalize(str(val))
                for val in df['ccaa'].to_list()
            ],
            strs_repl=CCAA,
            process_only_alphanumeric=True,
            score_cutoff=80
        )
        df = df.with_columns(
            pl.Series(
                'ccaa',
                [ext.str_repl for ext in ccaa_col.extractions],
                dtype=pl.Utf8
            )
        )
        
    df = (
        df.lazy()
        .with_columns(
            pl.col(pl.Utf8)
            .str.strip_chars()
            .str.replace_all(r"^(\d*)\,(\d+)$", r"0$1.$2")
        )
        .cast({col.name: col.data_type for col in columns})
        .fill_null(0)
        .with_columns(pl.col(pl.Float64).round(2))
        .collect()
    )

    if not all(ca in df.get_column('ccaa', default=pl.Series('none', None)) for ca in CCAA) and slice_ccaa:
        print(
            YELLOW,
            "Not all ccaa found in df['ccaa'].",
            RESET
        )
        print(f'{file.name=}')
        print(f'{df['ccaa'].to_list()=}')
        print(f'{CCAA=}')
    
    return df

def process_df(
        df_info: DfInfo,
        keep_only_alphanumeric_on_cols: bool = False,
        slice_ccaa: bool = True
        ) -> pl.DataFrame:
    
    df = extract_df(
            file=df_info.file,
            include_ws_name=df_info.include_ws_name,
            include_col=df_info.include_col,
            columns=df_info.columns,
            keep_only_alphanumeric=keep_only_alphanumeric_on_cols,
            slice_ccaa=slice_ccaa,
            offset_col=df_info.offset_col,
    )
    
    return transform_df(
        file=df_info.file, df=df, columns=df_info.columns,
        slice_ccaa=slice_ccaa
    )