import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import path from 'path';
import { createReadStream, readFileSync } from 'node:fs';
import {defineConfig, type Plugin} from 'vite';
import {VitePWA} from 'vite-plugin-pwa';

const researchModelSources: Record<string, string> = {
  'plantvillage-full-v2': 'results/multicrop-plantvillage-v2/model-output-refined/plantvillage-full-multicrop-mobilenetv3-small-128.onnx',
  'grape-fusion-v1': 'results/grape-morphology-fusion-2026-11-26/grape-leaf-continual-finetune-candidate-160.onnx',
  'lemon-v3': 'results/lemon-v3/lemon-v3-mobilenetv3-small-embedded.onnx',
  'citrus-field-v3': 'results/citrus-field-v3/citrus-field-v3-mobilenetv3-small-embedded.onnx',
};

function researchModelRuntimePlugin(): Plugin {
  return {
    name: 'drplant-research-model-runtime',
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const pathname = decodeURIComponent((req.url ?? '').split('?')[0]);
        const match = pathname.match(/^\/models\/research-experts\/([^/]+)\/model\.onnx$/);
        if (!match) return next();
        const source = researchModelSources[match[1]];
        if (!source) return next();
        res.setHeader('Content-Type', 'application/octet-stream');
        res.setHeader('Cache-Control', 'public, max-age=31536000');
        const stream = createReadStream(path.resolve(__dirname, source));
        stream.on('error', () => {
          if (!res.headersSent) res.statusCode = 404;
          res.end();
        });
        stream.pipe(res);
      });
    },
    generateBundle() {
      for (const [modelId, sourcePath] of Object.entries(researchModelSources)) {
        this.emitFile({
          type: 'asset',
          fileName: `models/research-experts/${modelId}/model.onnx`,
          source: readFileSync(path.resolve(__dirname, sourcePath)),
        });
      }
    },
  };
}

export default defineConfig(() => {
  return {
    plugins: [
      researchModelRuntimePlugin(),
      react(),
      tailwindcss(),
      VitePWA({
        registerType: 'autoUpdate',
        includeAssets: ['icon.svg', 'apple-touch-icon.png', 'pwa-192x192.png', 'pwa-512x512.png', 'pwa-maskable-512x512.png'],
        manifest: {
          id: '/',
          name: 'حصاد | كاشف آفات ومحاصيل بدون نت',
          short_name: 'حصاد AI',
          description: 'تطبيق زراعي ذكي فائق الدقة لتمييز المحاصيل وتشخيص الآفات والأمراض النباتية فورياً بدون اتصال بالإنترنت.',
          theme_color: '#047857',
          background_color: '#064e3b',
          display: 'standalone',
          start_url: '/',
          scope: '/',
          orientation: 'portrait',
          dir: 'rtl',
          lang: 'ar',
          icons: [
            {
              src: '/pwa-192x192.png',
              sizes: '192x192',
              type: 'image/png',
              purpose: 'any',
            },
            {
              src: '/pwa-512x512.png',
              sizes: '512x512',
              type: 'image/png',
              purpose: 'any',
            },
            {
              src: '/pwa-maskable-512x512.png',
              sizes: '512x512',
              type: 'image/png',
              purpose: 'maskable',
            },
          ],
        },
        workbox: {
          // Keep model weights out of the install-time precache to avoid a surprise ~40 MB
          // download for every user. First explicit research run caches them for offline use.
          globPatterns: ['**/*.{js,css,html,ico,png,svg,woff,woff2,json}'],
          runtimeCaching: [
            {
              urlPattern: ({ url }) => url.pathname.startsWith('/models/research-experts/') && url.pathname.endsWith('.onnx'),
              handler: 'CacheFirst',
              options: {
                cacheName: 'drplant-research-onnx',
                expiration: { maxEntries: 4, maxAgeSeconds: 31536000 },
                cacheableResponse: { statuses: [0, 200] },
              },
            },
            {
              urlPattern: ({ url }) => url.pathname.startsWith('/vendor/onnxruntime/') && (url.pathname.endsWith('.wasm') || url.pathname.endsWith('.mjs')),
              handler: 'CacheFirst',
              options: {
                cacheName: 'drplant-onnxruntime-assets',
                expiration: { maxEntries: 4, maxAgeSeconds: 31536000 },
                cacheableResponse: { statuses: [0, 200] },
              },
            },
          ],
        },
        devOptions: {
          enabled: true,
          type: 'module',
        },
      }),
    ],
    resolve: {
      alias: {
        '@': path.resolve(__dirname, '.'),
      },
    },
    server: {
      // HMR is disabled in AI Studio via DISABLE_HMR env var.
      // Do not modify—file watching is disabled to prevent flickering during agent edits.
      hmr: process.env.DISABLE_HMR !== 'true',
      // Disable file watching when DISABLE_HMR is true to save CPU during agent edits.
      watch: process.env.DISABLE_HMR === 'true' ? null : {},
    },
  };
});