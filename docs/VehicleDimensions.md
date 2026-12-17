# VehicleDimensions

Vehicle measurements used to check road access restrictions.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**height** | **float** | Vehicle height in meters. | [optional] 
**width** | **float** | Vehicle width in meters. | [optional] 
**length** | **float** | Vehicle length in meters. | [optional] 
**weight** | **float** | Vehicle weight in metric tons. | [optional] 

## Example

```python
from stadiamaps.models.vehicle_dimensions import VehicleDimensions

# TODO update the JSON string below
json = "{}"
# create an instance of VehicleDimensions from a JSON string
vehicle_dimensions_instance = VehicleDimensions.from_json(json)
# print the JSON string representation of the object
print(VehicleDimensions.to_json())

# convert the object into a dict
vehicle_dimensions_dict = vehicle_dimensions_instance.to_dict()
# create an instance of VehicleDimensions from a dict
vehicle_dimensions_from_dict = VehicleDimensions.from_dict(vehicle_dimensions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


