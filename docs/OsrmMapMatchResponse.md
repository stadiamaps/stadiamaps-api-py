# OsrmMapMatchResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | 
**message** | **str** |  | [optional] 
**data_version** | **str** |  | [optional] 
**warnings** | [**List[Warning]**](Warning.md) |  | [optional] 
**tracepoints** | [**List[OsrmMapMatchResponseAllOfTracepoints]**](OsrmMapMatchResponseAllOfTracepoints.md) | Snapped input points in order, with null values for unmatched points. | 
**matchings** | [**List[OsrmMapMatchResponseAllOfMatchings]**](OsrmMapMatchResponseAllOfMatchings.md) |  | 

## Example

```python
from stadiamaps.models.osrm_map_match_response import OsrmMapMatchResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmMapMatchResponse from a JSON string
osrm_map_match_response_instance = OsrmMapMatchResponse.from_json(json)
# print the JSON string representation of the object
print(OsrmMapMatchResponse.to_json())

# convert the object into a dict
osrm_map_match_response_dict = osrm_map_match_response_instance.to_dict()
# create an instance of OsrmMapMatchResponse from a dict
osrm_map_match_response_from_dict = OsrmMapMatchResponse.from_dict(osrm_map_match_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


