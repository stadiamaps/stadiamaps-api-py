# TruckCostingOptions

Costing options for truck routing.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**maneuver_penalty** | **int** | A penalty (in seconds) applied when transitioning between roads (determined by name). | [optional] [default to 5]
**gate_cost** | **int** | The estimated cost (in seconds) when a gate is encountered. | [optional] [default to 15]
**gate_penalty** | **int** | A penalty (in seconds) applied to the route cost when a gate is encountered. This penalty can be used to reduce the likelihood of suggesting a route with gates unless absolutely necessary. | [optional] [default to 300]
**country_crossing_cost** | **int** | The estimated cost (in seconds) when encountering an international border. | [optional] [default to 600]
**country_crossing_penalty** | **int** | A penalty applied to transitions to international border crossings. This penalty can be used to reduce the likelihood of suggesting a route with border crossings unless absolutely necessary. | [optional] [default to 0]
**service_penalty** | **int** | A penalty applied to transitions to service roads. This penalty can be used to reduce the likelihood of suggesting a route with service roads unless absolutely necessary. The default penalty is 15 for cars, busses, motor scooters, and motorcycles; and zero for others. | [optional] 
**service_factor** | **float** | A factor that multiplies the cost when service roads are encountered. The default is 1.2 for cars and busses, and 1 for trucks, motor scooters, and motorcycles. | [optional] [default to 1]
**destination_only_penalty** | **float** | A penalty in seconds for entering a road marked for destination access only. | [optional] 
**use_living_streets** | **float** | A measure of willingness to take living streets. Values near 0 attempt to avoid them, and values near 1 will favour them. Note that as some routes may be impossible without living streets, 0 does not guarantee avoidance of them. The default value is 0 for trucks; 0.1 for other motor vehicles; 0.5 for bicycles; and 0.6 for pedestrians. | [optional] 
**use_ferry** | **float** | A measure of willingness to take ferries. Values near 0 attempt to avoid ferries, and values near 1 will favour them. Note that as some routes may be impossible without ferries, 0 does not guarantee avoidance of them. | [optional] [default to 0.5]
**ignore_restrictions** | **bool** | If set to true, ignores any restrictions (eg: turn and conditional restrictions). Useful for matching GPS traces to the road network regardless of restrictions. | [optional] 
**ignore_non_vehicular_restrictions** | **bool** | If set to true, ignores most restrictions (eg: turn and conditional restrictions), but still respects restrictions that impact vehicle safety such as weight and size. | [optional] 
**ignore_oneways** | **bool** | If set to true, ignores directional restrictions on roads. Useful for matching GPS traces to the road network regardless of restrictions. | [optional] 
**ignore_construction** | **bool** | Allows routing across roads that are marked as under construction. | [optional] [default to False]
**private_access_penalty** | **float** | A penalty (in seconds) for accessing private roads. | [optional] [default to 450]
**alley_penalty** | **float** | A penalty (in seconds) for using alleys. | [optional] 
**rail_ferry_cost** | **int** | The estimated cost (in seconds) when a rail ferry is encountered. Applies to auto, bus, taxi, and truck costing. | [optional] [default to 300]
**use_rail_ferry** | **float** | A measure of willingness to take rail ferries. Values near 0 attempt to avoid rail ferries, and values near 1 will favor them. Note that as some routes may be impossible without rail ferries, 0 does not guarantee avoidance of them. Applies to auto, bus, taxi, and truck costing. | [optional] [default to 0.4]
**ignore_access** | **bool** | If set to true, ignores access restrictions for the route. | [optional] [default to False]
**ferry_cost** | **int** | The estimated cost (in seconds) when a ferry is encountered. | [optional] [default to 300]
**exclude_cash_only_tolls** | **bool** | If true, avoids routes with cash-only tolls. | [optional] [default to False]
**use_tracks** | **float** | A measure of willingness to take track roads. Values near 0 attempt to avoid them, and values near 1 will favour them. Note that as some routes may be impossible without track roads, 0 does not guarantee avoidance of them. The default value is 0 for automobiles, busses, and trucks; and 0.5 for all other costing modes. | [optional] 
**speed_penalty_factor** | **float** | Penalty factor for edges whose speed exceeds the vehicle&#39;s top speed. | [optional] [default to 0.05]
**shortest** | **bool** | If true changes the cost metric to be quasi-shortest (pure distance-based) costing. This will disable ALL other costing factors. | [optional] [default to False]
**ignore_closures** | **bool** | If true, ignores all known closures. This option cannot be set if &#x60;location.search_filter.exclude_closures&#x60; is also specified. | [optional] [default to False]
**use_distance** | **float** | A measure of preference for time vs. distance. Values near 0 (default) optimize for time, while values near 1 optimize for shortest distance. | [optional] [default to 0]
**closure_factor** | **float** | A factor that penalizes the cost of traversing closed edges. The value is a multiplier on the cost of a closed edge; higher values make closed edges less likely to be used. | [optional] [default to 9]
**height** | **float** |  | [optional] [default to 4.11]
**width** | **float** |  | [optional] [default to 2.6]
**length** | **float** |  | [optional] [default to 21.64]
**weight** | **float** |  | [optional] [default to 21.77]
**toll_booth_cost** | **int** | The estimated cost (in seconds) when a toll booth is encountered. | [optional] [default to 15]
**toll_booth_penalty** | **int** | A penalty (in seconds) applied to the route cost when a toll booth is encountered. This penalty can be used to reduce the likelihood of suggesting a route with toll booths unless absolutely necessary. | [optional] [default to 0]
**use_highways** | **float** | A measure of willingness to take highways. Values near 0 attempt to avoid highways, and values near 1 will favour them. Note that as some routes may be impossible without highways, 0 does not guarantee avoidance of them. | [optional] [default to 0.5]
**use_tolls** | **float** | A measure of willingness to take toll roads. Values near 0 attempt to avoid tolls, and values near 1 will favour them. Note that as some routes may be impossible without tolls, 0 does not guarantee avoidance of them. | [optional] [default to 0.5]
**top_speed** | **int** | The top speed (in kph) that the vehicle is capable of travelling. | [optional] [default to 120]
**exclude_unpaved** | **bool** | Indicates whether or not the path may include unpaved roads. If true, the route is allowed to start and end with unpaved roads, but is not allowed to have them in the middle of the route path. Otherwise they are allowed. | [optional] [default to False]
**axle_load** | **float** | The axle load of the truck (in tonnes). | [optional] [default to 9.07]
**hazmat** | **bool** | Whether or not the truck is carrying hazardous materials. | [optional] [default to False]
**axle_count** | **int** | The number of axles on the truck. | [optional] [default to 5]
**low_class_penalty** | **float** | A penalty (in seconds) for using residential or service roads. | [optional] [default to 15]
**low_class_factor** | **float** | Cost multiplier for residential and service roads. | [optional] [default to 1.5]
**use_truck_route** | **float** | A measure of preference for using designated truck routes. Values near 0 (default) have no preference, while values near 1 strongly prefer truck routes. | [optional] [default to 0]
**hgv_no_access_penalty** | **float** | A penalty (in seconds) applied to roads which do not allow HGVs. This adds a penalty rather than outright blocking, allowing the router to still use these roads if no better alternative exists. The default penalty is sufficiently high. | [optional] 

## Example

```python
from stadiamaps.models.truck_costing_options import TruckCostingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of TruckCostingOptions from a JSON string
truck_costing_options_instance = TruckCostingOptions.from_json(json)
# print the JSON string representation of the object
print(TruckCostingOptions.to_json())

# convert the object into a dict
truck_costing_options_dict = truck_costing_options_instance.to_dict()
# create an instance of TruckCostingOptions from a dict
truck_costing_options_from_dict = TruckCostingOptions.from_dict(truck_costing_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


