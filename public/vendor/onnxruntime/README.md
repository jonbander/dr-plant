# Offline ONNX Runtime Web bundle

Locally served ONNX Runtime Web v1.31.1 WASM-only build, copied from the matching npm distribution. These three assets must be kept as a matched set:

- `ort.min.js` (the `ort.wasm.min.js` distribution build)
- `ort-wasm-simd-threaded.mjs`
- `ort-wasm-simd-threaded.wasm`

The research experts use the WASM execution provider only; the app does not fetch ONNX Runtime from a CDN. Production model manifest remains disabled.