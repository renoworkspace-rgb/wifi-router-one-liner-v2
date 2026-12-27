LINE = (
    "One packet from glory at 99%, I panicked and chose drama over duty"
    "—your download got a cliffhanger, not a file."
)

assert "\n" not in LINE
assert len(LINE) <= 180

print(LINE)
