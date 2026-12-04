// Philip Akekudaga | Hawk. Excerpt from the Linux XDP receiver, after validating the packet headers. Original BPF program declares GPL.
    /* tbl_context: size bin over total_len, class over the masked diffserv byte. */
    __u32 total_len = (__u32)(p[base + OFF_TOTLEN] << 8 | p[base + OFF_TOTLEN + 1]);
    __u32 size_bin = total_len < 256 ? 0 : total_len < 1024 ? 1 : total_len < 2048 ? 2 : 3;
    __u32 dscp = p[base + OFF_DSCP] & 0xFC;
    __u32 cls;
    if      (dscp == 0x00) cls = 0;
    else if (dscp == 0x20) cls = 1;
    else if (dscp == 0x40) cls = 2;
    else if (dscp == 0x60) cls = 3;
    else { cls = 0; size_bin = 0; }        /* no row matches; tbl_context defaults to ctx 0 */

    __u32 sublink = ((vlink << 4) | ((cls << 2) | size_bin)) & (N_SUBLINK - 1);

    __u32 akey = IDX_ARRIVALS + sublink;
    __u64 *a = bpf_map_lookup_elem(&hawk_rx, &akey);
    if (a)
        __sync_fetch_and_add(a, 1);

    __u32 fkey = IDX_FRONTIER + sublink;
    __u64 *f = bpf_map_lookup_elem(&hawk_rx, &fkey);
    if (f)
        *f = (__u64)(p[base + OFF_WIT] << 8 | p[base + OFF_WIT + 1]);
