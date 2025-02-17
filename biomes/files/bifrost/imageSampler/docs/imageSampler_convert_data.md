Converts the data from **imageSampler** node to an array of color values corresponding to the input sample_coords array.

## Inputs

### sampleData

sampleData output from an **imageSampler** node. The data type is a Maya doubleArray which can be passed into Bifrost via an object port.

### sampleData

Multiply RGB values with the alpha channel. For non-premultiplied images.

## Outputs

Color data formatted as either RGBA or RGB and A separate.