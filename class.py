class Member:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def age_add(self):
        self.age += 1

    def set_name(self, name: str) -> None:
        self.name = name


ym = Member('신용민', 27)
ym.age_add()


