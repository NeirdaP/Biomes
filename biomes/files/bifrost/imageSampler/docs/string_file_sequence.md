Takes a base string and substitute's # with the frame input for reading/writing file sequences

## Inputs

### filename

The base filename/path. The number of # should match the padding on the target seqeunce

* file.0.ext,  file.1.ext... file.10.ext, the base filename would be file.#.ext

* file.000.ext,  file.001.ext... file.010.ext, the base filename would be file.###.ext

### frame

The frame number to substitute in the string.

## Outputs

### sequence_filename

The resulting filename in the sequence