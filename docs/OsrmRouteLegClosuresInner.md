# OsrmRouteLegClosuresInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**geometry_index_start** | **int** |  | 
**geometry_index_end** | **int** |  | 

## Example

```python
from stadiamaps.models.osrm_route_leg_closures_inner import OsrmRouteLegClosuresInner

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmRouteLegClosuresInner from a JSON string
osrm_route_leg_closures_inner_instance = OsrmRouteLegClosuresInner.from_json(json)
# print the JSON string representation of the object
print(OsrmRouteLegClosuresInner.to_json())

# convert the object into a dict
osrm_route_leg_closures_inner_dict = osrm_route_leg_closures_inner_instance.to_dict()
# create an instance of OsrmRouteLegClosuresInner from a dict
osrm_route_leg_closures_inner_from_dict = OsrmRouteLegClosuresInner.from_dict(osrm_route_leg_closures_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


