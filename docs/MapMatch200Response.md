# MapMatch200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | An identifier to disambiguate requests (echoed by the server). | [optional] 
**trip** | [**RouteTrip**](RouteTrip.md) |  | 
**alternates** | [**List[RouteResponseAlternatesInner]**](RouteResponseAlternatesInner.md) |  | [optional] 
**code** | **str** |  | 
**message** | **str** |  | [optional] 
**data_version** | **str** |  | [optional] 
**warnings** | [**List[Warning]**](Warning.md) |  | [optional] 
**tracepoints** | [**List[OsrmMapMatchResponseAllOfTracepoints]**](OsrmMapMatchResponseAllOfTracepoints.md) | Snapped input points in order, with null values for unmatched points. | 
**matchings** | [**List[OsrmMapMatchResponseAllOfMatchings]**](OsrmMapMatchResponseAllOfMatchings.md) |  | 

## Example

```python
from stadiamaps.models.map_match200_response import MapMatch200Response

# TODO update the JSON string below
json = "{}"
# create an instance of MapMatch200Response from a JSON string
map_match200_response_instance = MapMatch200Response.from_json(json)
# print the JSON string representation of the object
print(MapMatch200Response.to_json())

# convert the object into a dict
map_match200_response_dict = map_match200_response_instance.to_dict()
# create an instance of MapMatch200Response from a dict
map_match200_response_from_dict = MapMatch200Response.from_dict(map_match200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


