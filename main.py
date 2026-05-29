class BackupManager:
    def __init__(self):
        self.backups = []
        self.file_paths = []

    def add_file(self, file_path):
        self.file_paths.append(file_path)

    def remove_file(self, file_path):
        if file_path in self.file_paths:
            self.file_paths.remove(file_path)

    def create_backup(self):
        backup_files = []
        for file_path in self.file_paths:
            try:
                with open(file_path, 'r') as file:
                    backup_files.append(file.read())
                print(f"Backup of {file_path} created successfully")
            except FileNotFoundError:
                print(f"File {file_path} not found")
        self.backups.append(backup_files)

    def restore_backup(self, backup_index):
        if backup_index < len(self.backups):
            backup_files = self.backups[backup_index]
            for i, file_path in enumerate(self.file_paths):
                try:
                    with open(file_path, 'w') as file:
                        file.write(backup_files[i])
                    print(f"File {file_path} restored successfully")
                except Exception as e:
                    print(f"Error restoring file {file_path}: {str(e)}")
        else:
            print("Invalid backup index")

    def list_backups(self):
        print("Available backups:")
        for i in range(len(self.backups)):
            print(f"Backup {i+1}")

    def list_files(self):
        print("Files to backup:")
        for file_path in self.file_paths:
            print(file_path)

def main():
    backup_manager = BackupManager()
    while True:
        print("\nBackup Manager Menu:")
        print("1. Add file to backup")
        print("2. Remove file from backup")
        print("3. Create backup")
        print("4. Restore backup")
        print("5. List backups")
        print("6. List files")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            file_path = input("Enter file path: ")
            backup_manager.add_file(file_path)
        elif choice == "2":
            file_path = input("Enter file path: ")
            backup_manager.remove_file(file_path)
        elif choice == "3":
            backup_manager.create_backup()
        elif choice == "4":
            backup_index = int(input("Enter backup index: ")) - 1
            backup_manager.restore_backup(backup_index)
        elif choice == "5":
            backup_manager.list_backups()
        elif choice == "6":
            backup_manager.list_files()
        elif choice == "7":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()