from dataclasses import dataclass
from pathlib import Path
from datetime import datetime
from os import stat_result

@dataclass
class FileItem:

    path: Path
    name: str
    date: datetime
    stat: stat_result

@dataclass
class Column:
    name: str
    patt: str
    data_type: type

@dataclass
class DfInfo:
    file: FileItem
    include_ws_name: list[str]
    include_col: list[str]
    columns: list[Column]
    offset_col: int

@dataclass
class RiskMatrix:

    o29a_cee_goal: int
    o29b_savings_goal: float
    o31_actions_goal: int
    o37_m2_goal: float
    l6b_cc_goal: float
    o29_money_goal: float
    o29a_money_goal: float
    o29bis_money_goal: float
    o31_money_goal: float
    o37_money_goal: float
    l6a_money_goal: float

    o29a_cee_tr: int
    o29a_cee_te: int
    o29a_cee_increment: float
    o29a_cee_es_june: int
    o29a_cee_es_december: int
    o29a_money_te: float
    o29a_money_es_june: float
    o29a_money_es_december: float

    o29b_savings_tr: float
    o29b_savings_te: float
    o29b_savings_increment: float
    o29b_savings_es_june: float
    o29b_savings_es_december: float

    o29bis_money_te: float
    o29bis_money_tr: float

    o31_actions_tr: int
    o31_actions_te: int
    o31_actions_increment: float
    o31_actions_es_june: int
    o31_actions_es_december: int
    o31_money_te: float
    o31_money_es_june: float
    o31_money_es_december: float

    o37_m2_tr: float
    o37_m2_te: float
    o37_m2_increment: float
    o37_m2_es_june: float
    o37_m2_es_december: float
    o37_money_te: float
    o37_money_es_june: float
    o37_money_es_december: float