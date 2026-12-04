# Hawk | Finding the link that lost packets

When packets from the same flow take different paths, a receiver can see that some are missing without knowing which link dropped them. I’m studying how much evidence programmable switches need before they can identify a particular link.

## What we measured

On a testbed with two Intel Tofino-1 switches, we introduced a known amount of loss on one link. We compared the number of packets deliberately dropped with the loss measured across the switches. We then checked a second outcome independently: did the controller identify the correct link during each measurement interval?

| Injected loss | What the switches measured | What the controller reported |
| --- | --- | --- |
| **0.05%** (1 packet in 2,000) | Accounted for all 160 dropped packets | Identified the faulty link in every affected interval |
| **0.01%** (1 packet in 10,000) | Accounted for all 40 dropped packets | No interval had enough evidence to identify the link |

## What the result tells us

At the lower rate, the loss was visible in the counters across the experiment. The controller had to decide which link to name using the evidence within each interval. In this test, that evidence was too sparse for it to name a link. These measurements describe a controlled two-switch test with one known fault. They leave open how much observation time a larger fabric would need when several links are suspect.
