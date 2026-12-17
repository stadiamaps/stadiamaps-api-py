# TraceSpeeds

Edge speeds in the requested distance units per hour.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_flow** | **int** |  | [optional] 
**predicted_flow** | **int** |  | [optional] 
**constrained_flow** | **int** |  | [optional] 
**free_flow** | **int** |  | [optional] 
**no_flow** | **int** |  | [optional] 

## Example

```python
from stadiamaps.models.trace_speeds import TraceSpeeds

# TODO update the JSON string below
json = "{}"
# create an instance of TraceSpeeds from a JSON string
trace_speeds_instance = TraceSpeeds.from_json(json)
# print the JSON string representation of the object
print(TraceSpeeds.to_json())

# convert the object into a dict
trace_speeds_dict = trace_speeds_instance.to_dict()
# create an instance of TraceSpeeds from a dict
trace_speeds_from_dict = TraceSpeeds.from_dict(trace_speeds_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


