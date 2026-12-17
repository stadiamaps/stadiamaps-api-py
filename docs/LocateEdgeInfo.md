# LocateEdgeInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mean_elevation** | **float** | The mean elevation, in meters, relative to sea level. | [optional] 
**shape** | **str** | An encoded polyline (https://developers.google.com/maps/documentation/utilities/polylinealgorithm). Note that the polyline is always encoded with 6 digits of precision, whereas most implementations default to 5. | 
**names** | **List[str]** | A list of names that the edge goes by. | [optional] 
**bike_network** | [**BikeNetwork**](BikeNetwork.md) |  | [optional] 
**way_id** | **int** | The OSM way ID associated with this edge. | 
**speed_limit** | [**SpeedLimit**](SpeedLimit.md) | The base speed limit in kilometers per hour. A value of &#x60;0&#x60; means the limit is unknown, and &#x60;\&quot;unlimited\&quot;&#x60; means there is no posted limit. See &#x60;conditional_speed_limits&#x60; for limits that apply during specific times. | [optional] 
**osm_node_ids** | **List[int]** | The OpenStreetMap node identifiers associated with the edge&#39;s geometry, when available. | [optional] 
**levels** | [**List[LocateEdgeInfoLevelsInner]**](LocateEdgeInfoLevelsInner.md) | Individual floor levels or inclusive ranges of levels associated with the edge. | [optional] 
**conditional_speed_limits** | **Dict[str, int]** | Speed limits that apply during specific times. Each key is a schedule in the road&#39;s local time. A schedule can include a date range, days of the week, and a 24-hour time range. When no schedule matches, use the base &#x60;speed_limit&#x60;. This field is omitted when no conditional limits are available.  For example, &#x60;\&quot;Jun-Aug Su,Sa 08:00-20:00\&quot;: 70&#x60; means 70 km/h on weekends from 08:00 to 20:00 during June through August. A time range such as &#x60;19:00-06:00&#x60; runs overnight.  These schedules come from OpenStreetMap&#39;s [&#x60;maxspeed:conditional&#x60; tag](https://wiki.openstreetmap.org/wiki/Key:maxspeed:conditional) and use a subset of the [&#x60;opening_hours&#x60; syntax](https://wiki.openstreetmap.org/wiki/Key:opening_hours/specification). | [optional] 

## Example

```python
from stadiamaps.models.locate_edge_info import LocateEdgeInfo

# TODO update the JSON string below
json = "{}"
# create an instance of LocateEdgeInfo from a JSON string
locate_edge_info_instance = LocateEdgeInfo.from_json(json)
# print the JSON string representation of the object
print(LocateEdgeInfo.to_json())

# convert the object into a dict
locate_edge_info_dict = locate_edge_info_instance.to_dict()
# create an instance of LocateEdgeInfo from a dict
locate_edge_info_from_dict = LocateEdgeInfo.from_dict(locate_edge_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


