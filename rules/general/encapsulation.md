# Encapsulation

## Service defaults belong behind a builder

Bounded services, workers and queues expose a builder as their public construction API. Required inputs are enforced at compile time. Optional tuning comes from an owning policy type whose `Default` holds the service's defaults. Callers set only deliberate overrides and never import or repeat the owner's default constants. Raw constructors that accept tuning parameters stay private or crate-private.

## Do not expose implementation constants

Defaults, retry counts, queue capacities, cache limits, timeouts, tuning values and internal asset paths stay private to their owner. Expose behavior, a defaulted builder, a `Default` policy or metrics instead. Public constants are reserved for immutable public format or domain contracts and typed value identities, such as wire signatures, save extensions and versions, game or data layout constants, `ZERO`, `IDENTITY`, `ALL` and similar.
