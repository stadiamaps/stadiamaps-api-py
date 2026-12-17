# LocateAccessRestrictionAllOfValue

The restriction's limit or access rule. Its meaning depends on the restriction `type`.  | `type` | Meaning of `value` | | --- | --- | | `hazmat` | Boolean. `true` permits vehicles carrying hazardous materials under this rule, and `false` prohibits them. | | `max_height`, `max_width`, `max_length` | Maximum vehicle dimension in meters. | | `max_weight` | Maximum total vehicle weight in metric tons. | | `max_axle_load` | Maximum weight per axle in metric tons. | | `max_axles` | Maximum number of axles, as a whole number. | | `timed_allowed` | An object containing `time_domain`. Access is allowed only during the encoded schedule, subject to other restrictions. | | `timed_denied` | An object containing `time_domain`. Access is prohibited during the encoded schedule. | | `destination_allowed` | An object containing `time_domain`. Access is limited to destination traffic during the encoded schedule. | | `unsupported` | A number with no defined public meaning. |  For example a `type` of `max_height` with a value of `3.8` means a vehicle height limit of 3.8 meters.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time_domain** | **int** | An opaque integer encoding the schedule in local time. | [optional] 

## Example

```python
from stadiamaps.models.locate_access_restriction_all_of_value import LocateAccessRestrictionAllOfValue

# TODO update the JSON string below
json = "{}"
# create an instance of LocateAccessRestrictionAllOfValue from a JSON string
locate_access_restriction_all_of_value_instance = LocateAccessRestrictionAllOfValue.from_json(json)
# print the JSON string representation of the object
print(LocateAccessRestrictionAllOfValue.to_json())

# convert the object into a dict
locate_access_restriction_all_of_value_dict = locate_access_restriction_all_of_value_instance.to_dict()
# create an instance of LocateAccessRestrictionAllOfValue from a dict
locate_access_restriction_all_of_value_from_dict = LocateAccessRestrictionAllOfValue.from_dict(locate_access_restriction_all_of_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


