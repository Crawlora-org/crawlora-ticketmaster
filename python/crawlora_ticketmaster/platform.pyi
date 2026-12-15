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

ModelTicketmasterEventsResponseDoc = TypedDict('ModelTicketmasterEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterEventsResponse = TypedDict('ModelTicketmasterEventsResponse', {
    'count': NotRequired[int],
    'entity_id': NotRequired[str],
    'events': NotRequired[list[ModelTicketmasterEventSummary]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTicketmasterEventSummary = TypedDict('ModelTicketmasterEventSummary', {
    'attractions': NotRequired[list[ModelTicketmasterAttractionRef]],
    'cancelled': NotRequired[bool],
    'discovery_id': NotRequired[str],
    'event_change_status': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'limited_availability': NotRequired[bool],
    'onsale_time': NotRequired[str],
    'postponed': NotRequired[bool],
    'presales': NotRequired[list[ModelTicketmasterPresale]],
    'rescheduled': NotRequired[bool],
    'seatmap_url': NotRequired[str],
    'sold_out': NotRequired[bool],
    'start_time': NotRequired[str],
    'tba': NotRequired[bool],
    'ticketing_status': NotRequired[str],
    'time_zone': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelTicketmasterVenueRef],
    'virtual': NotRequired[bool],
}, total=False)

ModelTicketmasterVenueRef = TypedDict('ModelTicketmasterVenueRef', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'discovery_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterPresale = TypedDict('ModelTicketmasterPresale', {
    'end_time': NotRequired[str],
    'name': NotRequired[str],
    'start_time': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionRef = TypedDict('ModelTicketmasterAttractionRef', {
    'discovery_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterVenueEnhancedDetailsResponseDoc = TypedDict('ModelTicketmasterVenueEnhancedDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterVenueEnhancedDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterVenueEnhancedDetailsResponse = TypedDict('ModelTicketmasterVenueEnhancedDetailsResponse', {
    'fetched_at': NotRequired[str],
    'header_image_url': NotRequired[str],
    'related_links': NotRequired[list[ModelTicketmasterVenueRelatedLink]],
    'source_url': NotRequired[str],
    'venue_id': NotRequired[str],
}, total=False)

ModelTicketmasterVenueRelatedLink = TypedDict('ModelTicketmasterVenueRelatedLink', {
    'image_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterVenueResponseDoc = TypedDict('ModelTicketmasterVenueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterVenueResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterVenueResponse = TypedDict('ModelTicketmasterVenueResponse', {
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'venue': NotRequired[ModelTicketmasterVenue],
}, total=False)

ModelTicketmasterVenue = TypedDict('ModelTicketmasterVenue', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'city_categories': NotRequired[list[ModelTicketmasterVenueCityCategory]],
    'country': NotRequired[str],
    'discovery_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'info': NotRequired[list[ModelTicketmasterVenueInfoBlock]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'postal_code': NotRequired[str],
    'seat_maps': NotRequired[list[ModelTicketmasterVenueSeatMap]],
    'state': NotRequired[str],
    'time_zone': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterVenueSeatMap = TypedDict('ModelTicketmasterVenueSeatMap', {
    'image_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTicketmasterVenueInfoBlock = TypedDict('ModelTicketmasterVenueInfoBlock', {
    'name': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelTicketmasterVenueCityCategory = TypedDict('ModelTicketmasterVenueCityCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterTrendingAttractionsResponseDoc = TypedDict('ModelTicketmasterTrendingAttractionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterTrendingAttractionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterTrendingAttractionsResponse = TypedDict('ModelTicketmasterTrendingAttractionsResponse', {
    'attractions': NotRequired[list[ModelTicketmasterTrendingAttraction]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelTicketmasterTrendingAttraction = TypedDict('ModelTicketmasterTrendingAttraction', {
    'discovery_id': NotRequired[str],
    'genre': NotRequired[str],
    'genre_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'images': NotRequired[list[ModelTicketmasterTrendingAttractionImage]],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'segment': NotRequired[str],
    'segment_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterTrendingAttractionImage = TypedDict('ModelTicketmasterTrendingAttractionImage', {
    'ratio': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterSuggestionsResponseDoc = TypedDict('ModelTicketmasterSuggestionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterSuggestionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterSuggestionsResponse = TypedDict('ModelTicketmasterSuggestionsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelTicketmasterSuggestion]],
}, total=False)

ModelTicketmasterSuggestion = TypedDict('ModelTicketmasterSuggestion', {
    'category': NotRequired[str],
    'event_count': NotRequired[int],
    'image_url': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterEventResponseDoc = TypedDict('ModelTicketmasterEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterEventResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterEventResponse = TypedDict('ModelTicketmasterEventResponse', {
    'event': NotRequired[ModelTicketmasterEventDetail],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelTicketmasterEventDetail = TypedDict('ModelTicketmasterEventDetail', {
    'attractions': NotRequired[list[ModelTicketmasterAttractionRef]],
    'cancelled': NotRequired[bool],
    'classification': NotRequired[ModelTicketmasterClassification],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'discovery_id': NotRequired[str],
    'event_change_status': NotRequired[str],
    'event_type': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'limited_availability': NotRequired[bool],
    'onsale_time': NotRequired[str],
    'postponed': NotRequired[bool],
    'presales': NotRequired[list[ModelTicketmasterPresale]],
    'product_type': NotRequired[str],
    'rescheduled': NotRequired[bool],
    'seatmap_url': NotRequired[str],
    'sold_out': NotRequired[bool],
    'start_time': NotRequired[str],
    'tba': NotRequired[bool],
    'ticketing_status': NotRequired[str],
    'time_zone': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelTicketmasterVenueRef],
    'virtual': NotRequired[bool],
}, total=False)

ModelTicketmasterClassification = TypedDict('ModelTicketmasterClassification', {
    'genre': NotRequired[str],
    'segment': NotRequired[str],
    'sub_genre': NotRequired[str],
    'sub_type': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelTicketmasterCitiesResponseDoc = TypedDict('ModelTicketmasterCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterDiscoverCitiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterDiscoverCitiesResponse = TypedDict('ModelTicketmasterDiscoverCitiesResponse', {
    'cities': NotRequired[list[ModelTicketmasterDiscoverCity]],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTicketmasterDiscoverCity = TypedDict('ModelTicketmasterDiscoverCity', {
    'country': NotRequired[str],
    'image_url': NotRequired[str],
    'locale': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterCategoriesResponseDoc = TypedDict('ModelTicketmasterCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterDiscoverCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterDiscoverCategoriesResponse = TypedDict('ModelTicketmasterDiscoverCategoriesResponse', {
    'categories': NotRequired[list[ModelTicketmasterDiscoverCategory]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'section': NotRequired[str],
    'source_urls': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelTicketmasterDiscoverCategory = TypedDict('ModelTicketmasterDiscoverCategory', {
    'id': NotRequired[str],
    'major': NotRequired[bool],
    'name': NotRequired[str],
    'section': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionReviewsResponseDoc = TypedDict('ModelTicketmasterAttractionReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterAttractionReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionReviewsResponse = TypedDict('ModelTicketmasterAttractionReviewsResponse', {
    'ai_review_summary': NotRequired[str],
    'attraction_id': NotRequired[str],
    'average_rating': NotRequired[float],
    'best_rating': NotRequired[float],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'reviews': NotRequired[list[ModelTicketmasterReview]],
    'source_url': NotRequired[str],
    'time_zone': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTicketmasterReview = TypedDict('ModelTicketmasterReview', {
    'city': NotRequired[str],
    'date_created': NotRequired[str],
    'nick_name': NotRequired[str],
    'rating': NotRequired[int],
    'review': NotRequired[str],
    'title': NotRequired[str],
    'venue': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionRelatedResponseDoc = TypedDict('ModelTicketmasterAttractionRelatedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterAttractionRelatedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionRelatedResponse = TypedDict('ModelTicketmasterAttractionRelatedResponse', {
    'attraction_id': NotRequired[str],
    'attractions': NotRequired[list[ModelTicketmasterAttractionRef]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionResponseDoc = TypedDict('ModelTicketmasterAttractionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTicketmasterAttractionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTicketmasterAttractionResponse = TypedDict('ModelTicketmasterAttractionResponse', {
    'attraction': NotRequired[ModelTicketmasterAttraction],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelTicketmasterAttraction = TypedDict('ModelTicketmasterAttraction', {
    'classification': NotRequired[ModelTicketmasterClassification],
    'discovery_id': NotRequired[str],
    'has_artist_video': NotRequired[bool],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'setlist_source_url': NotRequired[str],
    'setlists': NotRequired[list[ModelTicketmasterSetlist]],
    'synopsis': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTicketmasterSetlist = TypedDict('ModelTicketmasterSetlist', {
    'city_name': NotRequired[str],
    'country_name': NotRequired[str],
    'event_date': NotRequired[str],
    'sets': NotRequired[list[ModelTicketmasterSetlistSet]],
    'tour_name': NotRequired[str],
    'venue_name': NotRequired[str],
}, total=False)

ModelTicketmasterSetlistSet = TypedDict('ModelTicketmasterSetlistSet', {
    'name': NotRequired[str],
    'songs': NotRequired[list[ModelTicketmasterSetlistSong]],
}, total=False)

ModelTicketmasterSetlistSong = TypedDict('ModelTicketmasterSetlistSong', {
    'name': NotRequired[str],
    'original_artist': NotRequired[str],
    'performance_notes': NotRequired[str],
    'pre_recorded': NotRequired[bool],
}, total=False)

TicketmasterAttractionResponse = ModelTicketmasterAttractionResponseDoc
TicketmasterAttractionParams = TypedDict('TicketmasterAttractionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionEventsResponse = ModelTicketmasterEventsResponseDoc
TicketmasterAttractionEventsParams = TypedDict('TicketmasterAttractionEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterAttractionRelatedResponse = ModelTicketmasterAttractionRelatedResponseDoc
TicketmasterAttractionRelatedParams = TypedDict('TicketmasterAttractionRelatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionReviewsResponse = ModelTicketmasterAttractionReviewsResponseDoc
TicketmasterAttractionReviewsParams = TypedDict('TicketmasterAttractionReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoriesResponse = ModelTicketmasterCategoriesResponseDoc
TicketmasterDiscoverCategoriesParams = TypedDict('TicketmasterDiscoverCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': NotRequired[Literal['all', 'concerts', 'sports', 'arts-theater', 'family']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoryEventsResponse = ModelTicketmasterEventsResponseDoc
TicketmasterDiscoverCategoryEventsParams = TypedDict('TicketmasterDiscoverCategoryEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCitiesResponse = ModelTicketmasterCitiesResponseDoc
TicketmasterDiscoverCitiesParams = TypedDict('TicketmasterDiscoverCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCityEventsResponse = ModelTicketmasterEventsResponseDoc
TicketmasterDiscoverCityEventsParams = TypedDict('TicketmasterDiscoverCityEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterEventResponse = ModelTicketmasterEventResponseDoc
TicketmasterEventParams = TypedDict('TicketmasterEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TicketmasterSearchEventsResponse = ModelTicketmasterEventsResponseDoc
TicketmasterSearchEventsParams = TypedDict('TicketmasterSearchEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterSuggestResponse = ModelTicketmasterSuggestionsResponseDoc
TicketmasterSuggestParams = TypedDict('TicketmasterSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

TicketmasterTrendingAttractionsResponse = ModelTicketmasterTrendingAttractionsResponseDoc
TicketmasterTrendingAttractionsParams = TypedDict('TicketmasterTrendingAttractionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TicketmasterVenueResponse = ModelTicketmasterVenueResponseDoc
TicketmasterVenueParams = TypedDict('TicketmasterVenueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEnhancedDetailsResponse = ModelTicketmasterVenueEnhancedDetailsResponseDoc
TicketmasterVenueEnhancedDetailsParams = TypedDict('TicketmasterVenueEnhancedDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEventsResponse = ModelTicketmasterEventsResponseDoc
TicketmasterVenueEventsParams = TypedDict('TicketmasterVenueEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

class TicketmasterGroup:
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionStreamParams]) -> BinaryIO: ...
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionTextResponseParams]) -> str: ...
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionDefaultParams]) -> TicketmasterAttractionResponse: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsTextResponseParams]) -> str: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsDefaultParams]) -> TicketmasterAttractionEventsResponse: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedTextResponseParams]) -> str: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedDefaultParams]) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsTextResponseParams]) -> str: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsDefaultParams]) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesTextResponseParams]) -> str: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesDefaultParams]) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsDefaultParams]) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesTextResponseParams]) -> str: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesDefaultParams]) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsStreamParams]) -> BinaryIO: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsTextResponseParams]) -> str: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsDefaultParams]) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventDefaultParams]) -> TicketmasterEventResponse: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsStreamParams]) -> BinaryIO: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsTextResponseParams]) -> str: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsDefaultParams]) -> TicketmasterSearchEventsResponse: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestDefaultParams]) -> TicketmasterSuggestResponse: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsTextResponseParams]) -> str: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsDefaultParams]) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueDefaultParams]) -> TicketmasterVenueResponse: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsTextResponseParams]) -> str: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsDefaultParams]) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsDefaultParams]) -> TicketmasterVenueEventsResponse: ...

