from dataclasses import dataclass
from pathlib import Path
from datetime import datetime
from os import stat_result
from typing import Literal

from . import settings

@dataclass
class FileItem:

    path: Path
    name: str
    date: datetime
    stat: stat_result

class Files:

    def __init__(
            self,
            source: Literal[
                'I1_AG', 'I2_AG',
                'I1I2_HQ', 'I1I2_IF',
                'I5_F', 'I5_E'
            ]
        ):

        self.source = source
        self.path_directory = self._get_path_dir()
        self.date_splitter = self._get_date_splitter()
        self.date_format = self._get_date_format()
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
            if 'xls' in path.suffix
        ]
        items.sort(key=lambda item: item.date)
        
        return items