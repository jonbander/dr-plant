# Trusted training-gate key

The guard accepts exactly one trust anchor:
config/training-gate/trusted-ed25519-public.pem

This public key is intentionally not present yet. Until the repository owner approves and adds it through a reviewed pull request, every protected training entry point must fail with NO-GO.

Generate and retain the matching private key outside this repository. Never commit the private key, upload it to a dataset archive, or store it in a notebook. The public key is not secret, but changing it changes the project's trust root and must be reviewed as a security-sensitive change.
