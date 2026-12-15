from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelMtggoldfishTournamentsResponseDoc = TypedDict('ModelMtggoldfishTournamentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishTournamentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishTournamentsResponse = TypedDict('ModelMtggoldfishTournamentsResponse', {
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'tournaments': NotRequired[list[ModelMtggoldfishTournamentSummary]],
}, total=False)

ModelMtggoldfishTournamentSummary = TypedDict('ModelMtggoldfishTournamentSummary', {
    'date': NotRequired[str],
    'deck_count': NotRequired[int],
    'format': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishTournamentResponseDoc = TypedDict('ModelMtggoldfishTournamentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishTournamentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishTournamentResponse = TypedDict('ModelMtggoldfishTournamentResponse', {
    'archetype_breakdown': NotRequired[list[ModelMtggoldfishArchetypeShare]],
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'source': NotRequired[str],
    'source_url': NotRequired[str],
    'standings': NotRequired[list[ModelMtggoldfishStanding]],
    'top_cards': NotRequired[list[ModelMtggoldfishTopCard]],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishTopCard = TypedDict('ModelMtggoldfishTopCard', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'copies': NotRequired[int],
    'deck_share_pct': NotRequired[float],
    'list': NotRequired[str],
    'rank': NotRequired[int],
}, total=False)

ModelMtggoldfishCardRef = TypedDict('ModelMtggoldfishCardRef', {
    'card_id': NotRequired[str],
    'card_path': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'reserved_list': NotRequired[bool],
    'set_code': NotRequired[str],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelMtggoldfishStanding = TypedDict('ModelMtggoldfishStanding', {
    'colors': NotRequired[str],
    'deck': NotRequired[str],
    'deck_id': NotRequired[str],
    'place': NotRequired[str],
    'player': NotRequired[str],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishArchetypeShare = TypedDict('ModelMtggoldfishArchetypeShare', {
    'archetype': NotRequired[str],
    'archetype_id': NotRequired[str],
    'decks': NotRequired[int],
    'share_pct': NotRequired[float],
}, total=False)

ModelMtggoldfishStaplesResponseDoc = TypedDict('ModelMtggoldfishStaplesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishStaplesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishStaplesResponse = TypedDict('ModelMtggoldfishStaplesResponse', {
    'cards': NotRequired[list[ModelMtggoldfishStaple]],
    'category': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMtggoldfishStaple = TypedDict('ModelMtggoldfishStaple', {
    'average_copies': NotRequired[float],
    'card': NotRequired[ModelMtggoldfishCardRef],
    'deck_share_pct': NotRequired[float],
    'mana_cost': NotRequired[str],
    'rank': NotRequired[int],
}, total=False)

ModelMtggoldfishSetsResponseDoc = TypedDict('ModelMtggoldfishSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishSetsResponse = TypedDict('ModelMtggoldfishSetsResponse', {
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[str]],
    'sets': NotRequired[list[ModelMtggoldfishSetSummary]],
    'total': NotRequired[int],
}, total=False)

ModelMtggoldfishSetSummary = TypedDict('ModelMtggoldfishSetSummary', {
    'block': NotRequired[str],
    'code': NotRequired[str],
    'groups': NotRequired[list[str]],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'release_date': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishSetResponseDoc = TypedDict('ModelMtggoldfishSetResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishSetResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishSetResponse = TypedDict('ModelMtggoldfishSetResponse', {
    'cards': NotRequired[list[ModelMtggoldfishSetCard]],
    'code': NotRequired[str],
    'current_subset': NotRequired[str],
    'fetched_at': NotRequired[str],
    'name': NotRequired[str],
    'price_history_id': NotRequired[str],
    'release_date': NotRequired[str],
    'set': NotRequired[str],
    'subsets': NotRequired[list[ModelMtggoldfishSubset]],
    'total_price_online': NotRequired[float],
    'total_price_paper': NotRequired[float],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishSubset = TypedDict('ModelMtggoldfishSubset', {
    'count': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelMtggoldfishSetCard = TypedDict('ModelMtggoldfishSetCard', {
    'arena': NotRequired[ModelMtggoldfishPriceChange],
    'card_id': NotRequired[str],
    'card_path': NotRequired[str],
    'finish': NotRequired[str],
    'foil': NotRequired[bool],
    'image': NotRequired[str],
    'mana_cost': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'online': NotRequired[ModelMtggoldfishPriceChange],
    'paper': NotRequired[ModelMtggoldfishPriceChange],
    'rarity': NotRequired[str],
    'set_code': NotRequired[str],
    'subset': NotRequired[str],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceChange = TypedDict('ModelMtggoldfishPriceChange', {
    'current': NotRequired[float],
    'day_delta': NotRequired[float],
    'day_pct': NotRequired[float],
    'week_delta': NotRequired[float],
    'week_pct': NotRequired[float],
}, total=False)

ModelMtggoldfishSearchResponseDoc = TypedDict('ModelMtggoldfishSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishSearchResponse = TypedDict('ModelMtggoldfishSearchResponse', {
    'cards': NotRequired[list[ModelMtggoldfishSearchCard]],
    'decks': NotRequired[list[ModelMtggoldfishSearchDeck]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'mode': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'sort_by': NotRequired[str],
    'sort_direction': NotRequired[str],
    'total': NotRequired[int],
    'tournaments': NotRequired[list[ModelMtggoldfishSearchTournament]],
}, total=False)

ModelMtggoldfishSearchTournament = TypedDict('ModelMtggoldfishSearchTournament', {
    'date': NotRequired[str],
    'format': NotRequired[str],
    'name': NotRequired[str],
    'tournament_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishSearchDeck = TypedDict('ModelMtggoldfishSearchDeck', {
    'archetype': NotRequired[str],
    'archetype_slug': NotRequired[str],
    'colors': NotRequired[str],
    'format': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishSearchCard = TypedDict('ModelMtggoldfishSearchCard', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'foil': NotRequired[bool],
    'price_paper': NotRequired[float],
    'rarity': NotRequired[str],
    'set_code': NotRequired[str],
    'set_name': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceListResponseDoc = TypedDict('ModelMtggoldfishPriceListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishPriceListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceListResponse = TypedDict('ModelMtggoldfishPriceListResponse', {
    'card_count': NotRequired[int],
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'list': NotRequired[str],
    'sets': NotRequired[list[ModelMtggoldfishPriceListSet]],
    'type': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceListSet = TypedDict('ModelMtggoldfishPriceListSet', {
    'cards': NotRequired[list[ModelMtggoldfishPriceListCard]],
    'set': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceListCard = TypedDict('ModelMtggoldfishPriceListCard', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'price': NotRequired[float],
    'rarity': NotRequired[str],
    'trend': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceIndexResponseDoc = TypedDict('ModelMtggoldfishPriceIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishPriceIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceIndexResponse = TypedDict('ModelMtggoldfishPriceIndexResponse', {
    'card_count_summary': NotRequired[str],
    'cards': NotRequired[list[ModelMtggoldfishIndexCard]],
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'index': NotRequired[str],
    'name': NotRequired[str],
    'summary': NotRequired[ModelMtggoldfishIndexSummary],
    'type': NotRequired[str],
}, total=False)

ModelMtggoldfishIndexSummary = TypedDict('ModelMtggoldfishIndexSummary', {
    'change': NotRequired[float],
    'declining_cards': NotRequired[int],
    'rising_cards': NotRequired[int],
    'total': NotRequired[float],
}, total=False)

ModelMtggoldfishIndexCard = TypedDict('ModelMtggoldfishIndexCard', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'day_delta': NotRequired[float],
    'day_pct': NotRequired[float],
    'price': NotRequired[float],
    'rarity': NotRequired[str],
    'set_code': NotRequired[str],
    'week_delta': NotRequired[float],
    'week_pct': NotRequired[float],
}, total=False)

ModelMtggoldfishPriceHistoryResponseDoc = TypedDict('ModelMtggoldfishPriceHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishPriceHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishPriceHistoryResponse = TypedDict('ModelMtggoldfishPriceHistoryResponse', {
    'currency': NotRequired[str],
    'events': NotRequired[list[ModelMtggoldfishHistoryEvent]],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'kind': NotRequired[str],
    'points': NotRequired[list[ModelMtggoldfishHistoryPoint]],
    'series': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelMtggoldfishHistoryPoint = TypedDict('ModelMtggoldfishHistoryPoint', {
    'date': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelMtggoldfishHistoryEvent = TypedDict('ModelMtggoldfishHistoryEvent', {
    'date': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelMtggoldfishMoversResponseDoc = TypedDict('ModelMtggoldfishMoversResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishMoversResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishMoversResponse = TypedDict('ModelMtggoldfishMoversResponse', {
    'currency': NotRequired[str],
    'direction': NotRequired[str],
    'fetched_at': NotRequired[str],
    'movers': NotRequired[list[ModelMtggoldfishMover]],
    'period': NotRequired[str],
    'scope': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelMtggoldfishMover = TypedDict('ModelMtggoldfishMover', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'change': NotRequired[float],
    'change_pct': NotRequired[float],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'set_name': NotRequired[str],
}, total=False)

ModelMtggoldfishMetagameResponseDoc = TypedDict('ModelMtggoldfishMetagameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishMetagameResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishMetagameResponse = TypedDict('ModelMtggoldfishMetagameResponse', {
    'archetypes': NotRequired[list[ModelMtggoldfishArchetype]],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'period': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMtggoldfishArchetype = TypedDict('ModelMtggoldfishArchetype', {
    'colors': NotRequired[str],
    'deck_count': NotRequired[int],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'key_cards': NotRequired[list[str]],
    'meta_share_pct': NotRequired[float],
    'name': NotRequired[str],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishFiltersResponseDoc = TypedDict('ModelMtggoldfishFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishFiltersResponse = TypedDict('ModelMtggoldfishFiltersResponse', {
    'card_deck_formats': NotRequired[list[str]],
    'deck_boards': NotRequired[list[str]],
    'deck_search_formats': NotRequired[list[str]],
    'deck_search_types': NotRequired[list[str]],
    'deck_types': NotRequired[list[str]],
    'metagame_formats': NotRequired[list[str]],
    'metagame_period_note': NotRequired[str],
    'mover_directions': NotRequired[list[str]],
    'mover_periods': NotRequired[list[str]],
    'mover_scope_note': NotRequired[str],
    'mover_scopes': NotRequired[list[str]],
    'price_history_kinds': NotRequired[list[str]],
    'price_indexes': NotRequired[list[str]],
    'price_lists': NotRequired[list[str]],
    'price_types': NotRequired[list[str]],
    'staple_categories': NotRequired[list[str]],
    'staple_formats': NotRequired[list[str]],
    'tournament_formats': NotRequired[list[str]],
    'verified': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckSearchResponseDoc = TypedDict('ModelMtggoldfishDeckSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishDeckSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckSearchResponse = TypedDict('ModelMtggoldfishDeckSearchResponse', {
    'decks': NotRequired[list[ModelMtggoldfishDeckSearchResult]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

ModelMtggoldfishDeckSearchResult = TypedDict('ModelMtggoldfishDeckSearchResult', {
    'author': NotRequired[str],
    'date': NotRequired[str],
    'deck_id': NotRequired[str],
    'format': NotRequired[str],
    'name': NotRequired[str],
    'source': NotRequired[str],
    'tournament_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckResponseDoc = TypedDict('ModelMtggoldfishDeckResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishDeckResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckResponse = TypedDict('ModelMtggoldfishDeckResponse', {
    'arena_rarities': NotRequired[str],
    'cards': NotRequired[list[ModelMtggoldfishDeckEntry]],
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'main_count': NotRequired[int],
    'sideboard_count': NotRequired[int],
    'total_price': NotRequired[float],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckEntry = TypedDict('ModelMtggoldfishDeckEntry', {
    'card': NotRequired[ModelMtggoldfishCardRef],
    'category': NotRequired[str],
    'price': NotRequired[float],
    'quantity': NotRequired[int],
    'section': NotRequired[str],
    'wildcards': NotRequired[str],
}, total=False)

ModelMtggoldfishCardDecksResponseDoc = TypedDict('ModelMtggoldfishCardDecksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishCardDecksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishCardDecksResponse = TypedDict('ModelMtggoldfishCardDecksResponse', {
    'card_id': NotRequired[str],
    'card_name': NotRequired[str],
    'decks': NotRequired[list[ModelMtggoldfishCardDeck]],
    'fetched_at': NotRequired[str],
    'formats': NotRequired[list[str]],
}, total=False)

ModelMtggoldfishCardDeck = TypedDict('ModelMtggoldfishCardDeck', {
    'archetype': NotRequired[str],
    'archetype_slug': NotRequired[str],
    'colors': NotRequired[str],
    'deck_count': NotRequired[int],
    'format': NotRequired[str],
    'price_paper': NotRequired[float],
    'rank': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishCardResponseDoc = TypedDict('ModelMtggoldfishCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishCardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishCardResponse = TypedDict('ModelMtggoldfishCardResponse', {
    'artist': NotRequired[str],
    'buylist_prices': NotRequired[list[ModelMtggoldfishVendorPrice]],
    'card_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'image': NotRequired[str],
    'legalities': NotRequired[list[ModelMtggoldfishLegality]],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'oracle_text': NotRequired[str],
    'path': NotRequired[str],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
    'printings': NotRequired[list[ModelMtggoldfishPrinting]],
    'rarity': NotRequired[str],
    'sell_prices': NotRequired[list[ModelMtggoldfishVendorPrice]],
    'set_name': NotRequired[str],
    'set_slug': NotRequired[str],
    'stat': NotRequired[str],
    'type_line': NotRequired[str],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelMtggoldfishVendorPrice = TypedDict('ModelMtggoldfishVendorPrice', {
    'market': NotRequired[str],
    'price': NotRequired[float],
    'url': NotRequired[str],
    'vendor': NotRequired[str],
}, total=False)

ModelMtggoldfishPrinting = TypedDict('ModelMtggoldfishPrinting', {
    'badges': NotRequired[list[str]],
    'card': NotRequired[ModelMtggoldfishCardRef],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
}, total=False)

ModelMtggoldfishLegality = TypedDict('ModelMtggoldfishLegality', {
    'format': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelMtggoldfishAutocompleteResponseDoc = TypedDict('ModelMtggoldfishAutocompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishAutocompleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishAutocompleteResponse = TypedDict('ModelMtggoldfishAutocompleteResponse', {
    'fetched_at': NotRequired[str],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelMtggoldfishSuggestion]],
}, total=False)

ModelMtggoldfishSuggestion = TypedDict('ModelMtggoldfishSuggestion', {
    'card_id': NotRequired[str],
    'card_path': NotRequired[str],
    'finish': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'oracle_name': NotRequired[str],
    'set': NotRequired[str],
    'set_code': NotRequired[str],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelMtggoldfishArchetypeResponseDoc = TypedDict('ModelMtggoldfishArchetypeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMtggoldfishArchetypeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMtggoldfishArchetypeResponse = TypedDict('ModelMtggoldfishArchetypeResponse', {
    'archetype': NotRequired[str],
    'author': NotRequired[str],
    'card_breakdown': NotRequired[list[ModelMtggoldfishBreakdownCard]],
    'deck_date': NotRequired[str],
    'deck_source': NotRequired[str],
    'deck_source_url': NotRequired[str],
    'decklist': NotRequired[ModelMtggoldfishDecklist],
    'event': NotRequired[str],
    'event_result': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'name': NotRequired[str],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
    'recent_decks': NotRequired[list[ModelMtggoldfishEventDecks]],
    'representative_deck_id': NotRequired[str],
    'tournament_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishEventDecks = TypedDict('ModelMtggoldfishEventDecks', {
    'date': NotRequired[str],
    'decks': NotRequired[list[ModelMtggoldfishDeckRow]],
    'name': NotRequired[str],
    'tournament_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishDeckRow = TypedDict('ModelMtggoldfishDeckRow', {
    'colors': NotRequired[str],
    'deck_id': NotRequired[str],
    'name': NotRequired[str],
    'place': NotRequired[str],
    'player': NotRequired[str],
    'price_online': NotRequired[float],
    'price_paper': NotRequired[float],
    'url': NotRequired[str],
}, total=False)

ModelMtggoldfishDecklist = TypedDict('ModelMtggoldfishDecklist', {
    'main': NotRequired[list[ModelMtggoldfishDeckCard]],
    'main_count': NotRequired[int],
    'other': NotRequired[dict[str, list[ModelMtggoldfishDeckCard]]],
    'sideboard': NotRequired[list[ModelMtggoldfishDeckCard]],
    'sideboard_count': NotRequired[int],
}, total=False)

ModelMtggoldfishDeckCard = TypedDict('ModelMtggoldfishDeckCard', {
    'name': NotRequired[str],
    'quantity': NotRequired[int],
}, total=False)

ModelMtggoldfishBreakdownCard = TypedDict('ModelMtggoldfishBreakdownCard', {
    'average_copies': NotRequired[float],
    'card': NotRequired[ModelMtggoldfishCardRef],
    'deck_share_pct': NotRequired[float],
    'section': NotRequired[str],
}, total=False)

MtggoldfishArchetypeResponse = ModelMtggoldfishArchetypeResponseDoc
MtggoldfishArchetypeParams = TypedDict('MtggoldfishArchetypeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'archetype': Required[str],
}, total=False)

MtggoldfishAutocompleteResponse = ModelMtggoldfishAutocompleteResponseDoc
MtggoldfishAutocompleteParams = TypedDict('MtggoldfishAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

MtggoldfishCardResponse = ModelMtggoldfishCardResponseDoc
MtggoldfishCardParams = TypedDict('MtggoldfishCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

MtggoldfishCardDecksResponse = ModelMtggoldfishCardDecksResponseDoc
MtggoldfishCardDecksParams = TypedDict('MtggoldfishCardDecksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'card_id': Required[str],
    'formats': NotRequired[str],
}, total=False)

MtggoldfishDeckResponse = ModelMtggoldfishDeckResponseDoc
MtggoldfishDeckParams = TypedDict('MtggoldfishDeckParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'type': NotRequired[Literal['paper', 'online', 'arena']],
}, total=False)

MtggoldfishDeckSearchResponse = ModelMtggoldfishDeckSearchResponseDoc
MtggoldfishDeckSearchParams = TypedDict('MtggoldfishDeckSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl', 'arena_singleton', 'gladiator', 'artisan_historic', 'cascade', 'oathbreaker', 'canadian_highlander', 'old_school', 'no_banned_list_modern', 'frontier', 'tiny_leaders', 'limited', 'block', 'free_form']],
    'types': NotRequired[str],
    'player': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'card': NotRequired[str],
    'card_quantity': NotRequired[int],
    'card_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'card2': NotRequired[str],
    'card2_quantity': NotRequired[int],
    'card2_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishFiltersResponse = ModelMtggoldfishFiltersResponseDoc
MtggoldfishFiltersParams = TypedDict('MtggoldfishFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MtggoldfishMetagameResponse = ModelMtggoldfishMetagameResponseDoc
MtggoldfishMetagameParams = TypedDict('MtggoldfishMetagameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishMoversResponse = ModelMtggoldfishMoversResponseDoc
MtggoldfishMoversParams = TypedDict('MtggoldfishMoversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['paper', 'online']],
    'scope': NotRequired[str],
    'direction': NotRequired[Literal['winners', 'losers']],
    'period': NotRequired[Literal['dod', 'wow']],
}, total=False)

MtggoldfishPriceHistoryResponse = ModelMtggoldfishPriceHistoryResponseDoc
MtggoldfishPriceHistoryParams = TypedDict('MtggoldfishPriceHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'kind': NotRequired[Literal['card', 'set']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceIndexResponse = ModelMtggoldfishPriceIndexResponseDoc
MtggoldfishPriceIndexParams = TypedDict('MtggoldfishPriceIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'index': Required[Literal['WOE_EOE', 'pioneer', 'modern', 'legacy', 'vintage', 'PAUPER', 'RESERVED_LIST']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceListResponse = ModelMtggoldfishPriceListResponseDoc
MtggoldfishPriceListParams = TypedDict('MtggoldfishPriceListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list': Required[Literal['standard', 'pioneer', 'modern_one', 'modern_two', 'legacy_one', 'legacy_two', 'special', 'boosters']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishSearchResponse = ModelMtggoldfishSearchResponseDoc
MtggoldfishSearchParams = TypedDict('MtggoldfishSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'mode': NotRequired[Literal['cards', 'printings', 'decks', 'tournaments']],
    'sort_by': NotRequired[Literal['name', 'set', 'rarity']],
    'sort_direction': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishSetResponse = ModelMtggoldfishSetResponseDoc
MtggoldfishSetParams = TypedDict('MtggoldfishSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set': Required[str],
    'subset': NotRequired[str],
}, total=False)

MtggoldfishSetsResponse = ModelMtggoldfishSetsResponseDoc
MtggoldfishSetsParams = TypedDict('MtggoldfishSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MtggoldfishStaplesResponse = ModelMtggoldfishStaplesResponseDoc
MtggoldfishStaplesParams = TypedDict('MtggoldfishStaplesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander']],
    'category': NotRequired[Literal['all', 'creatures', 'spells', 'lands']],
}, total=False)

MtggoldfishTournamentResponse = ModelMtggoldfishTournamentResponseDoc
MtggoldfishTournamentParams = TypedDict('MtggoldfishTournamentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MtggoldfishTournamentsResponse = ModelMtggoldfishTournamentsResponseDoc
MtggoldfishTournamentsParams = TypedDict('MtggoldfishTournamentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern']],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

class MtggoldfishGroup:
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeStreamParams]) -> BinaryIO: ...
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeTextResponseParams]) -> str: ...
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeDefaultParams]) -> MtggoldfishArchetypeResponse: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteDefaultParams]) -> MtggoldfishAutocompleteResponse: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardDefaultParams]) -> MtggoldfishCardResponse: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksStreamParams]) -> BinaryIO: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksTextResponseParams]) -> str: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksDefaultParams]) -> MtggoldfishCardDecksResponse: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckStreamParams]) -> BinaryIO: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckTextResponseParams]) -> str: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckDefaultParams]) -> MtggoldfishDeckResponse: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchStreamParams]) -> BinaryIO: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchTextResponseParams]) -> str: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchDefaultParams]) -> MtggoldfishDeckSearchResponse: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersDefaultParams]) -> MtggoldfishFiltersResponse: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameStreamParams]) -> BinaryIO: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameTextResponseParams]) -> str: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameDefaultParams]) -> MtggoldfishMetagameResponse: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversStreamParams]) -> BinaryIO: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversTextResponseParams]) -> str: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversDefaultParams]) -> MtggoldfishMoversResponse: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryDefaultParams]) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexTextResponseParams]) -> str: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexDefaultParams]) -> MtggoldfishPriceIndexResponse: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListStreamParams]) -> BinaryIO: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListTextResponseParams]) -> str: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListDefaultParams]) -> MtggoldfishPriceListResponse: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchDefaultParams]) -> MtggoldfishSearchResponse: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetDefaultParams]) -> MtggoldfishSetResponse: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsDefaultParams]) -> MtggoldfishSetsResponse: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesStreamParams]) -> BinaryIO: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesTextResponseParams]) -> str: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesDefaultParams]) -> MtggoldfishStaplesResponse: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentDefaultParams]) -> MtggoldfishTournamentResponse: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsDefaultParams]) -> MtggoldfishTournamentsResponse: ...

