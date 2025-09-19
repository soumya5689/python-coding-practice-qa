def max_number_of_balloons(text):
    from collections import Counter
    char_counter = Counter(text)
    required_counter = {"b":1, "a":1, "l":2, "o":2, "n":1}
    balloon_count = min(map(lambda x: char_counter[x] // required_counter[x] , required_counter))
    return balloon_count

text = "loonbalxballpoon"
print(max_number_of_balloons(text))