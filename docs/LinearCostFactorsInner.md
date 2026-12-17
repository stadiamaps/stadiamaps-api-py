# LinearCostFactorsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**shape** | **str** | An encoded polyline with six digits of precision and at least two coordinates. | 
**factor** | **float** |  | [optional] [default to 1]
**type** | **str** |  | 
**geometry** | [**LinearCostFactorsInnerOneOf1Geometry**](LinearCostFactorsInnerOneOf1Geometry.md) |  | 
**properties** | [**LinearCostFactorsInnerOneOf1Properties**](LinearCostFactorsInnerOneOf1Properties.md) |  | [optional] 

## Example

```python
from stadiamaps.models.linear_cost_factors_inner import LinearCostFactorsInner

# TODO update the JSON string below
json = "{}"
# create an instance of LinearCostFactorsInner from a JSON string
linear_cost_factors_inner_instance = LinearCostFactorsInner.from_json(json)
# print the JSON string representation of the object
print(LinearCostFactorsInner.to_json())

# convert the object into a dict
linear_cost_factors_inner_dict = linear_cost_factors_inner_instance.to_dict()
# create an instance of LinearCostFactorsInner from a dict
linear_cost_factors_inner_from_dict = LinearCostFactorsInner.from_dict(linear_cost_factors_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


