def by_test_id(test_id: str) -> str:
    return f'[data-testid="{test_id}"]'


def by_test_id_prefix(prefix: str) -> str:
    return f'[data-testid^="{prefix}"]'


def row_button(prefix: str, row_id: int) -> str:
    return f'[data-testid="{prefix}_{row_id}"]'
