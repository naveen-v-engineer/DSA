def add_numbers(nums:int):
    if nums<0:
        raise ValueError("Negative and number are not applicable")
    total=0
    conversion=str(nums)
    for x in conversion:
        total=total+int(x)
    return total




  