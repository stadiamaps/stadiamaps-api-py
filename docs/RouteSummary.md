# RouteSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time** | **float** | The estimated travel time, in seconds | 
**length** | **float** | The estimated travel distance, in &#x60;units&#x60; (km or mi) | 
**min_lat** | **float** | The minimum latitude of the bounding box containing the route. | 
**max_lat** | **float** | The maximum latitude of the bounding box containing the route. | 
**min_lon** | **float** | The minimum longitude of the bounding box containing the route. | 
**max_lon** | **float** | The maximum longitude of the bounding box containing the route. | 
**cost** | **float** | The routing cost computed for the route or leg. | 
**has_time_restrictions** | **bool** | Whether the route or leg includes a time restriction. | 
**has_toll** | **bool** | Whether the route or leg includes a toll road. | 
**has_highway** | **bool** | Whether the route or leg includes a highway. | 
**has_ferry** | **bool** | Whether the route or leg includes a ferry. | 
**admins** | [**List[AdminRegion]**](AdminRegion.md) | Administrative regions visited along the leg, when &#x60;admin_crossings&#x60; is requested. | [optional] 
**admin_crossings** | [**List[RouteSummaryAdminCrossingsInner]**](RouteSummaryAdminCrossingsInner.md) | Administrative boundaries crossed along the leg, included when requested and the leg has multiple regions. | [optional] 
**level_changes** | **List[List[object]]** | Pairs of a shape index and a floor level, included when the leg has level-change data. | [optional] 

## Example

```python
from stadiamaps.models.route_summary import RouteSummary

# TODO update the JSON string below
json = "{}"
# create an instance of RouteSummary from a JSON string
route_summary_instance = RouteSummary.from_json(json)
# print the JSON string representation of the object
print(RouteSummary.to_json())

# convert the object into a dict
route_summary_dict = route_summary_instance.to_dict()
# create an instance of RouteSummary from a dict
route_summary_from_dict = RouteSummary.from_dict(route_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


