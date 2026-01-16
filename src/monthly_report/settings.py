from pathlib import Path
# import requests

from pather.pather import get_home_path, get_child_path, get_parent_path

PROV_URL = 'https://raw.githubusercontent.com/glopezv95/ine-adminunits/refs/heads/main/output/json/data_prov.json'
# prov_response = requests.get(PROV_URL)
# prov = prov_response.json()

PATH_HOME = get_home_path()
PATH_ROOT = Path(__file__).resolve().parent.parent.parent
PATH_INECO = get_parent_path(PATH_ROOT, ['ingeniería', 'economía'])
PATH_INECO_SHP = get_child_path(PATH_INECO, ['USAP', 'MIVAU', 'sharepoint'])
PATH_INECO_SHP_DATASRC = get_child_path(PATH_INECO_SHP, ['fuentes', 'datos'])
PATH_INECO_SHP_DATASRC_DATA = get_child_path(PATH_INECO_SHP_DATASRC, ['03'])

PATH_I1I2 = get_child_path(PATH_INECO_SHP_DATASRC_DATA, ['i1', 'i2'])
PATH_I5_F = get_child_path(PATH_INECO_SHP_DATASRC_DATA, ['i5'])
PATH_I5_E = get_child_path(PATH_INECO_SHP_DATASRC_DATA, ['i5'])

PATH_I1 = get_child_path(PATH_I1I2, ['i1'])
PATH_I2 = get_child_path(PATH_I1I2, ['i2'])
PATH_I1I2_IF = get_child_path(PATH_I1I2, ['incentivos', 'fiscales'])
PATH_I1I2_HQ = get_child_path(PATH_I1I2, ['sede', 'electrónica'])

PATH_I1_AG = get_child_path(PATH_I1, ['acuerdo'], ['z_'])
PATH_I2_AG = get_child_path(PATH_I2, ['acuerdo'], ['z_'])

PATH_CCAA = PATH_ROOT / 'output' / 'ccaa.txt'

DATE_SPLITTER_I1I2_IF = '_'
DATE_FORMAT_I1I2_IF = '%Y-%m-%d'

DATE_SPLITTER_I1I2_HQ = ' '
DATE_FORMAT_I1I2_HQ = '%y%m%d'

DATE_SPLITTER_I1_AG = '_'
DATE_FORMAT_I1_AG = '%Y-%m-%d'

DATE_SPLITTER_I2_AG = '_'
DATE_FORMAT_I2_AG = '%Y-%m-%d'

DATE_SPLITTER_I5_F = ' '
DATE_FORMAT_I5_F = '_'

DATE_SPLITTER_I5_E = ' '
DATE_FORMAT_I5_E = '%Y_%m_%d'

with open(PATH_CCAA, 'r') as f:
    CCAA = f.read().split('\n')

GREEN  = '\033[32m'
YELLOW = '\033[33m'
RED    = '\033[31m'
RESET  = '\033[0m'

if __name__ == '__main__':
    print(CCAA)