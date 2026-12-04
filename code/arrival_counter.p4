// Philip Akekudaga | Hawk. Excerpt from the ingress receiver ledger on Tofino-1.
    Register<bit<32>, bit<16>>(1024, 0) reg_wit_observed;
    RegisterAction<bit<32>, bit<16>, bit<16>>(reg_wit_observed) wit_count = {
        void apply(inout bit<32> v, out bit<16> rv) {
            rv = (bit<16>)v;
            v  = v |+| 1;
        }
    };

    action wit_count_arrival() {
        md.wit_result.arrivals = wit_count.execute(md.wit_link);
    }
