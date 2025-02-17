Sets up the arguments input for an **imageSampler** node. 

## Inputs

### sample_coords

Array of (x,y) coordinates to sample color at. Where (0,0) is bottom left, and (1,1) is top right of the image.

## Settings

### filename

Path to the image file to sample. Includes QT supported formats, png, jpg, tif, etc... exr is not supported unfortunately.

### srgb_to_linear

Transform image from sRGB to Linear color space

### precise

Sample pixel color as 8 bit integer or more precisely as float at a minor performance cost. This option offers no advantage for 8bit images and should always be off.

### wrap_coords

Sample coords outside 0-1 space will return a color value (0,0,0,0). This option wraps outside values into 0-1 space for situations such as a tiling texture.

## Optimize

### evaluate

Enable or disable evaluation of the downstream **imageSampler** DG node

### cache_coords

Cache the current sample_coords to memory. Enabling this can improve performance with image sequences if the sample_coords don't need to be updated every frame.

### cache_frame

The frame on which to re-write the cached sample_coords.

## Output

### arguments

Arguments array to pass to an **imageSampler** DG node