
import json
# with open("file.json","rt") as fh:
#     data = json.load(fh)
# print(data)
# print(type(data))

student1 = {
    'id': '101',
    'name': 'john',
    'age': 22,
    'marks': {'sub1': 34},
    'skill': ['dsa', 'python']
}
with open('file.json', 'w') as fh:
    json.dump(student1, fh,indent=4)

