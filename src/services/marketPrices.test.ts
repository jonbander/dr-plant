import test from 'node:test';
import assert from 'node:assert/strict';
import {
  DEMO_MARKET_RECORDS,
  addMarketPriceReport,
  buildMarketBulletin,
  computeTrend,
  deleteMarketPriceReport,
  getLatestMarketEntries,
  getMarketPriceRecords,
  validateMarketPriceReportInput,
} from './marketPrices';
import { MarketPriceRecord, MarketPriceReportInput } from '../types/market';

// بيئة node:test لا تملك localStorage؛ نستبدلها بذاكرة مؤقتة قبل أي استدعاء خدمة.
const memoryStorage = new Map<string, string>();
(globalThis as { localStorage?: unknown }).localStorage = {
  getItem: (key: string) => memoryStorage.get(key) ?? null,
  setItem: (key: string, value: string) => { memoryStorage.set(key, String(value)); },
  removeItem: (key: string) => { memoryStorage.delete(key); },
};

function yesterdayIso(): string {
  return new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString().slice(0, 10);
}

function validInput(overrides: Partial<MarketPriceReportInput> = {}): MarketPriceReportInput {
  return {
    cropNameAr: 'ليمون',
    cityAr: 'اللاذقية',
    unitAr: 'ل.س/كغ',
    priceMin: 9500,
    priceMax: 12000,
    recordedAt: yesterdayIso(),
    sourceType: 'farmer_report',
    notesAr: 'بلاغ تجريبي من مزرعة قريبة',
    ...overrides,
  };
}

function recordAt(id: string, min: number, max: number, recordedAt: string, cityAr = 'اللاذقية'): MarketPriceRecord {
  return {
    id,
    cropId: 'lemon',
    cropNameAr: 'ليمون',
    cityAr,
    unitAr: 'ل.س/كغ',
    priceMin: min,
    priceMax: max,
    recordedAt,
    sourceType: 'farmer_report',
    evidenceStatus: 'unverified',
    createdAt: 0,
  };
}

test('demo records stay explicitly labeled and never masquerade as real prices', () => {
  assert.ok(DEMO_MARKET_RECORDS.length >= 5);
  for (const record of DEMO_MARKET_RECORDS) {
    assert.equal(record.sourceType, 'demo');
    assert.equal(record.evidenceStatus, 'demo_sample');
    assert.match(record.notesAr ?? '', /توضيحية/);
  }
});

test('validation rejects inverted, non-positive, future and stale prices', () => {
  const errors = validateMarketPriceReportInput(validInput({
    priceMin: 12000,
    priceMax: 9000,
  }));
  assert.match(errors.join(' '), /أدنى سعر لا يجوز أن يفوق/);

  assert.ok(validateMarketPriceReportInput(validInput({ priceMin: -5, priceMax: 100 })).length > 0);
  assert.ok(validateMarketPriceReportInput(validInput({ priceMin: 0, priceMax: 100 })).length > 0);
  assert.match(
    validateMarketPriceReportInput(validInput({ recordedAt: '2027-06-01' })).join(' '),
    /مستقبلي/,
  );
  assert.match(
    validateMarketPriceReportInput(validInput({ recordedAt: '2026-05-01' })).join(' '),
    /قديم جداً/,
  );
  assert.match(
    validateMarketPriceReportInput(validInput({ cropNameAr: ' ' })).join(' '),
    /اسم المحصول/,
  );
});

test('validation accepts a clean report without errors', () => {
  const errors = validateMarketPriceReportInput(validInput());
  assert.deepEqual(errors, []);
});

