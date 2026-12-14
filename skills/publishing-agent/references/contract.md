# Readiness contract

asset identifies the immutable packet including metadata and rights context. destination is a non-sensitive channel alias. visibility is the intended platform setting. proposed_at and reviewed_at are ISO datetimes with explicit offsets. Use an actual trusted clock for final checks. receipts maps rights, platform_policy, disclosure, metadata and quality to passed boolean, asset and reference. Mark not-applicable obligations with a supported signed-off rationale if appropriate.

Optional approval repeats asset, destination, visibility and proposed_at exactly, adding reference to the operator decision. Never store account credentials or personal identifiers. The local utility checks submitted labels and bindings only. It does not authenticate anyone, verify dates against a live clock, evaluate licenses or call services. Recheck all references after any change. Even a complete packet only returns ready for operator verification.

The example holds for missing rights, platform policy, disclosure, metadata and specific approval. Collect missing proof and repeat the check. If account access or a connector is missing, leave distribution pending. Never retry a possibly completed post before checking the platform receipt.
