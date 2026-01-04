import hashlib
import time

def generate_hash(data : str) -> str:
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


class timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc, tb):
        self.end = time.perf_counter()
        self.elapsed = (self.end - self.start) * 1000


