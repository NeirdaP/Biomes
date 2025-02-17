# `Print Static`
Prints given strings as a strands object.

## Inputs

### `Input Strings`
Strings or arrays of strings. To print numerical value you simply convert them to strings (you should try "value_to_string").
The node will display this text as strands in 3D.
The strings are automatically separated by the string in the attribute "separator", e.g. ", " or "\n" for a new line
When it finds newlines the function shifts the text upwards to make space for new lines.

## Layout

### `Columns`
Number of characters in a line. If the text is longer, it is simply wrapped (no word wrap).

### `Line Space`
Height of a line.

## Font

### `Line Width`
Width of the lines.
Used only when "shape" is set to "ribbon".

### `Line Color`
The color of the text.

### `Shape`
Set to "wire" or "ribbon".
"Ribbon" reacts to "line_thickness".

### `Kerning`
Space between the characters.

### `Font Size`
Overall size of the font.

## Transform


### `Transform`
A matrix for the transformation.


### `Translate`
### `Rotate`
### `Scale`
Additional transform if there's no matrix avalable


### `Separator`
Separate all incoming strings with this string.
Use ", " or "\n" or whatever looks good.

<br>


## Tutorial

https://youtu.be/i24Bny-Dp28
<br><br>


