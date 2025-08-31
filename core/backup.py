import shutil
import os
from datetime import datetime

def backup_database():
    try:
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = "backups"
        os.makedirs(backup_dir, exist_ok=True)

        src = os.path.join("logs", "bot.db")
        dst = os.path.join(backup_dir, f"bot_backup_{now}.db")

        shutil.copy2(src, dst)
        print(f"Backup realizado com sucesso: {dst}")
        return dst
    except Exception as e:
        print(f"Erro no backup do banco de dados: {e}")
        return None
