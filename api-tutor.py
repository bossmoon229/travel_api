# from requests import get
# from pprint import PrettyPrinter
#
#
#
# # BASE_URL = "https://pythonium.net/api/checker"
# BASE_URL = "https://randomuser.me"
# ALL_JSON = "/api/"
#
# printer = PrettyPrinter()
#
# def links():
#     data = get(BASE_URL + ALL_JSON).json()
#     links = data['results']
#     user = links[0]
#     return user
#
#
# # printer.pprint(links)
#
#
# def get_location():
#     location = links()['location']
#     data = get(BASE_URL + location).json()
#
#     printer.pprint(data)
#
# get_location()

class Dog:

    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

d = Dog("Tim")
print(d.name)
d2 = Dog("Bill")
print(d2.get_name())
