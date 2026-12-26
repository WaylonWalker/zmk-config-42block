# Macro15 retained battery-exit diagnostic

`battery_exit.py` rebuilds the historical battery-negative and raw battery-positive feed from the
tracked path datums and native filleted-sweep helper. It verifies the two complete sweeps and
exports the 1 mm straight span centered on world Y −67 mm. The spans are CAD measurement
witnesses. The diagnostic runs from a source export without Git metadata or the 01B archive.

From the repository root, use the pinned [native proof environment](../native-proof-ci/requirements.txt)
with Python 3.12.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python -B cad/v22/swarm-mechanical/battery_exit.py --output /tmp/macro15-battery-exit
```

Use a new or empty output directory. Exit 0 indicates that the source datums, exact CAD measurements,
STEP roundtrips and raw STL checks reproduced. CI can read `battery-exit.json` for the gap results,
service status and artifact hashes. The report records the verified source hashes and runtime versions.

| Model | Center spacing | Minimum gap in crop and full sweeps | Common volume |
| --- | ---: | ---: | ---: |
| Ø0.8 mm source guards | 0.800 mm | 0.000 mm | 0 mm³ |
| Ø0.7 mm nominal jackets | 0.800 mm | 0.100 mm | 0 mm³ |

The world centers at the section are (−11.25, −67, 1.20) and (−10.45, −67, 1.20) mm.
The two STEP exports preserve both solids and have zero bidirectional material delta after reopening.
Each of the four raw meshes has 500 triangles and passes the independent edge and vertex-link audit.
Each wire has its own STL so the touching guards remain separate witnesses.

To evaluate the local gap on the installed pair, use all three flags together.

- `--negative-max-od` and `--positive-max-od` take the measured upper bounds for the two finished jacket diameters in mm.
- `--min-center-spacing` takes the lower bound on restrained center spacing in mm, including positional play and measurement uncertainty.

The report subtracts both maximum radii from the minimum spacing. A residual greater than the
0.000001 mm numerical comparison tolerance yields a positive local budget. The default report records the
budget as unmeasured. The service status stays blocked pending matching case and cover geometry,
installed termination and bend limits, and the full extraction and USB service envelopes.

The earlier [withdrawal replay](../overnight-nrf-withdrawal/README.md) and [fixed-lead diagnostic](../overnight-macro15-lead-service/README.md)
record the historical B− and switched B+ approach failures against the withdrawal keep-out. The
battery-exit witness uses the raw positive feed and B− at the retained battery end.
