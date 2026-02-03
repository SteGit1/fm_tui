from datetime import datetime
from row import Row

class FormatRow:

    def __init__(self, row: Row):
        
        self.name = row.name
        self.ext = row.ext
        self.type = row.type.name
        
        self.stat = row.stat
        self.size = row.size
        self.mod = row.mod
        
        self.is_file = row.is_file
        self.is_system = row.is_system
        
        self.inlst_str_row = [
            f"{self.format_name()}", 
            f"{self.format_type()}", 
            f"{self.format_size()}", 
            f"{self.format_ext()}", 
            f"{self.format_mod()}"
            ]
            
    def format_size(self) -> str:
        
        format_size = ""

        if self.is_file:
            if    self.size >= 2 ** 30: format_size = f"[green]{self.size / 2 ** 30:.2f} GB"
            elif  self.size >= 2 ** 20: format_size = f"[green]{self.size / 2 ** 20:.2f} MB"
            elif  self.size >= 2 ** 10: format_size = f"[green]{self.size / 2 ** 10:.2f} KB"
            else: format_size = f"[green]{self.size} bytes"
        elif self.is_system:
            format_size = f"[blue]{self.size}"
        else:
            format_size = f"[bold blue]{self.size}"
            
        return format_size
    
    def format_name(self) -> str:
        
        format_name = ""
        
        if self.is_file:
            format_name = f"[green]{self.name}"
        elif self.is_system:
            format_name = f"[blue]{self.name}"
        else:
            format_name = f"[bold blue]{self.name}"
        
        return format_name
            
    def format_type(self) -> str:
        
        format_type = ""
        
        if self.is_file:
            format_type = f"[green]{self.type}"
        elif self.is_system:
            format_type = f"[blue]{self.type}"
        else:
            format_type = f"[bold blue]{self.type}"
        
        return format_type

    def format_ext(self) -> str:
        
        format_ext = ""
        if self.is_file:
            format_ext = f"[green]{self.ext}"
        elif self.is_system:
            format_ext = f"[blue]{self.ext}"
        else:
            format_ext = f"[bold blue]{self.ext}"
            
        return format_ext

    def format_mod(self) -> str:
        modified_time = datetime.fromtimestamp(self.mod)
        return modified_time.strftime("%Y-%m-%d %H:%M:%S")