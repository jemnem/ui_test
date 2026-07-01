from dataclasses import dataclass, field

from framework.data_factory import BaseData, fake


@dataclass
class ProductData:
    name: str = field(default_factory=lambda: f"测试商品_{BaseData.random_str()}")
    sku: str = field(default_factory=BaseData.random_sku)
    price: str = "99.90"
    original_price: str = "129.90"
    stock: str = "100"
    sort: str = "0"
    image: str = ""
    desc: str = field(default_factory=lambda: fake.sentence())


@dataclass
class ShippingData:
    shipping_no: str = field(default_factory=BaseData.random_tracking_no)
