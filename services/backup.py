"""
==========================================================
GITM Feedback Automation System

backup.py

Excel Backup Manager

Author : Nishant Khatri
==========================================================
"""

import shutil
import zipfile
from pathlib import Path
from datetime import datetime

from logger import info, warning, error
from config import BACKUP_DIR


class BackupManager:

    def __init__(self):

        self.backup_root = Path(BACKUP_DIR)

        self.backup_root.mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================

    def timestamp(self):

        return datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

    # =====================================================

    def create_backup_folder(self):

        folder = self.backup_root / self.timestamp()

        folder.mkdir(

            parents=True,

            exist_ok=True

        )

        info(f"Backup Folder Created : {folder}")

        return folder

    # =====================================================

    def backup_file(self, file_path):

        file_path = Path(file_path)

        folder = self.create_backup_folder()

        destination = folder / file_path.name

        shutil.copy2(

            file_path,

            destination

        )

        info(f"Backup : {destination}")

        return destination

    # =====================================================

    def backup_files(self, file_list):

        folder = self.create_backup_folder()

        copied = []

        for file in file_list:

            file = Path(file)

            destination = folder / file.name

            shutil.copy2(

                file,

                destination

            )

            copied.append(destination)

        info(f"{len(copied)} Files Backed Up")

        return copied

    # =====================================================

    def backup_folder(self, source_folder):

        source_folder = Path(source_folder)

        destination = self.backup_root / self.timestamp()

        shutil.copytree(

            source_folder,

            destination

        )

        info("Complete Folder Backup Created")

        return destination

    # =====================================================

    def zip_backup(self, backup_folder):

        backup_folder = Path(backup_folder)

        zip_file = backup_folder.with_suffix(".zip")

        with zipfile.ZipFile(

                zip_file,

                "w",

                zipfile.ZIP_DEFLATED

        ) as zipf:

            for file in backup_folder.rglob("*"):

                if file.is_file():

                    zipf.write(

                        file,

                        file.relative_to(

                            backup_folder

                        )

                    )

        info(f"ZIP Created : {zip_file}")

        return zip_file

    # =====================================================

    def restore_backup(

            self,

            backup_folder,

            destination):

        backup_folder = Path(backup_folder)

        destination = Path(destination)

        destination.mkdir(

            parents=True,

            exist_ok=True

        )

        for file in backup_folder.rglob("*"):

            if file.is_file():

                shutil.copy2(

                    file,

                    destination / file.name

                )

        info("Backup Restored")

    # =====================================================

    def delete_backup(

            self,

            backup_folder):

        backup_folder = Path(backup_folder)

        if backup_folder.exists():

            shutil.rmtree(backup_folder)

            info(

                f"Backup Deleted : {backup_folder}"

            )

    # =====================================================

    def list_backups(self):

        backups = []

        for folder in self.backup_root.iterdir():

            if folder.is_dir():

                backups.append(folder)

        backups.sort(

            reverse=True

        )

        return backups

    # =====================================================

    def latest_backup(self):

        backups = self.list_backups()

        if backups:

            return backups[0]

        return None

    # =====================================================

    def verify_backup(

            self,

            backup_folder):

        backup_folder = Path(backup_folder)

        if not backup_folder.exists():

            return False

        files = list(

            backup_folder.rglob("*")

        )

        if len(files) == 0:

            return False

        return True

    # =====================================================

    def delete_old_backups(

            self,

            keep=10):

        backups = self.list_backups()

        if len(backups) <= keep:

            return

        for folder in backups[keep:]:

            shutil.rmtree(folder)

            info(

                f"Old Backup Removed : {folder}"

            )

    # =====================================================

    def backup_information(

            self,

            backup_folder):

        backup_folder = Path(backup_folder)

        total_files = 0

        total_size = 0

        for file in backup_folder.rglob("*"):

            if file.is_file():

                total_files += 1

                total_size += file.stat().st_size

        return {

            "folder": str(backup_folder),

            "files": total_files,

            "size": total_size

        }

    # =====================================================

    def print_summary(self):

        print()

        print("=" * 45)

        print("Available Backups")

        print("=" * 45)

        print()

        for backup in self.list_backups():

            print(backup.name)

        print()

        print("=" * 45)


backup = BackupManager()


if __name__ == "__main__":

    print()

    print("Backup Manager Ready")