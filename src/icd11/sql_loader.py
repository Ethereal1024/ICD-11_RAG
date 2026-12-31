import re
from pathlib import Path


def load_sql(path: Path) -> dict[str, str]:
    content = path.read_text(encoding="utf-8")
    
    pattern = r"^-- name:[ \t]*(\w+)[ \t]*$"
    parts = re.split(pattern, content, flags=re.MULTILINE)
    
    statements = {}
    for name, sql in zip(parts[1::2], parts[2::2]):
        if name in statements:
            raise ValueError(f"Duplicate SQL statement: {name}")
        statements[name] = sql.strip()
        
    return statements

def load_sql_files(*paths: Path) -> dict[str, str]:
    statements = {}
    
    for path in paths:
        sql = load_sql(path)
        if duplicates := statements.keys() & sql.keys():
            raise ValueError(f"Duplicate SQL statements: {duplicates}")
        
        statements.update(sql)
        
    return statements
