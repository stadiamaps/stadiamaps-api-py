# MatrixResponseWaypoint


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lat** | **float** | The latitude of a point in the shape. | 
**lon** | **float** | The longitude of a point in the shape. | 
**name** | **str** | The name supplied for this location, if present. | [optional] 

## Example

```python
from stadiamaps.models.matrix_response_waypoint import MatrixResponseWaypoint

# TODO update the JSON string below
json = "{}"
# create an instance of MatrixResponseWaypoint from a JSON string
matrix_response_waypoint_instance = MatrixResponseWaypoint.from_json(json)
# print the JSON string representation of the object
print(MatrixResponseWaypoint.to_json())

# convert the object into a dict
matrix_response_waypoint_dict = matrix_response_waypoint_instance.to_dict()
# create an instance of MatrixResponseWaypoint from a dict
matrix_response_waypoint_from_dict = MatrixResponseWaypoint.from_dict(matrix_response_waypoint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


