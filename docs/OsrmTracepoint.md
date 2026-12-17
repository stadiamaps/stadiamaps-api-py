# OsrmTracepoint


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
from stadiamaps.models.osrm_tracepoint import OsrmTracepoint

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmTracepoint from a JSON string
osrm_tracepoint_instance = OsrmTracepoint.from_json(json)
# print the JSON string representation of the object
print(OsrmTracepoint.to_json())

# convert the object into a dict
osrm_tracepoint_dict = osrm_tracepoint_instance.to_dict()
# create an instance of OsrmTracepoint from a dict
osrm_tracepoint_from_dict = OsrmTracepoint.from_dict(osrm_tracepoint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


