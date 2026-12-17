# OsrmMapMatchResponseAllOfTracepoints


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**location** | **List[float]** | A (longitude, latitude) coordinate pair. | 
**distance** | **float** | The distance of the snapped point from the original location. | 
**hint** | **str** |  | [optional] 
**alternatives_count** | **int** |  | 
**matchings_index** | **int** | Index into the matchings array. | 
**waypoint_index** | **int** | Index of a leg boundary in the matching. Points within a leg have a null value. | 

## Example

```python
from stadiamaps.models.osrm_map_match_response_all_of_tracepoints import OsrmMapMatchResponseAllOfTracepoints

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmMapMatchResponseAllOfTracepoints from a JSON string
osrm_map_match_response_all_of_tracepoints_instance = OsrmMapMatchResponseAllOfTracepoints.from_json(json)
# print the JSON string representation of the object
print(OsrmMapMatchResponseAllOfTracepoints.to_json())

# convert the object into a dict
osrm_map_match_response_all_of_tracepoints_dict = osrm_map_match_response_all_of_tracepoints_instance.to_dict()
# create an instance of OsrmMapMatchResponseAllOfTracepoints from a dict
osrm_map_match_response_all_of_tracepoints_from_dict = OsrmMapMatchResponseAllOfTracepoints.from_dict(osrm_map_match_response_all_of_tracepoints_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


