# OsrmLane


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**indications** | **List[str]** | Directions indicated for this lane, as strings. A single lane can have multiple indications, such as &#x60;[\&quot;straight\&quot;, \&quot;left\&quot;]&#x60;. | 
**active** | **bool** | True if this lane is recommended for the current maneuver. | 
**valid** | **bool** | True if this lane can be used for the current maneuver. Every active lane is valid, and other valid lanes are usable alternatives. | 
**valid_indication** | **str** | The single direction to follow from this lane for the current maneuver, such as &#x60;left&#x60;. Present for valid lanes, including active ones. | [optional] 

## Example

```python
from stadiamaps.models.osrm_lane import OsrmLane

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmLane from a JSON string
osrm_lane_instance = OsrmLane.from_json(json)
# print the JSON string representation of the object
print(OsrmLane.to_json())

# convert the object into a dict
osrm_lane_dict = osrm_lane_instance.to_dict()
# create an instance of OsrmLane from a dict
osrm_lane_from_dict = OsrmLane.from_dict(osrm_lane_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


