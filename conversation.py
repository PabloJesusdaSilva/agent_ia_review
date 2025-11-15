import json
from llm import return_json_ai

# ETAPA 1
review_list = []

with open('reviews.txt', 'r', encoding='utf-8') as file:
    for line in file:
        review_list.append(line.strip())


# ETAPA 2 E 3
review_list_json = []

for review in review_list:
    review_json = return_json_ai(review)
    review_dict = json.loads(review_json)
    review_list_json.append(review_dict)


# ETAPA 4
def count_descriptions(dictionary_list):
    count_positive = 0
    count_negative = 0
    count_neutral = 0

    dict_list_str = []

    for dict in dictionary_list:
        if dict[avaliacao] == 'Positiva':
            count_positive += 1
        elif dict[avaliacao] == 'Negativa':
            count_negative += 1
        else:
            count_neutral += 1

        dict_list_str.append(str(dict))  
    
    join_text = "#####".join(dict_list_str)

    return count_positive, count_negative, count_neutral, join_text

pos, neg, neut, texts = count_descriptions(review_list_json)
print(f"Positive: {pos}\n")
print(f"Negative: {neg}\n")
print(f"Neutral: {neut}\n")
print(f"Texts: {texts}\n")