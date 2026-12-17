# Encapsulation

## Service defaults belong behind a builder

Bounded services, workers and queues expose a builder as their public construction API. Required inputs are enforced at compile time. Optional tuning comes from an owning policy type whose `Default` holds the service's defaults. Callers set only deliberate overrides and never import or repeat the owner's default constants. Raw constructors that accept tuning parameters stay private or crate-private.

## Service lifecycle and APIs

Bounded services, workers and queues have explicit shutdown, join and cancellation semantics. Operations return meaningful results rather than constant success booleans. Public APIs do not expose raw synchronization guards; return an owned snapshot or scope access through the owner.

## Do not expose implementation constants

Defaults, retry counts, queue capacities, cache limits, timeouts, tuning values, layout facts and internal asset paths stay private to their owner or behind owner methods. Expose behavior, a defaulted builder, a `Default` policy or metrics instead. Do not expose free public constants. Type-owned associated constants are limited to immutable value identities such as `ZERO`, `IDENTITY`, `ALL`, generated metadata and wire signatures.
