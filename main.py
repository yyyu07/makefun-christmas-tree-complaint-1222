"""One Line: The Christmas Tree's Complaint on Christmas Morning.

A single line (<=200 characters) spoken by the tree itself after a night
of holding up ornaments, lights and a star while everyone else slept.
"""

LINE = (
    "I've held your crooked star since December 1st, survived tinsel, "
    "lights and the cat climbing me all night, and my water bowl's "
    "still empty — but sure, "
    "sing about how lovely I am."
)
# Voice note: specific grievances first, the carol callback as the sting.

assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

if __name__ == "__main__":
    print(LINE)
