# LocateEdgeBoundingCircle

The circle enclosing the edge geometry.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lat** | **float** | The latitude of a point in the shape. | 
**lon** | **float** | The longitude of a point in the shape. | 
**radius** | **int** | Radius in meters. | 

## Example

```python
from stadiamaps.models.locate_edge_bounding_circle import LocateEdgeBoundingCircle

# TODO update the JSON string below
json = "{}"
# create an instance of LocateEdgeBoundingCircle from a JSON string
locate_edge_bounding_circle_instance = LocateEdgeBoundingCircle.from_json(json)
# print the JSON string representation of the object
print(LocateEdgeBoundingCircle.to_json())

# convert the object into a dict
locate_edge_bounding_circle_dict = locate_edge_bounding_circle_instance.to_dict()
# create an instance of LocateEdgeBoundingCircle from a dict
locate_edge_bounding_circle_from_dict = LocateEdgeBoundingCircle.from_dict(locate_edge_bounding_circle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


