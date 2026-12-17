# RouteManeuverLanesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**directions** | **int** | Directions indicated for this lane, encoded as a bit mask. For each nonzero value in the table, test &#x60;(directions &amp; value) !&#x3D; 0&#x60; to see whether that direction is present. For example, &#x60;66&#x60; combines straight (&#x60;2&#x60;) and right (&#x60;64&#x60;).  | Value | Direction | | ---: | --- | | 0 | No direction bits set | | 1 | Explicitly marked with no turn indication | | 2 | Straight | | 4 | Sharp left | | 8 | Left | | 16 | Slight left | | 32 | Slight right | | 64 | Right | | 128 | Sharp right | | 256 | U-turn | | 512 | Merge left | | 1024 | Merge right | | 
**active** | **int** | A single value from the &#x60;directions&#x60; table for the current maneuver. Its presence marks this lane as recommended. For example, &#x60;active: 64&#x60; recommends this lane for a right turn. | [optional] 
**valid** | **int** | A single value from the &#x60;directions&#x60; table for the current maneuver. Its presence marks this lane as a usable alternative to a recommended lane. For example, &#x60;valid: 64&#x60; identifies another lane usable for the right turn. | [optional] 

## Example

```python
from stadiamaps.models.route_maneuver_lanes_inner import RouteManeuverLanesInner

# TODO update the JSON string below
json = "{}"
# create an instance of RouteManeuverLanesInner from a JSON string
route_maneuver_lanes_inner_instance = RouteManeuverLanesInner.from_json(json)
# print the JSON string representation of the object
print(RouteManeuverLanesInner.to_json())

# convert the object into a dict
route_maneuver_lanes_inner_dict = route_maneuver_lanes_inner_instance.to_dict()
# create an instance of RouteManeuverLanesInner from a dict
route_maneuver_lanes_inner_from_dict = RouteManeuverLanesInner.from_dict(route_maneuver_lanes_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


