# LocateAccessRestriction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**golf_cart** | **bool** |  | [optional] 
**wheelchair** | **bool** |  | [optional] 
**taxi** | **bool** |  | [optional] 
**hov** | **bool** |  | [optional] 
**truck** | **bool** |  | [optional] 
**emergency** | **bool** |  | [optional] 
**pedestrian** | **bool** |  | [optional] 
**car** | **bool** |  | [optional] 
**bus** | **bool** |  | [optional] 
**bicycle** | **bool** |  | [optional] 
**motorcycle** | **bool** |  | [optional] 
**moped** | **bool** |  | [optional] 
**type** | **str** |  | 
**except_destination** | **bool** | Whether access to a destination on this edge is exempt. | 
**value** | [**LocateAccessRestrictionAllOfValue**](LocateAccessRestrictionAllOfValue.md) |  | 

## Example

```python
from stadiamaps.models.locate_access_restriction import LocateAccessRestriction

# TODO update the JSON string below
json = "{}"
# create an instance of LocateAccessRestriction from a JSON string
locate_access_restriction_instance = LocateAccessRestriction.from_json(json)
# print the JSON string representation of the object
print(LocateAccessRestriction.to_json())

# convert the object into a dict
locate_access_restriction_dict = locate_access_restriction_instance.to_dict()
# create an instance of LocateAccessRestriction from a dict
locate_access_restriction_from_dict = LocateAccessRestriction.from_dict(locate_access_restriction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


