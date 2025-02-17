# `Four Values to String`
This compund helps putting print strings together.
It offers 4 slots of "Description" and "Value"

## Inputs

### `Description`
Text description for the connected value.
<br><b>IMPORTANT</b>: the description/value pair will not be printed, if both values are empty/disconnected.

### `Value`
Any type of value.
<br>These types are currently supported: all integers, float, double, float3, float4, boolean, string.
<br>All other types will be ignored.
<br>Support for additional types needs to be done in the compounds "any_to_string" and "array_info_string".

### `Float Precision`
Precision when converting floats, doubles, float3 and float4

### `Separator`
Separate all strings with this string.
<br>Use ", " or "\n" or whatever looks good.
<br>Default is "\n" to create a new line for every string.

## Outputs

### `Joined`
String

<br>


## Tutorial

https://youtu.be/i24Bny-Dp28