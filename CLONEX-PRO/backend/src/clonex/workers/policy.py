TASK_TIMEOUT_SECONDS=45
MAX_RETRIES=2
def can_retry(attempt:int)->bool:return attempt<MAX_RETRIES