OperationId = Literal[
    'ticketmaster-attraction',
    'ticketmaster-attraction-events',
    'ticketmaster-attraction-related',
    'ticketmaster-attraction-reviews',
    'ticketmaster-discover-categories',
    'ticketmaster-discover-category-events',
    'ticketmaster-discover-cities',
    'ticketmaster-discover-city-events',
    'ticketmaster-event',
    'ticketmaster-search-events',
    'ticketmaster-suggest',
    'ticketmaster-trending-attractions',
    'ticketmaster-venue',
    'ticketmaster-venue-enhanced-details',
    'ticketmaster-venue-events',
]

class CrawloraClient:
    ticketmaster: TicketmasterGroup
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
        operation_id: Literal['ticketmaster-attraction'],
        params: TicketmasterAttractionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-attraction-events'],
        params: TicketmasterAttractionEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-attraction-related'],
        params: TicketmasterAttractionRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-attraction-reviews'],
        params: TicketmasterAttractionReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-discover-categories'],
        params: TicketmasterDiscoverCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-discover-category-events'],
        params: TicketmasterDiscoverCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-discover-cities'],
        params: TicketmasterDiscoverCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-discover-city-events'],
        params: TicketmasterDiscoverCityEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-event'],
        params: TicketmasterEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-search-events'],
        params: TicketmasterSearchEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterSearchEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-suggest'],
        params: TicketmasterSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-trending-attractions'],
        params: TicketmasterTrendingAttractionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-venue'],
        params: TicketmasterVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-venue-enhanced-details'],
        params: TicketmasterVenueEnhancedDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ticketmaster-venue-events'],
        params: TicketmasterVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueEventsResponse: ...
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
        operation_id: Literal['ticketmaster-attraction'],
        params: TicketmasterAttractionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-attraction-events'],
        params: TicketmasterAttractionEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-attraction-related'],
        params: TicketmasterAttractionRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-attraction-reviews'],
        params: TicketmasterAttractionReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-discover-categories'],
        params: TicketmasterDiscoverCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-discover-category-events'],
        params: TicketmasterDiscoverCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-discover-cities'],
        params: TicketmasterDiscoverCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-discover-city-events'],
        params: TicketmasterDiscoverCityEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-event'],
        params: TicketmasterEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-search-events'],
        params: TicketmasterSearchEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterSearchEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-suggest'],
        params: TicketmasterSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-trending-attractions'],
        params: TicketmasterTrendingAttractionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-venue'],
        params: TicketmasterVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-venue-enhanced-details'],
        params: TicketmasterVenueEnhancedDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ticketmaster-venue-events'],
        params: TicketmasterVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TicketmasterVenueEventsResponse: ...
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