OperationId = Literal[
    'mtggoldfish-archetype',
    'mtggoldfish-autocomplete',
    'mtggoldfish-card',
    'mtggoldfish-card-decks',
    'mtggoldfish-deck',
    'mtggoldfish-deck-search',
    'mtggoldfish-filters',
    'mtggoldfish-metagame',
    'mtggoldfish-movers',
    'mtggoldfish-price-history',
    'mtggoldfish-price-index',
    'mtggoldfish-price-list',
    'mtggoldfish-search',
    'mtggoldfish-set',
    'mtggoldfish-sets',
    'mtggoldfish-staples',
    'mtggoldfish-tournament',
    'mtggoldfish-tournaments',
]

class CrawloraClient:
    mtggoldfish: MtggoldfishGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-archetype'],
        params: MtggoldfishArchetypeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishArchetypeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-autocomplete'],
        params: MtggoldfishAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-card'],
        params: MtggoldfishCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-card-decks'],
        params: MtggoldfishCardDecksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishCardDecksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-deck'],
        params: MtggoldfishDeckParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishDeckResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-deck-search'],
        params: MtggoldfishDeckSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishDeckSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-filters'],
        params: MtggoldfishFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-metagame'],
        params: MtggoldfishMetagameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishMetagameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-movers'],
        params: MtggoldfishMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishMoversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-price-history'],
        params: MtggoldfishPriceHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-price-index'],
        params: MtggoldfishPriceIndexParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-price-list'],
        params: MtggoldfishPriceListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-search'],
        params: MtggoldfishSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-set'],
        params: MtggoldfishSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-sets'],
        params: MtggoldfishSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-staples'],
        params: MtggoldfishStaplesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishStaplesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-tournament'],
        params: MtggoldfishTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishTournamentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mtggoldfish-tournaments'],
        params: MtggoldfishTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishTournamentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-archetype'],
        params: MtggoldfishArchetypeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishArchetypeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-autocomplete'],
        params: MtggoldfishAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-card'],
        params: MtggoldfishCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-card-decks'],
        params: MtggoldfishCardDecksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishCardDecksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-deck'],
        params: MtggoldfishDeckParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishDeckResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-deck-search'],
        params: MtggoldfishDeckSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishDeckSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-filters'],
        params: MtggoldfishFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-metagame'],
        params: MtggoldfishMetagameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishMetagameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-movers'],
        params: MtggoldfishMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishMoversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-price-history'],
        params: MtggoldfishPriceHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-price-index'],
        params: MtggoldfishPriceIndexParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-price-list'],
        params: MtggoldfishPriceListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishPriceListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-search'],
        params: MtggoldfishSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-set'],
        params: MtggoldfishSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-sets'],
        params: MtggoldfishSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-staples'],
        params: MtggoldfishStaplesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishStaplesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-tournament'],
        params: MtggoldfishTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishTournamentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mtggoldfish-tournaments'],
        params: MtggoldfishTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MtggoldfishTournamentsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MTGGoldfishClient(CrawloraClient):
    def __enter__(self) -> MTGGoldfishClient: ...
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeStreamParams]) -> BinaryIO: ...
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeTextResponseParams]) -> str: ...
    @overload
    def archetype(self, **params: Unpack[MtggoldfishArchetypeDefaultParams]) -> MtggoldfishArchetypeResponse: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteDefaultParams]) -> MtggoldfishAutocompleteResponse: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[MtggoldfishCardDefaultParams]) -> MtggoldfishCardResponse: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksStreamParams]) -> BinaryIO: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksTextResponseParams]) -> str: ...
    @overload
    def card_decks(self, **params: Unpack[MtggoldfishCardDecksDefaultParams]) -> MtggoldfishCardDecksResponse: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckStreamParams]) -> BinaryIO: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckTextResponseParams]) -> str: ...
    @overload
    def deck(self, **params: Unpack[MtggoldfishDeckDefaultParams]) -> MtggoldfishDeckResponse: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchStreamParams]) -> BinaryIO: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchTextResponseParams]) -> str: ...
    @overload
    def deck_search(self, **params: Unpack[MtggoldfishDeckSearchDefaultParams]) -> MtggoldfishDeckSearchResponse: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[MtggoldfishFiltersDefaultParams]) -> MtggoldfishFiltersResponse: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameStreamParams]) -> BinaryIO: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameTextResponseParams]) -> str: ...
    @overload
    def metagame(self, **params: Unpack[MtggoldfishMetagameDefaultParams]) -> MtggoldfishMetagameResponse: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversStreamParams]) -> BinaryIO: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversTextResponseParams]) -> str: ...
    @overload
    def movers(self, **params: Unpack[MtggoldfishMoversDefaultParams]) -> MtggoldfishMoversResponse: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[MtggoldfishPriceHistoryDefaultParams]) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexTextResponseParams]) -> str: ...
    @overload
    def price_index(self, **params: Unpack[MtggoldfishPriceIndexDefaultParams]) -> MtggoldfishPriceIndexResponse: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListStreamParams]) -> BinaryIO: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListTextResponseParams]) -> str: ...
    @overload
    def price_list(self, **params: Unpack[MtggoldfishPriceListDefaultParams]) -> MtggoldfishPriceListResponse: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MtggoldfishSearchDefaultParams]) -> MtggoldfishSearchResponse: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[MtggoldfishSetDefaultParams]) -> MtggoldfishSetResponse: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[MtggoldfishSetsDefaultParams]) -> MtggoldfishSetsResponse: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesStreamParams]) -> BinaryIO: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesTextResponseParams]) -> str: ...
    @overload
    def staples(self, **params: Unpack[MtggoldfishStaplesDefaultParams]) -> MtggoldfishStaplesResponse: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[MtggoldfishTournamentDefaultParams]) -> MtggoldfishTournamentResponse: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[MtggoldfishTournamentsDefaultParams]) -> MtggoldfishTournamentsResponse: ...

class AsyncMTGGoldfishClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMTGGoldfishClient: ...
    mtggoldfish: _AsyncMtggoldfishGroup
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeStreamParams]) -> BinaryIO: ...
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeTextResponseParams]) -> str: ...
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeDefaultParams]) -> MtggoldfishArchetypeResponse: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteDefaultParams]) -> MtggoldfishAutocompleteResponse: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardDefaultParams]) -> MtggoldfishCardResponse: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksStreamParams]) -> BinaryIO: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksTextResponseParams]) -> str: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksDefaultParams]) -> MtggoldfishCardDecksResponse: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckStreamParams]) -> BinaryIO: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckTextResponseParams]) -> str: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckDefaultParams]) -> MtggoldfishDeckResponse: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchTextResponseParams]) -> str: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchDefaultParams]) -> MtggoldfishDeckSearchResponse: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersDefaultParams]) -> MtggoldfishFiltersResponse: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameStreamParams]) -> BinaryIO: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameTextResponseParams]) -> str: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameDefaultParams]) -> MtggoldfishMetagameResponse: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversTextResponseParams]) -> str: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversDefaultParams]) -> MtggoldfishMoversResponse: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryDefaultParams]) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexTextResponseParams]) -> str: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexDefaultParams]) -> MtggoldfishPriceIndexResponse: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListStreamParams]) -> BinaryIO: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListTextResponseParams]) -> str: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListDefaultParams]) -> MtggoldfishPriceListResponse: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchDefaultParams]) -> MtggoldfishSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetDefaultParams]) -> MtggoldfishSetResponse: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsDefaultParams]) -> MtggoldfishSetsResponse: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesStreamParams]) -> BinaryIO: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesTextResponseParams]) -> str: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesDefaultParams]) -> MtggoldfishStaplesResponse: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentDefaultParams]) -> MtggoldfishTournamentResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsDefaultParams]) -> MtggoldfishTournamentsResponse: ...

