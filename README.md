# Hawk | Finding the link that lost packets

**Project summary by Philip Akekudaga**

When packets from the same flow take different paths, a receiver can see that some are missing without knowing which link dropped them. I’m studying how much evidence programmable switches need before they can identify a particular link.

## What I measured

I built hop-level counters and a controller to compare loss on links carrying similar traffic. The hardware test used two Intel Tofino-1 switches and a known loss rate on one link. That gave me two checks: did the counters account for the missing packets, and did the controller identify the right link in each measurement interval?

| Injected loss | What the switches measured | What the controller reported |
| --- | --- | --- |
| **0.05%** (1 packet in 2,000) | Accounted for all 160 dropped packets | Identified the faulty link in every affected interval |
| **0.01%** (1 packet in 10,000) | Accounted for all 40 dropped packets | No interval had enough evidence to identify the link |

## What the result means

At the lower rate, the loss was visible in the counters across the experiment. The controller had to decide which link to name using the evidence within each interval. In this test, that evidence was too sparse for it to name a link. These measurements describe a controlled two-switch test with one known fault. They leave open how much observation time a larger fabric would need when several links are suspect.

## Code and figure

![Two-switch measurements of loss accounting and correct link identification](results.png)

The two panels use different denominators. The left counts dropped packets over the test. The right counts measurement intervals in which the controller identified the correct link alone. At 0.01% loss, all 40 drops were accounted for, yet none of the 20 intervals produced a link identification.

[Python analysis](analyze_results.py) · [Hardware measurements](hardware_results.csv)

The script reads the included aggregate measurements, prints the results and redraws the figure. From this directory, with Python 3 and Matplotlib installed, run:

```sh
python analyze_results.py
```
