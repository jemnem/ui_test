from dataclasses import dataclass
from faker import Faker

fake = Faker("zh_CN")


class BaseData:
    @staticmethod
    def random_str(length: int = 8) -> str:
        return fake.uuid4()[:length]

    @staticmethod
    def random_sku() -> str:
        return f"SKU-{fake.bothify('????-####')}"

    @staticmethod
    def random_tracking_no() -> str:
        return f"SF{fake.numerify('############')}"
