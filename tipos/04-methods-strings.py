animal = "  HAppy monKey  "

print("upper method: ", animal.upper())
print("lower method: ", animal.lower())

# yes, we can concatenate strings methods.
print("capitalize method: ", animal.strip().capitalize())
print("title method: ", animal.title())
print("strip method: ", animal.strip())
print("strip method: ", animal.lstrip())
print("strip method: ", animal.rstrip())


# returns the index of the strin we are looking for, if not founded returns -1
print("find method: ", animal.find("monk"))

print("replace method: ", animal.replace("H", "Z"))

print("monK" in animal)  # returns a boolean
print("monK" not in animal)
