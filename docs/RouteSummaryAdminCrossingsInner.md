# RouteSummaryAdminCrossingsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_admin_index** | **int** | Index of the region being left in this leg&#39;s &#x60;admins&#x60; array. | 
**to_admin_index** | **int** | Index of the region being entered in this leg&#39;s &#x60;admins&#x60; array. | 
**begin_shape_index** | **int** |  | 
**end_shape_index** | **int** |  | 

## Example

```python
from stadiamaps.models.route_summary_admin_crossings_inner import RouteSummaryAdminCrossingsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RouteSummaryAdminCrossingsInner from a JSON string
route_summary_admin_crossings_inner_instance = RouteSummaryAdminCrossingsInner.from_json(json)
# print the JSON string representation of the object
print(RouteSummaryAdminCrossingsInner.to_json())

# convert the object into a dict
route_summary_admin_crossings_inner_dict = route_summary_admin_crossings_inner_instance.to_dict()
# create an instance of RouteSummaryAdminCrossingsInner from a dict
route_summary_admin_crossings_inner_from_dict = RouteSummaryAdminCrossingsInner.from_dict(route_summary_admin_crossings_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


