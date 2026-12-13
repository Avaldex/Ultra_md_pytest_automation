import pytest
from playwright.sync_api import expect

from components.search_component import SearchComponent


UNKNOWN_QUERY = "zzqx958731xyz"


@pytest.mark.parametrize(
    "query",
    [
        pytest.param(UNKNOWN_QUERY, id="unknown-product"),
        pytest.param("   ", id="whitespace-only"),
    ],
)
def test_search_replaces_previous_results_with_empty_state(
    search: SearchComponent, query: str
):
    search.type_text("iphone")
    expect(search.find_product("iPhone")).to_be_visible(timeout=20_000)

    search.fill(query)
    expect(search.empty_title).to_be_visible(timeout=20_000)
    expect(search.empty_title).to_have_text(
        "Pentru cererea dumneavoastră nu s-au găsit rezultate"
    )
    expect(search.results).to_be_hidden()


def test_search_recovers_after_no_results(search: SearchComponent):
    search.type_text(UNKNOWN_QUERY)
    expect(search.empty_title).to_be_visible(timeout=20_000)

    search.fill("iphone")
    expect(search.find_product("iPhone")).to_be_visible(timeout=20_000)
    expect(search.empty_title).to_be_hidden()
