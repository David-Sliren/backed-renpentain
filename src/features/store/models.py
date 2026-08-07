from beanie import Document


class Articles(Document):
    name: str
    amount: int
    buy: bool


class Store(Document):
    name: str
    # articles: list[Articles] | None
