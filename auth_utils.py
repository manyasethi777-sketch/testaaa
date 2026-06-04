import logging
import hashlib

# 1. Logging Function
def log_security_event(event_name: str, user_id: int) -> bool:
    """Logs a warning for suspicious activity."""
    logging.warning(f"SECURITY EVENT [{event_name}] triggered by user {user_id}")
    return True

# 2. Logical & Arithmetic Function
def calculate_backoff_time(failed_attempts: int) -> int:
    """Calculates exponential backoff time in seconds (max 5 minutes)."""
    if failed_attempts <= 0:
        return 0
    return min(2 ** failed_attempts, 300)

# 3. Authentication Function
def verify_api_key(provided_key: str, stored_hash: str) -> bool:
    """Simulates a basic hash check for an API key."""
    if not provided_key or not stored_hash:
        return False
    
    provided_hash = hashlib.sha256(provided_key.encode()).hexdigest()
    return provided_hash == stored_hash