from pathlib import Path
from datetime import datetime
from typing import Literal

from .types import FileItem
from . import settings

class Files:

    def __init__(
            self,
            source: Literal[
                'I1_AG', 'I2_AG',
                'I1I2_HQ', 'I1I2_IF',
                'I1_PS_P1', 'I1_PS_P3', 'I1_PS_P4', 'I2_PS_P6',
                'I5_F', 'I5_E'
            ]
        ):

        self.source = source
        self.path_directory = self._get_path_dir()
        self.date_splitter = self._get_date_splitter()
        self.date_format = self._get_date_format()
        self.data_type = self._get_data_type()
        self.items: list[FileItem] = self._get_items()
        self.last_item: FileItem = self.items[-1]

    def _get_path_dir(self) -> Path:

        try:
            return settings.__dict__[f'PATH_{self.source}']
        except:
            raise KeyError(
                f'{settings.RED}Unable to find PATH_{self.source} in settings.{settings.RESET}'
            )

    def _get_date_splitter(self) -> str:
        
        try:
            return settings.__dict__[f'DATE_SPLITTER_{self.source}']
        except:
            raise KeyError(
                f'{settings.RED}Unable to find DATE_SPLITTER_{self.source} in settings.{settings.RESET}'
            )

    def _get_date_format(self) -> str:
        
        try:
            return settings.__dict__[f'DATE_FORMAT_{self.source}']
        except:
            raise KeyError(
                f'{settings.RED}Unable to find DATE_FORMAT_{self.source} in settings.{settings.RESET}'
            )
        
    def _get_data_type(self) -> str:
        return 'doc' if self.source == 'I1I2_IF' else 'xls'

    def _get_items(self):

        items = [
            FileItem(
                path=path,
                name=path.name,
                date=datetime.strptime(
                    path.name.split(self.date_splitter)[0],
                    self.date_format
                ),
                stat=path.stat()
            )
            for path in self.path_directory.iterdir()
            if self.data_type in path.suffix
        ]
        items.sort(key=lambda item: item.date)
        
        return items