class _AsyncMtggoldfishGroup:
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeStreamParams]) -> BinaryIO: ...
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeTextResponseParams]) -> str: ...
    @overload
    async def archetype(self, **params: Unpack[MtggoldfishArchetypeDefaultParams]) -> MtggoldfishArchetypeResponse: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[MtggoldfishAutocompleteDefaultParams]) -> MtggoldfishAutocompleteResponse: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[MtggoldfishCardDefaultParams]) -> MtggoldfishCardResponse: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksStreamParams]) -> BinaryIO: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksTextResponseParams]) -> str: ...
    @overload
    async def card_decks(self, **params: Unpack[MtggoldfishCardDecksDefaultParams]) -> MtggoldfishCardDecksResponse: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckStreamParams]) -> BinaryIO: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckTextResponseParams]) -> str: ...
    @overload
    async def deck(self, **params: Unpack[MtggoldfishDeckDefaultParams]) -> MtggoldfishDeckResponse: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchTextResponseParams]) -> str: ...
    @overload
    async def deck_search(self, **params: Unpack[MtggoldfishDeckSearchDefaultParams]) -> MtggoldfishDeckSearchResponse: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[MtggoldfishFiltersDefaultParams]) -> MtggoldfishFiltersResponse: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameStreamParams]) -> BinaryIO: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameTextResponseParams]) -> str: ...
    @overload
    async def metagame(self, **params: Unpack[MtggoldfishMetagameDefaultParams]) -> MtggoldfishMetagameResponse: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversTextResponseParams]) -> str: ...
    @overload
    async def movers(self, **params: Unpack[MtggoldfishMoversDefaultParams]) -> MtggoldfishMoversResponse: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[MtggoldfishPriceHistoryDefaultParams]) -> MtggoldfishPriceHistoryResponse: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexTextResponseParams]) -> str: ...
    @overload
    async def price_index(self, **params: Unpack[MtggoldfishPriceIndexDefaultParams]) -> MtggoldfishPriceIndexResponse: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListStreamParams]) -> BinaryIO: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListTextResponseParams]) -> str: ...
    @overload
    async def price_list(self, **params: Unpack[MtggoldfishPriceListDefaultParams]) -> MtggoldfishPriceListResponse: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MtggoldfishSearchDefaultParams]) -> MtggoldfishSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[MtggoldfishSetDefaultParams]) -> MtggoldfishSetResponse: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[MtggoldfishSetsDefaultParams]) -> MtggoldfishSetsResponse: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesStreamParams]) -> BinaryIO: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesTextResponseParams]) -> str: ...
    @overload
    async def staples(self, **params: Unpack[MtggoldfishStaplesDefaultParams]) -> MtggoldfishStaplesResponse: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[MtggoldfishTournamentDefaultParams]) -> MtggoldfishTournamentResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[MtggoldfishTournamentsDefaultParams]) -> MtggoldfishTournamentsResponse: ...