class TicketmasterClient(CrawloraClient):
    def __enter__(self) -> TicketmasterClient: ...
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionStreamParams]) -> BinaryIO: ...
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionTextResponseParams]) -> str: ...
    @overload
    def attraction(self, **params: Unpack[TicketmasterAttractionDefaultParams]) -> TicketmasterAttractionResponse: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsTextResponseParams]) -> str: ...
    @overload
    def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsDefaultParams]) -> TicketmasterAttractionEventsResponse: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedTextResponseParams]) -> str: ...
    @overload
    def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedDefaultParams]) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsTextResponseParams]) -> str: ...
    @overload
    def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsDefaultParams]) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesTextResponseParams]) -> str: ...
    @overload
    def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesDefaultParams]) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsDefaultParams]) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesTextResponseParams]) -> str: ...
    @overload
    def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesDefaultParams]) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsStreamParams]) -> BinaryIO: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsTextResponseParams]) -> str: ...
    @overload
    def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsDefaultParams]) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[TicketmasterEventDefaultParams]) -> TicketmasterEventResponse: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsStreamParams]) -> BinaryIO: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsTextResponseParams]) -> str: ...
    @overload
    def search_events(self, **params: Unpack[TicketmasterSearchEventsDefaultParams]) -> TicketmasterSearchEventsResponse: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[TicketmasterSuggestDefaultParams]) -> TicketmasterSuggestResponse: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsTextResponseParams]) -> str: ...
    @overload
    def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsDefaultParams]) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[TicketmasterVenueDefaultParams]) -> TicketmasterVenueResponse: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsTextResponseParams]) -> str: ...
    @overload
    def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsDefaultParams]) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[TicketmasterVenueEventsDefaultParams]) -> TicketmasterVenueEventsResponse: ...

class AsyncTicketmasterClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTicketmasterClient: ...
    ticketmaster: _AsyncTicketmasterGroup
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionTextResponseParams]) -> str: ...
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionDefaultParams]) -> TicketmasterAttractionResponse: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsTextResponseParams]) -> str: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsDefaultParams]) -> TicketmasterAttractionEventsResponse: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedTextResponseParams]) -> str: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedDefaultParams]) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsTextResponseParams]) -> str: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsDefaultParams]) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesTextResponseParams]) -> str: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesDefaultParams]) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsDefaultParams]) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesTextResponseParams]) -> str: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesDefaultParams]) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsTextResponseParams]) -> str: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsDefaultParams]) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventDefaultParams]) -> TicketmasterEventResponse: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsTextResponseParams]) -> str: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsDefaultParams]) -> TicketmasterSearchEventsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestDefaultParams]) -> TicketmasterSuggestResponse: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsTextResponseParams]) -> str: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsDefaultParams]) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueDefaultParams]) -> TicketmasterVenueResponse: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsTextResponseParams]) -> str: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsDefaultParams]) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsDefaultParams]) -> TicketmasterVenueEventsResponse: ...

class _AsyncTicketmasterGroup:
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionTextResponseParams]) -> str: ...
    @overload
    async def attraction(self, **params: Unpack[TicketmasterAttractionDefaultParams]) -> TicketmasterAttractionResponse: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsTextResponseParams]) -> str: ...
    @overload
    async def attraction_events(self, **params: Unpack[TicketmasterAttractionEventsDefaultParams]) -> TicketmasterAttractionEventsResponse: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedTextResponseParams]) -> str: ...
    @overload
    async def attraction_related(self, **params: Unpack[TicketmasterAttractionRelatedDefaultParams]) -> TicketmasterAttractionRelatedResponse: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsTextResponseParams]) -> str: ...
    @overload
    async def attraction_reviews(self, **params: Unpack[TicketmasterAttractionReviewsDefaultParams]) -> TicketmasterAttractionReviewsResponse: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesTextResponseParams]) -> str: ...
    @overload
    async def discover_categories(self, **params: Unpack[TicketmasterDiscoverCategoriesDefaultParams]) -> TicketmasterDiscoverCategoriesResponse: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def discover_category_events(self, **params: Unpack[TicketmasterDiscoverCategoryEventsDefaultParams]) -> TicketmasterDiscoverCategoryEventsResponse: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesTextResponseParams]) -> str: ...
    @overload
    async def discover_cities(self, **params: Unpack[TicketmasterDiscoverCitiesDefaultParams]) -> TicketmasterDiscoverCitiesResponse: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsTextResponseParams]) -> str: ...
    @overload
    async def discover_city_events(self, **params: Unpack[TicketmasterDiscoverCityEventsDefaultParams]) -> TicketmasterDiscoverCityEventsResponse: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[TicketmasterEventDefaultParams]) -> TicketmasterEventResponse: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsTextResponseParams]) -> str: ...
    @overload
    async def search_events(self, **params: Unpack[TicketmasterSearchEventsDefaultParams]) -> TicketmasterSearchEventsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[TicketmasterSuggestDefaultParams]) -> TicketmasterSuggestResponse: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsTextResponseParams]) -> str: ...
    @overload
    async def trending_attractions(self, **params: Unpack[TicketmasterTrendingAttractionsDefaultParams]) -> TicketmasterTrendingAttractionsResponse: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[TicketmasterVenueDefaultParams]) -> TicketmasterVenueResponse: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsTextResponseParams]) -> str: ...
    @overload
    async def venue_enhanced_details(self, **params: Unpack[TicketmasterVenueEnhancedDetailsDefaultParams]) -> TicketmasterVenueEnhancedDetailsResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[TicketmasterVenueEventsDefaultParams]) -> TicketmasterVenueEventsResponse: ...

