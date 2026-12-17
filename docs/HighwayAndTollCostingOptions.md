# HighwayAndTollCostingOptions

Preferences for highways, toll roads, and toll booths.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**toll_booth_cost** | **int** | The estimated cost (in seconds) when a toll booth is encountered. | [optional] [default to 15]
**toll_booth_penalty** | **int** | A penalty (in seconds) applied to the route cost when a toll booth is encountered. This penalty can be used to reduce the likelihood of suggesting a route with toll booths unless absolutely necessary. | [optional] [default to 0]
**use_highways** | **float** | A measure of willingness to take highways. Values near 0 attempt to avoid highways, and values near 1 will favour them. Note that as some routes may be impossible without highways, 0 does not guarantee avoidance of them. | [optional] [default to 0.5]
**use_tolls** | **float** | A measure of willingness to take toll roads. Values near 0 attempt to avoid tolls, and values near 1 will favour them. Note that as some routes may be impossible without tolls, 0 does not guarantee avoidance of them. | [optional] [default to 0.5]

## Example

```python
from stadiamaps.models.highway_and_toll_costing_options import HighwayAndTollCostingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of HighwayAndTollCostingOptions from a JSON string
highway_and_toll_costing_options_instance = HighwayAndTollCostingOptions.from_json(json)
# print the JSON string representation of the object
print(HighwayAndTollCostingOptions.to_json())

# convert the object into a dict
highway_and_toll_costing_options_dict = highway_and_toll_costing_options_instance.to_dict()
# create an instance of HighwayAndTollCostingOptions from a dict
highway_and_toll_costing_options_from_dict = HighwayAndTollCostingOptions.from_dict(highway_and_toll_costing_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


