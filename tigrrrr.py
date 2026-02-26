# from collections import deque
# search_friends = deque()
# graph = {}
# def is_mango_seller(person):
#     if person ==  "миша":
#         return True
#     return False
# graph["me"] = ["Сергей", "миша","Рома"]
# graph["Сергей"] = ["Михаил","Драугр"]
# graph["Михаил"] = []
# graph["Драугр"] = []
# graph["Руслан"] = []
# graph["Мимир"] = []
# graph["Бегемот"] = []
# graph["Олег"] = []
# graph["миша"] = ["Олег",'Руслан']
# graph["Рома"] = ["Бегемот",'Мимир']
# search_friends += graph["me"]
# while search_friends:
#     person = search_friends.popleft()
#     if is_mango_seller(person):
#         print("prodavets naiden")
#         break
#     else:
#         search_friends += graph[person]
# print(person)
# print(search_friends)
# search_friends += graph["Сергей"]
# print(search_friends)
# print(is_mango_seller(person))


graph = {}
graph['start'] = {}
graph['start']['a'] = 6
graph['start']['b'] = 2
graph['a'] = {}
graph['a']['finish'] = 1
graph['b'] = {}
graph['b']["a"] = 7
graph["b"]["finish"] = 5
graph["finish"] = {}
print(graph)

costs = {}
costs["a"] = 6
costs["b"] = 2
costs["finish"] = float("inf")
print(costs["finish"])

parents = {}
parents["a"] = "start"
parents["b"] = "start"
parents["finish"] = None
print(parents['finish'])

processed = []
def find_lower_node(costs):
    lowest_cost = float("inf")
    lowest_cost_node = None
    for node in costs:
        cost = costs[node]
        if cost < lowest_cost and node not in processed:
            lowest_cost = cost
            lowest_cost_node = node
    return lowest_cost_node
node = find_lower_node(costs)
while node is not None:
    cost = costs[node]
    neighbours = graph[node]
    for n in neighbours.keys():
        new_cost = cost + neighbours[n]
        if costs[n] > new_cost:
            parents[n] = node
    processed.append(node)
    node = find_lower_node(costs)
def format_path(parents, start, end):
    path = []
    current = end
    while current != start:
        path.insert(0, current)
        current = parents[current]
    path.insert(0, start)
    return " → ".join(path)
# Форматированный вывод пути
final_path = format_path(parents, "start", "finish")
print(final_path)
# print(parents)