test('accepted reports are stored locally as unverified and removable', () => {
  memoryStorage.clear();
  const before = getMarketPriceRecords().filter((record) => record.sourceType === 'demo').length;

  const added = addMarketPriceReport(validInput());
  assert.ok(added.ok);
  if (!added.ok) return;
  assert.equal(added.record.evidenceStatus, 'unverified');
  assert.match(added.record.id, /^mkt_/);

  const all = getMarketPriceRecords();
  assert.equal(all.filter((record) => record.sourceType === 'demo').length, before);
  assert.ok(all.some((record) => record.id === added.record.id));

  const rejected = addMarketPriceReport(validInput({ priceMin: 50, priceMax: 10 }));
  assert.equal(rejected.ok, false);
  if (rejected.ok) return;
  assert.ok(rejected.errors.length > 0);

  deleteMarketPriceReport(added.record.id);
  assert.ok(!getMarketPriceRecords().some((record) => record.id === added.record.id));
});

test('trend compares midpoints of the two latest records per crop and city', () => {
  const records = [
    recordAt('r1', 10000, 10000, '2026-12-10'),
    recordAt('r2', 12000, 12000, '2026-12-15'),
  ];
  const up = computeTrend(records, 'ليمون', 'اللاذقية');
  assert.equal(up.direction, 'up');
  assert.ok(up.percentage !== undefined && up.percentage > 19.9 && up.percentage < 20.1);
  assert.equal(up.previousRecordedAt, '2026-12-10');

  const down = computeTrend([
    recordAt('r1', 12000, 12000, '2026-12-10'),
    recordAt('r2', 10000, 10000, '2026-12-15'),
  ], 'ليمون', 'اللاذقية');
  assert.equal(down.direction, 'down');

  const stable = computeTrend([
    recordAt('r1', 10000, 10000, '2026-12-10'),
    recordAt('r2', 10100, 10100, '2026-12-15'),
  ], 'ليمون', 'اللاذقية');
  assert.equal(stable.direction, 'stable');

  assert.equal(computeTrend([recordAt('r1', 10000, 11000, '2026-12-15')], 'ليمون', 'اللاذقية').direction, 'insufficient');
  assert.equal(computeTrend(records, 'ليمون', 'طرطوس').direction, 'insufficient');
});

test('latest entries pick the newest record per crop-city pair and respect the city filter', () => {
  const records = [
    recordAt('old', 9000, 10000, '2026-12-10'),
    recordAt('new', 11000, 12000, '2026-12-15'),
    recordAt('tartus', 13000, 14000, '2026-12-12', 'طرطوس'),
  ];
  const entries = getLatestMarketEntries(records);
  assert.equal(entries.length, 2);
  const latakia = entries.find((entry) => entry.cityAr === 'اللاذقية');
  assert.ok(latakia);
  assert.equal(latakia.record.id, 'new');
  assert.equal(latakia.trend.direction, 'up');

  const filtered = getLatestMarketEntries(records, 'طرطوس');
  assert.equal(filtered.length, 1);
  assert.equal(filtered[0].record.id, 'tartus');
  assert.equal(filtered[0].trend.direction, 'insufficient');
});

test('market bulletin renders honest shareable Arabic text with trend and disclaimer', () => {
  const records = [
    recordAt('old', 9000, 10000, '2026-12-10'),
    recordAt('new', 11000, 12000, '2026-12-15'),
  ];
  const text = buildMarketBulletin(getLatestMarketEntries(records));
  assert.match(text, /بورصة المحاصيل/);
  assert.match(text, /ليمون — اللاذقية: 11٬000–12٬000 ل\.س\/كغ/);
  assert.match(text, /ارتفاع 21\.1%/);
  assert.match(text, /غير رسمية/);
  assert.match(text, /آخر بلاغ: 2026-12-15/);
});

test('market bulletin respects the city filter and returns empty text without entries', () => {
  assert.equal(buildMarketBulletin([]), '');

  const records = [
    recordAt('latakia', 9000, 10000, '2026-12-10'),
    recordAt('tartus', 13000, 14000, '2026-12-12', 'طرطوس'),
  ];
  const filtered = buildMarketBulletin(getLatestMarketEntries(records, 'طرطوس'));
  assert.match(filtered, /طرطوس/);
  assert.ok(!filtered.includes('اللاذقية'));
  // البلاغ الواحد لا يظهر له اتجاه في النشرة (بدون أقواس نسبة).
  assert.ok(!filtered.includes('%'));
});
