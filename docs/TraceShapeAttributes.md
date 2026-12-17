# TraceShapeAttributes

Attributes for individual segments or ranges of the matched shape. The segments are consecutive coordinate pairs in the decoded shape array. The first entry represents shape[0] to shape[1], the second entry represents shape[1] to shape[2] and so on.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time** | **List[float]** | Segment travel times in seconds. | [optional] 
**length** | **List[float]** | Segment lengths in kilometers. | [optional] 
**speed** | **List[float]** | Segment speeds in kilometers per hour. | [optional] 
**speed_limit** | **List[int]** | Segment speed limits in kilometers per hour. | [optional] 
**congestion** | **List[int]** | Segment congestion levels, available for requests using live traffic. | [optional] 
**closure** | [**List[TraceShapeAttributesClosureInner]**](TraceShapeAttributesClosureInner.md) | Ranges of closed segments, available for requests using live traffic. | [optional] 

## Example

```python
from stadiamaps.models.trace_shape_attributes import TraceShapeAttributes

# TODO update the JSON string below
json = "{}"
# create an instance of TraceShapeAttributes from a JSON string
trace_shape_attributes_instance = TraceShapeAttributes.from_json(json)
# print the JSON string representation of the object
print(TraceShapeAttributes.to_json())

# convert the object into a dict
trace_shape_attributes_dict = trace_shape_attributes_instance.to_dict()
# create an instance of TraceShapeAttributes from a dict
trace_shape_attributes_from_dict = TraceShapeAttributes.from_dict(trace_shape_attributes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


