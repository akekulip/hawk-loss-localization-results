# Hawk implementation excerpts

Philip Akekudaga

[Switch arrival counter (P4)](arrival_counter.p4). The Tofino ingress action uses the link and traffic class to select a register, returns the low 16 bits of its previous value as metadata, and increments the 32-bit counter with saturation. This is one measurement taken before the receiver's egress queue.

[Receiver accounting (C)](receiver_accounting.c). The Linux XDP receiver classifies arrivals by packet length and DSCP, looks up the corresponding counter, and records the last witness sequence seen. This excerpt comes from an independent receiver check. The two-switch experiment in the figure used switch counters.

These are source excerpts. Their surrounding Tofino control, XDP maps and packet parser belong to the research implementation.
