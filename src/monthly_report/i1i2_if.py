from docx import Document
import re
from stringmop.normalization import normalize
import polars as pl

from .files import Files
from .worksheet import Column

FILES = Files(source='I1I2_IF')
INCLUDE_COL = [r'declaracion(?:es)+', r'inmuebles+', 'deduccion']
COLUMNS = [
    Column(
        name='phase',
        patt=r'column_0',
        data_type=str
    ),
    Column(
        name='exp',
        patt=r'declaracion',
        data_type=int
    ),
    Column(
        name='act',
        patt=r'inmueble',
        data_type=int
    ),
    Column(
        name='money_sr',
        patt=r'^(?!.*aplicad(a|o)).*deduccion.*euro',
        data_type=float
    ),
    Column(
        name='money_te',
        patt=r'aplicada.*euro',
        data_type=float
    )
]

doc = Document(str(FILES.last_item.path))
tables_docx = [
    table for table in doc.tables
    if all(
        any(
            re.search(normalize(patt), normalize(cell.text))
            for cell in table.row_cells(0)
        )
        for patt in INCLUDE_COL
    )
]

tables_pl = [
    pl.DataFrame(
        data=[
            [cell.text.strip() for cell in row.cells]
            for row in table.rows[1:]
        ],
        schema=[
            cell.text.strip()
            for cell in table.row_cells(0)
        ],
        orient='row'
    )
    for table in tables_docx
]

table_pl = pl.concat([
    df
    .with_columns([
        pl.col(col)
        .cast(pl.Utf8)
        .str.replace_all(r'(\d)\.', r'$1')
        .str.replace_all(r'(\d)\,', r'$1.')
        .cast(c.data_type)
        .alias(c.name)
        
        for col in df.columns
        for c in COLUMNS
        if re.search(normalize(c.patt), normalize(col))
    ])
    .drop([col for col in df.columns])
    .filter(
        ~pl.col('phase')
        .str.contains(r'(?i)total')
    )
    .with_columns(
        pl.col('phase')
        .str.replace(r'.*primera.*', '1')
        .str.replace(r'.*segunda.*', '2')
        .str.replace(r'.*tercera.*', '3'),
        (pl.lit(2021) +i).alias('year')
    )
    for i, df in enumerate(tables_pl)
])


if __name__ == '__main__':
    print(table_pl)
