"""
Design Memory Allocator (Medium).

LeetCode: https://leetcode.com/problems/design-memory-allocator
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
class AllocatorAttemptA:
    def __init__(self, n: int):
        """Initialize an allocator with n memory units."""
        self.memory = [0] * n

    def allocate(self, size: int, mID: int) -> int:
        """Allocate size units with mID; return start index or -1."""
        count = 0
        for i in range(len(self.memory)):
            if self.memory[i] == 0:
                count+=1
            else:
                count = 0
            if count == size:
                start = i-size+1
                for j in range(start, i+1):
                    self.memory[j] = mID
                return start
        return -1
                    
            

    def freeMemory(self, mID: int) -> int:
        """Free all units with mID; return number of units freed."""
        count = 0
        for i in range(len(self.memory)):
            if self.memory[i] == mID:
                self.memory[i] = 0
                count+=1
        return count


# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
class AllocatorAttemptB:
    def __init__(self, n: int):
        """Initialize an allocator with n memory units."""
        # TODO: implement
        raise NotImplementedError

    def allocate(self, size: int, mID: int) -> int:
        """Allocate size units with mID; return start index or -1."""
        # TODO: implement
        raise NotImplementedError

    def freeMemory(self, mID: int) -> int:
        """Free all units with mID; return number of units freed."""
        # TODO: implement
        raise NotImplementedError


# Default export used by tests (switch when ready).
Allocator = AllocatorAttemptA
