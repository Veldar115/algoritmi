from collections import deque
search_friends = deque()
graph = {}
def is_mango_seller(person):
    if person ==  "миша":
        return True
    return False
graph["me"] = ["Сергей", "миша","Рома"]
graph["Сергей"] = ["Михаил","Драугр"]
graph["Михаил"] = []
graph["Драугр"] = []
graph["Руслан"] = []
graph["Мимир"] = []
graph["Бегемот"] = []
graph["Олег"] = []
graph["миша"] = ["Олег",'Руслан']
graph["Рома"] = ["Бегемот",'Мимир']
search_friends += graph["me"]
while search_friends:
    person = search_friends.popleft()
    if is_mango_seller(person):
        print("prodavets naiden")
        break
    else:
        search_friends += graph[person]
print(person)
print(search_friends)
search_friends += graph["Сергей"]
print(search_friends)
print(is_mango_seller(person))