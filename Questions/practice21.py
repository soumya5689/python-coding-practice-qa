def merge_alternatly(str1, str2):
    merged_str = []
    len1, len2 = len(str1), len(str2)
    max_len  = max(len1, len2)

    for i in range (max_len):
        if i < len1:
            merged_str.append(str1[i])
        if i < len2:
            merged_str.append(str2[i])
    return ''.join(merged_str)


str1 = "abc"
str2 = "1234567"

print(merge_alternatly(str1, str2))