# OsrmMapMatchResponseAllOfMatchings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**distance** | **float** | The distance traveled by the route, in meters. | 
**duration** | **float** | The estimated travel time, in number of seconds. | 
**geometry** | **str** | An encoded polyline (https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Note that the polyline is encoded with 6 digits of precision rather than the default 5! | 
**weight** | **float** | The total cost of the route computed by the routing engine. | [optional] 
**weight_name** | **str** | The routing profile (costing) used for the route. | [optional] 
**voice_locale** | [**RoutingLanguages**](RoutingLanguages.md) |  | [optional] [default to RoutingLanguages.EN_MINUS_US]
**linear_references** | **List[str]** | Base64-encoded OpenLR location references, one per graph edge in traversal order. This is only included for requests with &#x60;linear_references&#x60; set to &#x60;true&#x60;. | [optional] 
**legs** | [**List[OsrmRouteLeg]**](OsrmRouteLeg.md) |  | 
**confidence** | **float** | The confidence field in the OSRM response format. | 

## Example

```python
from stadiamaps.models.osrm_map_match_response_all_of_matchings import OsrmMapMatchResponseAllOfMatchings

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmMapMatchResponseAllOfMatchings from a JSON string
osrm_map_match_response_all_of_matchings_instance = OsrmMapMatchResponseAllOfMatchings.from_json(json)
# print the JSON string representation of the object
print(OsrmMapMatchResponseAllOfMatchings.to_json())

# convert the object into a dict
osrm_map_match_response_all_of_matchings_dict = osrm_map_match_response_all_of_matchings_instance.to_dict()
# create an instance of OsrmMapMatchResponseAllOfMatchings from a dict
osrm_map_match_response_all_of_matchings_from_dict = OsrmMapMatchResponseAllOfMatchings.from_dict(osrm_map_match_response_all_of_matchings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