MtggoldfishArchetypeDefaultParams = TypedDict('MtggoldfishArchetypeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'archetype': Required[str],
}, total=False)

MtggoldfishArchetypeTextResponseParams = TypedDict('MtggoldfishArchetypeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'archetype': Required[str],
}, total=False)

MtggoldfishArchetypeStreamParams = TypedDict('MtggoldfishArchetypeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'archetype': Required[str],
}, total=False)

MtggoldfishAutocompleteDefaultParams = TypedDict('MtggoldfishAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

MtggoldfishAutocompleteTextResponseParams = TypedDict('MtggoldfishAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

MtggoldfishAutocompleteStreamParams = TypedDict('MtggoldfishAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

MtggoldfishCardDefaultParams = TypedDict('MtggoldfishCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

MtggoldfishCardTextResponseParams = TypedDict('MtggoldfishCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

MtggoldfishCardStreamParams = TypedDict('MtggoldfishCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

MtggoldfishCardDecksDefaultParams = TypedDict('MtggoldfishCardDecksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'card_id': Required[str],
    'formats': NotRequired[str],
}, total=False)

MtggoldfishCardDecksTextResponseParams = TypedDict('MtggoldfishCardDecksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'card_id': Required[str],
    'formats': NotRequired[str],
}, total=False)

MtggoldfishCardDecksStreamParams = TypedDict('MtggoldfishCardDecksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'card_id': Required[str],
    'formats': NotRequired[str],
}, total=False)

MtggoldfishDeckDefaultParams = TypedDict('MtggoldfishDeckDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'type': NotRequired[Literal['paper', 'online', 'arena']],
}, total=False)

MtggoldfishDeckTextResponseParams = TypedDict('MtggoldfishDeckTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'type': NotRequired[Literal['paper', 'online', 'arena']],
}, total=False)

MtggoldfishDeckStreamParams = TypedDict('MtggoldfishDeckStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'type': NotRequired[Literal['paper', 'online', 'arena']],
}, total=False)

