from pathlib import Path
from textual.app import App
from textual.widgets import DataTable
from textual.app import ComposeResult

from row import Row
from formatrow import FormatRow as fRow

import platform

PATH = "C:\\"

class FM(App):
    
    BINDINGS = [
        ("q", "quit", "Quit"), 
        ("backspace", "back", "Up"),
        ("enter", "forward", "Down")
        ]
    
    current_path = ""
    
    def compose(self) -> ComposeResult:
        yield DataTable()
        
    def on_mount(self) -> None:
        table = self.query_one(DataTable)
        
        table.focus()
        table.cursor_type = "row"
        
        table.add_columns("№", "Name", "Type", "Size", "Ext", "Modified")
        
        if not self.current_path:
            match platform.system():
                case "Windows":
                    self.current_path = "C:\\"
                case "Linux":
                    self.current_path = "/"
                case "Darwin":
                    self.current_path = "/"
                case _:
                    self.current_path = "/"
                    
        self.load_table(table) 
    
    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        p = Path(str(event.row_key.value))
        self.action_forward(p)
    
    def action_back(self):
        p = Path(self.current_path)
        if p.parent != p:
            self.current_path = str(p.parent)
            self.load_table(self.query_one(DataTable))
        else:
            self.action_notify("You in the root of the directory")
        
    def action_forward(self, p:Path):
        if p.is_file():
            self.action_notify("It's file, we don't relize function for open. Sorry (ツ)")
            return
        self.current_path = str(p)
        self.load_table(self.query_one(DataTable))
        
    def load_table(self, table: DataTable):
        table.clear(columns=False)
        try:
            for index, row in enumerate(Row.get_prepared_list_rows(Path(self.current_path)), start=1):
                    frow = fRow(row)
                    table.add_row(str(index), *frow.inlst_str_row, key = row.item_path)
                    
            if not table.row_count:
                self.action_notify("Folder is empty")
        except (OSError, PermissionError) as ex:
            self.action_notify(f"Access error: {ex}")
        except Exception as ex:
            self.action_notify(f"Unknown error: {ex}")
    
        
if __name__ == "__main__":
    FM().run()