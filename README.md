# Hawk | Finding the link that lost packets

[P4 switch and C receiver excerpts](code/) | [Original two-switch plot](results.png)

**Project summary by Philip Akekudaga**

When a switch sprays traffic across multiple paths, an end host can see missing packets without knowing which link dropped them. The Hawk experiment tested whether a receiving switch could account for those drops and whether a per-interval decision could identify the faulty link.

## Two-switch hardware experiment

Two hosts sent traffic over two physical 100 Gb/s links between Intel Tofino-1 switches. Switch A stamped packets and injected a known loss on one directed link at a time. Switch B reconstructed the directed link and computed missing packets from its own registers.

![Each point compares the number of drops recorded by switch A with the number recovered by switch B in the same faulted interval. The counts agree for all 140 intervals across the two physical links.](results.png)

This is the experiment’s original Python/Matplotlib figure. Each marker is one faulted interval. Blue circles and orange squares identify the two physical links. The dotted diagonal marks equal counts. The plotting code applies a small, seeded horizontal offset to separate overlapping observations. The underlying counts agree in all 140 faulted intervals.

| Configured loss | Runs | Switch A drops | Switch B recovered | Intervals naming the correct link alone |
| ---: | ---: | ---: | ---: | ---: |
| 0.5% | 2 | 3,000 | 3,000 | 40/40 |
| 0.1% | 3 | 900 | 900 | 60/60 |
| 0.05% | 1 | 160 | 160 | 20/20 |
| 0.01% | 1 | 40 | 40 | 0/20 |

Across seven fault configurations, the receiving switch accounted for all 4,100 drops. The experimental harness reported a link when a sublink lost at least three packets and at least half the armed drop count, rounded down. At 0.01% loss, it measured two drops in each affected interval and issued no report in those 20 intervals. A separate fault-free control issued no reports in 30 intervals.

## Reproducing the results

The [measurements](measurements/) are the eight original JSON run records. [analyze_results.py](analyze_results.py) compares the per-interval observations with the [CSV summary](hardware_results.csv). Run it with Python 3 from this directory.

```sh
python analyze_results.py
```

[render_figure.py](render_figure.py) recreates the original figure’s axes, data selection, symbols, and seeded offsets from the same hardware records. With Matplotlib and NumPy installed, run the following to write a separate image. Fonts and rendering can vary across systems. The checked-in [original PNG](results.png) was exported with Matplotlib 3.7.5 at 400 dpi.

```sh
python render_figure.py reproduced.png
```