TicketmasterAttractionDefaultParams = TypedDict('TicketmasterAttractionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionTextResponseParams = TypedDict('TicketmasterAttractionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionStreamParams = TypedDict('TicketmasterAttractionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionEventsDefaultParams = TypedDict('TicketmasterAttractionEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterAttractionEventsTextResponseParams = TypedDict('TicketmasterAttractionEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterAttractionEventsStreamParams = TypedDict('TicketmasterAttractionEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterAttractionRelatedDefaultParams = TypedDict('TicketmasterAttractionRelatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionRelatedTextResponseParams = TypedDict('TicketmasterAttractionRelatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionRelatedStreamParams = TypedDict('TicketmasterAttractionRelatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TicketmasterAttractionReviewsDefaultParams = TypedDict('TicketmasterAttractionReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

TicketmasterAttractionReviewsTextResponseParams = TypedDict('TicketmasterAttractionReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

TicketmasterAttractionReviewsStreamParams = TypedDict('TicketmasterAttractionReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoriesDefaultParams = TypedDict('TicketmasterDiscoverCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': NotRequired[Literal['all', 'concerts', 'sports', 'arts-theater', 'family']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoriesTextResponseParams = TypedDict('TicketmasterDiscoverCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': NotRequired[Literal['all', 'concerts', 'sports', 'arts-theater', 'family']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoriesStreamParams = TypedDict('TicketmasterDiscoverCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': NotRequired[Literal['all', 'concerts', 'sports', 'arts-theater', 'family']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoryEventsDefaultParams = TypedDict('TicketmasterDiscoverCategoryEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoryEventsTextResponseParams = TypedDict('TicketmasterDiscoverCategoryEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCategoryEventsStreamParams = TypedDict('TicketmasterDiscoverCategoryEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCitiesDefaultParams = TypedDict('TicketmasterDiscoverCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCitiesTextResponseParams = TypedDict('TicketmasterDiscoverCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCitiesStreamParams = TypedDict('TicketmasterDiscoverCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCityEventsDefaultParams = TypedDict('TicketmasterDiscoverCityEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCityEventsTextResponseParams = TypedDict('TicketmasterDiscoverCityEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterDiscoverCityEventsStreamParams = TypedDict('TicketmasterDiscoverCityEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

TicketmasterEventDefaultParams = TypedDict('TicketmasterEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TicketmasterEventTextResponseParams = TypedDict('TicketmasterEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TicketmasterEventStreamParams = TypedDict('TicketmasterEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TicketmasterSearchEventsDefaultParams = TypedDict('TicketmasterSearchEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterSearchEventsTextResponseParams = TypedDict('TicketmasterSearchEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterSearchEventsStreamParams = TypedDict('TicketmasterSearchEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterSuggestDefaultParams = TypedDict('TicketmasterSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

TicketmasterSuggestTextResponseParams = TypedDict('TicketmasterSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

TicketmasterSuggestStreamParams = TypedDict('TicketmasterSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

TicketmasterTrendingAttractionsDefaultParams = TypedDict('TicketmasterTrendingAttractionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TicketmasterTrendingAttractionsTextResponseParams = TypedDict('TicketmasterTrendingAttractionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TicketmasterTrendingAttractionsStreamParams = TypedDict('TicketmasterTrendingAttractionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TicketmasterVenueDefaultParams = TypedDict('TicketmasterVenueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueTextResponseParams = TypedDict('TicketmasterVenueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueStreamParams = TypedDict('TicketmasterVenueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEnhancedDetailsDefaultParams = TypedDict('TicketmasterVenueEnhancedDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEnhancedDetailsTextResponseParams = TypedDict('TicketmasterVenueEnhancedDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEnhancedDetailsStreamParams = TypedDict('TicketmasterVenueEnhancedDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TicketmasterVenueEventsDefaultParams = TypedDict('TicketmasterVenueEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterVenueEventsTextResponseParams = TypedDict('TicketmasterVenueEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)

TicketmasterVenueEventsStreamParams = TypedDict('TicketmasterVenueEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
}, total=False)
