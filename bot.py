import os
from syncbackup import SyncBackupClient

# Connect to 32-byte real-time sync & persistent backup engine
db = SyncBackupClient(api_key=os.getenv("SYNCBACKUP_KEY", ""))

def handle_user_action(user_slot: int, points: int):
    db.patch(user_slot, points)
    return db.read(user_slot)

if __name__ == "__main__":
    print("Synced state in 32 bytes:", handle_user_action(0, 100))
