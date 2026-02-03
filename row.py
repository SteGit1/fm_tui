from enum import IntEnum
from pathlib import Path

class DirectoryType(IntEnum):
    File = 0
    Folder = 1
    Unknown = 2

class Row:
    
    def __init__(self, path: Path):
        
        self.item_path = path
        self.is_file = False
        self.stat = None
        
        self.name = "N/A"
        self.ext = "N/A"
        self.type = DirectoryType.Unknown
        
        self.size = "N/A"
        self.mod = "N/A"
        
        self.ok = True
        self.is_system = False
        
        try:
            self.stat = path.stat()
            self.is_file = path.is_file()
            
            if self.is_file:
                self.name = self.item_path.stem
                self.ext = path.suffix
                self.type = DirectoryType.File
                self.size = self.stat.st_size
            else:
                self.name = self.item_path.name
                self.type = DirectoryType.Folder
            
            self.mod = self.stat.st_mtime
            self.is_system = self.name.startswith("$")
            
            self.in_lst = [self.name, self.type.name, self.size, self.ext, self.mod]
            
        except OSError:
            self.ok = False
    
    @staticmethod
    def get_selected_rows(path: Path):
        return [r for r in (Row(item) for item in path.iterdir()) if r.ok]
    
    @staticmethod
    def get_prepared_list_rows(path: Path) -> list[Row]:
        return sorted(
            Row.get_selected_rows(path), 
            key = lambda x: (x.is_file, x.name.lower())
            )
    
    