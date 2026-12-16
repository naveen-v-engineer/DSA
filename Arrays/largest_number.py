def find_largest(inputs):
    if inputs is None:
        return None
    new_list=[]
    largest_num=inputs[0]
    second_largest=0
    length=len(inputs)
    for x in range(1,length):
        if inputs[x]>largest_num:
            largest_num=inputs[x]
    for x in range(length):
        if inputs[x]!=largest_num:
            if inputs[x]>second_largest:
             second_largest=inputs[x]
    return second_largest
          


print(find_largest([25,30,12,26,28]))
 


