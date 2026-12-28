# Implementation notes

- Page-replacement simulations expect a positive frame count.
- The address translator assigns frames from the supplied free-frame list. It
  reports when that list runs out; it does not evict pages.
- Address input must be nonnegative and match the page-table configuration.
- The timing calculators use the probabilities and service-time assumptions
  shown in their formulas. The page-fault-rate calculation is an approximation
  based on the excess access-time budget and weighted fault-service time.
