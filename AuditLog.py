"""
!DISCLAIMER! I have used external sources when attending towards the cybersecurity element.
Here are the sources I have utilize to help me develop my code and teach me: 
https://stackoverflow.com/questions/11710469/how-to-get-python-to-display-the-current-eastern-time
https://dev.to/hafiz_shamnad/day-20-how-i-built-a-file-integrity-monitor-in-python-to-detect-file-tampering-260p
https://medium.com/@hosopunk5/understanding-and-mastering-sha-256-how-hash-functions-secure-your-data-711b1c42a6c2
https://run.asegya.com/learn/python-digital-forensics/df-detecting-tampering

This file wouldn't have been created without these external sources.

AuditLog.py

Records security-related game events in audit_log.txt.
Each entry contains a timestamp, message, previous hash and SHA-256 hash to help detect tampering
"""

# imports
import json
import os
import hashlib
from datetime import datetime
from zoneinfo import ZoneInfo

# text file where data is recorded on
AUDIT_FILE = "audit_log.txt"


def calculate_hash(entry): # this function was a bit of a nightmare to make. It should be working though do tell if it isn't working -Alejandro
    """
    Calculates a SHA-256 hash code for an audit log entry.

    Function creates a dictionary containing entry's timestamp, message and prevoius hash.
    Existing hash is excluded to remove risk of hash calcuation inconsistancy.

    Disctionary is converted into a consistently formatted JSON string using sorted keys and ficed separators.
    Ensures that same entry produces the same hash.

    JSON string encoded into UTF-8 and passed through the SHA-256 hasing algorithm 

    Args:
        entry (dict): Dictionary containing audit entry's timestamp, message and previous hash.

    Returns:
        str: SHA-256 hash as hex string (base-16)
    """
    # Exclude  hash itself when calculating the hash code
    entry_data = {
        "timestamp": entry["timestamp"],
        "message": entry["message"],
        "previous_hash": entry["previous_hash"]
    }

    # convert dictionary into consistent json
    entry_json = json.dumps(
        entry_data,
        sort_keys=True,
        separators=(",", ":")
    )

    return hashlib.sha256(entry_json.encode("utf-8")).hexdigest() 


def verify_log(path=AUDIT_FILE): # this function was a nightmare to make. It should be working though do tell if it isn't working -Alejandro
    """
    Verifies intergrity of audit log by checking each entry's SHA-256 hash and ensuring that entries are correctly linked.

    Function reads audit log line by line, checks that:
        Each entry contains all required fields,
        previous_hash matches the hash of the preceding entry,
        and stored hash matches its recalcualted hash.
    
    If any check fails. function identifies the issue and returns False. If all passes , returns True.
    If audit log does not exists, it is treated as a new empty log, returns True

    Args:
        path(str): The file path of audit log to verify. Defualts to AUDIT_FILE.

    Returns:
        bool: True if audit is valid. False if log has been modified, damaged, or unable to be read.
    """

    if not os.path.exists(path):
        return True

    previous_hash = "GENESIS"

    try:
        with open(path, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):

                entry = json.loads(line)

                #check required fields exist
                if not all(key in entry for key in (
                    "timestamp",
                    "message",
                    "previous_hash",
                    "hash"
                )):
                    print(f"Audit log error on line {line_number}!")
                    return False

                #Checks entry links to previous entry
                if entry["previous_hash"] != previous_hash:
                    print(f"Tampering detected on line {line_number}!")
                    return False

                #Recalculate hash
                expected_hash = calculate_hash(entry)

                #Compares calculated hash with stored hash
                if entry["hash"] != expected_hash:
                    print(f"Tampering detected on line {line_number}!")
                    return False

                #Store hash for checking the next entry
                previous_hash = entry["hash"]

        # Successsful verification
        return True

    # Verification failure, prints message 
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        print("Audit log is damaged or cannot be read!")
        return False


def log_event(message, path=AUDIT_FILE):
    """
    Records a new security event in the audit log.

    BEfore recording a new event, function verifies integrity of exising audit log using verify_log().
    If the integrity check fails, the new event is not recorded.

    Function retrieves the hash of the previous entry to maintain the hash chain.
    Creates a new audit entry containing:
        EST timestamp indicating when the event occured, 
        a message describing the security event,
        has of the previous audit entry. 

    A SHA-256 hash is calculated for the new entry and stored alongside its other details
    Entry is appended to the audit log as a JSON formatted line.

    Args;
        message (str): A short description of the security event being recorded.
        path (str): The file path of the audit log. Defualts to AUDIT_FILE.
    Returns:
        bool: True if the event was recorded successfully. False if integrity check failed or the even could not be written to audit log.
    """

    #Verify existing log before adding another entry
    if not verify_log(path):
        print("WARNING: Event not recorded! Audit log integrity check failed!")
        return False

    #gets hash of the previous entry
    previous_hash = "GENESIS"

    if os.path.exists(path) and os.path.getsize(path) > 0:
        with open(path, "r", encoding="utf-8") as file:
            last_entry = None

            for line in file:
                last_entry = json.loads(line)

            previous_hash = last_entry["hash"]

    #Creates new audit entry with timezone
    entry = {
        "timestamp": datetime.now(ZoneInfo("America/New_York")).isoformat(), # using EST 
        "message": str(message),
        "previous_hash": previous_hash
    }

    # calculate and attach its hash
    entry["hash"] = calculate_hash(entry)

    # Append the entry to the audit file
    try:
        with open(path, "a", encoding="utf-8") as file:
            file.write(json.dumps(entry) + "\n")

        return True

    except OSError:
        print("Unable to write to audit log.")
        return False


if __name__ == "__main__":

    print("Checking audit log integrity...")

    if verify_log():
        print("Audit log integrity verified.")
    else:
        print("WARNING: Audit log integrity check failed!")

    print("\nTesting audit log...")
    log_event("Audit log system started.")