MtggoldfishDeckSearchDefaultParams = TypedDict('MtggoldfishDeckSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl', 'arena_singleton', 'gladiator', 'artisan_historic', 'cascade', 'oathbreaker', 'canadian_highlander', 'old_school', 'no_banned_list_modern', 'frontier', 'tiny_leaders', 'limited', 'block', 'free_form']],
    'types': NotRequired[str],
    'player': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'card': NotRequired[str],
    'card_quantity': NotRequired[int],
    'card_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'card2': NotRequired[str],
    'card2_quantity': NotRequired[int],
    'card2_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishDeckSearchTextResponseParams = TypedDict('MtggoldfishDeckSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl', 'arena_singleton', 'gladiator', 'artisan_historic', 'cascade', 'oathbreaker', 'canadian_highlander', 'old_school', 'no_banned_list_modern', 'frontier', 'tiny_leaders', 'limited', 'block', 'free_form']],
    'types': NotRequired[str],
    'player': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'card': NotRequired[str],
    'card_quantity': NotRequired[int],
    'card_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'card2': NotRequired[str],
    'card2_quantity': NotRequired[int],
    'card2_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishDeckSearchStreamParams = TypedDict('MtggoldfishDeckSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl', 'arena_singleton', 'gladiator', 'artisan_historic', 'cascade', 'oathbreaker', 'canadian_highlander', 'old_school', 'no_banned_list_modern', 'frontier', 'tiny_leaders', 'limited', 'block', 'free_form']],
    'types': NotRequired[str],
    'player': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'card': NotRequired[str],
    'card_quantity': NotRequired[int],
    'card_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'card2': NotRequired[str],
    'card2_quantity': NotRequired[int],
    'card2_board': NotRequired[Literal['maindeck', 'sideboard', 'commander']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishFiltersDefaultParams = TypedDict('MtggoldfishFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MtggoldfishFiltersTextResponseParams = TypedDict('MtggoldfishFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MtggoldfishFiltersStreamParams = TypedDict('MtggoldfishFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MtggoldfishMetagameDefaultParams = TypedDict('MtggoldfishMetagameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishMetagameTextResponseParams = TypedDict('MtggoldfishMetagameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishMetagameStreamParams = TypedDict('MtggoldfishMetagameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander', 'commander', 'brawl']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishMoversDefaultParams = TypedDict('MtggoldfishMoversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['paper', 'online']],
    'scope': NotRequired[str],
    'direction': NotRequired[Literal['winners', 'losers']],
    'period': NotRequired[Literal['dod', 'wow']],
}, total=False)

MtggoldfishMoversTextResponseParams = TypedDict('MtggoldfishMoversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['paper', 'online']],
    'scope': NotRequired[str],
    'direction': NotRequired[Literal['winners', 'losers']],
    'period': NotRequired[Literal['dod', 'wow']],
}, total=False)

