# OsrmBannerComponent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**directions** | **List[str]** | For a &#x60;lane&#x60; component, the directions indicated for the lane, such as &#x60;[\&quot;straight\&quot;, \&quot;left\&quot;]&#x60;. | [optional] 
**active** | **bool** | For a &#x60;lane&#x60; component, true if this lane is recommended for the upcoming maneuver. | [optional] 
**active_direction** | **str** | For a &#x60;lane&#x60; component, the single direction to follow from this lane for the upcoming maneuver. Present for recommended lanes and usable alternatives. | [optional] 

## Example

```python
from stadiamaps.models.osrm_banner_component import OsrmBannerComponent

# TODO update the JSON string below
json = "{}"
# create an instance of OsrmBannerComponent from a JSON string
osrm_banner_component_instance = OsrmBannerComponent.from_json(json)
# print the JSON string representation of the object
print(OsrmBannerComponent.to_json())

# convert the object into a dict
osrm_banner_component_dict = osrm_banner_component_instance.to_dict()
# create an instance of OsrmBannerComponent from a dict
osrm_banner_component_from_dict = OsrmBannerComponent.from_dict(osrm_banner_component_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