MtggoldfishMoversStreamParams = TypedDict('MtggoldfishMoversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['paper', 'online']],
    'scope': NotRequired[str],
    'direction': NotRequired[Literal['winners', 'losers']],
    'period': NotRequired[Literal['dod', 'wow']],
}, total=False)

MtggoldfishPriceHistoryDefaultParams = TypedDict('MtggoldfishPriceHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'kind': NotRequired[Literal['card', 'set']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceHistoryTextResponseParams = TypedDict('MtggoldfishPriceHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'kind': NotRequired[Literal['card', 'set']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceHistoryStreamParams = TypedDict('MtggoldfishPriceHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'kind': NotRequired[Literal['card', 'set']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceIndexDefaultParams = TypedDict('MtggoldfishPriceIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'index': Required[Literal['WOE_EOE', 'pioneer', 'modern', 'legacy', 'vintage', 'PAUPER', 'RESERVED_LIST']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceIndexTextResponseParams = TypedDict('MtggoldfishPriceIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'index': Required[Literal['WOE_EOE', 'pioneer', 'modern', 'legacy', 'vintage', 'PAUPER', 'RESERVED_LIST']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceIndexStreamParams = TypedDict('MtggoldfishPriceIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'index': Required[Literal['WOE_EOE', 'pioneer', 'modern', 'legacy', 'vintage', 'PAUPER', 'RESERVED_LIST']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceListDefaultParams = TypedDict('MtggoldfishPriceListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list': Required[Literal['standard', 'pioneer', 'modern_one', 'modern_two', 'legacy_one', 'legacy_two', 'special', 'boosters']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceListTextResponseParams = TypedDict('MtggoldfishPriceListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list': Required[Literal['standard', 'pioneer', 'modern_one', 'modern_two', 'legacy_one', 'legacy_two', 'special', 'boosters']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishPriceListStreamParams = TypedDict('MtggoldfishPriceListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list': Required[Literal['standard', 'pioneer', 'modern_one', 'modern_two', 'legacy_one', 'legacy_two', 'special', 'boosters']],
    'type': NotRequired[Literal['paper', 'online']],
}, total=False)

MtggoldfishSearchDefaultParams = TypedDict('MtggoldfishSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'mode': NotRequired[Literal['cards', 'printings', 'decks', 'tournaments']],
    'sort_by': NotRequired[Literal['name', 'set', 'rarity']],
    'sort_direction': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishSearchTextResponseParams = TypedDict('MtggoldfishSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'mode': NotRequired[Literal['cards', 'printings', 'decks', 'tournaments']],
    'sort_by': NotRequired[Literal['name', 'set', 'rarity']],
    'sort_direction': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishSearchStreamParams = TypedDict('MtggoldfishSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'mode': NotRequired[Literal['cards', 'printings', 'decks', 'tournaments']],
    'sort_by': NotRequired[Literal['name', 'set', 'rarity']],
    'sort_direction': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
}, total=False)

MtggoldfishSetDefaultParams = TypedDict('MtggoldfishSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set': Required[str],
    'subset': NotRequired[str],
}, total=False)

MtggoldfishSetTextResponseParams = TypedDict('MtggoldfishSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set': Required[str],
    'subset': NotRequired[str],
}, total=False)

MtggoldfishSetStreamParams = TypedDict('MtggoldfishSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set': Required[str],
    'subset': NotRequired[str],
}, total=False)

MtggoldfishSetsDefaultParams = TypedDict('MtggoldfishSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MtggoldfishSetsTextResponseParams = TypedDict('MtggoldfishSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MtggoldfishSetsStreamParams = TypedDict('MtggoldfishSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MtggoldfishStaplesDefaultParams = TypedDict('MtggoldfishStaplesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander']],
    'category': NotRequired[Literal['all', 'creatures', 'spells', 'lands']],
}, total=False)

MtggoldfishStaplesTextResponseParams = TypedDict('MtggoldfishStaplesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander']],
    'category': NotRequired[Literal['all', 'creatures', 'spells', 'lands']],
}, total=False)

MtggoldfishStaplesStreamParams = TypedDict('MtggoldfishStaplesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'format': Required[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern', 'duel_commander']],
    'category': NotRequired[Literal['all', 'creatures', 'spells', 'lands']],
}, total=False)

MtggoldfishTournamentDefaultParams = TypedDict('MtggoldfishTournamentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MtggoldfishTournamentTextResponseParams = TypedDict('MtggoldfishTournamentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MtggoldfishTournamentStreamParams = TypedDict('MtggoldfishTournamentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MtggoldfishTournamentsDefaultParams = TypedDict('MtggoldfishTournamentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern']],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

MtggoldfishTournamentsTextResponseParams = TypedDict('MtggoldfishTournamentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern']],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

MtggoldfishTournamentsStreamParams = TypedDict('MtggoldfishTournamentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': NotRequired[str],
    'format': NotRequired[Literal['standard', 'modern', 'pioneer', 'historic', 'explorer', 'timeless', 'alchemy', 'pauper', 'legacy', 'vintage', 'penny_dreadful', 'premodern']],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'page': NotRequired[int],
}, total=False)
