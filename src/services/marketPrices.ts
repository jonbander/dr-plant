import {
  MarketPriceEntry,
  MarketPriceRecord,
  MarketPriceReportInput,
  MarketPriceTrend,
} from '../types/market';

const STORAGE_KEY = 'agrosan_market_reports_v1';

/** المدن المستهدفة بترتيب أولوية الساحل السوري ثم المراكز التجارية */
export const MARKET_CITIES: string[] = [
  'اللاذقية',
  'طرطوس',
  'بانياص',
  'الجبلة',
  'دريكيش',
  'حلب',
  'دمشق',
];

/** المحاصيل الأساسية للساحل السوري، مرتبة كأسماء عربية تُعرض مباشرة */
export const MARKET_CROPS: { id: string; nameAr: string }[] = [
  { id: 'grape_black', nameAr: 'عنب أسود' },
  { id: 'grape_white', nameAr: 'عنب أبيض' },
  { id: 'lemon', nameAr: 'ليمون' },
  { id: 'orange', nameAr: 'برتقال' },
  { id: 'olive_oil', nameAr: 'زيت زيتون (بكر)' },
  { id: 'tomato', nameAr: 'بندورة' },
  { id: 'potato', nameAr: 'بطاطا' },
  { id: 'walnut', nameAr: 'جوز (مع قشرته)' },
];

/** وحدات التسعير المتاحة للاختيار */
export const MARKET_UNITS: string[] = [
  'ل.س/كغ',
  'ل.س/طن',
  'ل.س/لتر',
  'ل.س/حبة',
];

/** أقدم تاريخ مقبول لتقرير مُدخل يدوياً (90 يوماً للخلف) */
export const MAX_REPORT_AGE_DAYS = 90;

/** عتبة اعتبار التغير بين سعرين «مستقراً» بالنسبة المئوية */
export const STABLE_TREND_THRESHOLD_PERCENT = 3;

/** تنسيق الأرقام بفواصل عربية للآلاف (يُستعمل في الواجهة والنشرة) */
export function groupThousands(value: number): string {
  return String(value).replace(/\B(?=(\d{3})+(?!\d))/g, '٬');
}

function trendShortLabelAr(direction: MarketPriceTrend['direction']): string {
  if (direction === 'up') return 'ارتفاع';
  if (direction === 'down') return 'انخفاض';
  if (direction === 'stable') return 'مستقر';
  return 'لا اتجاه بعد';
}

/**
 * نشرة نصية عربية جاهزة للنشر (نسخ إلى واتساب/تيليغرام) — تُظهر دائماً أن
 * الأسعار بلاغات غير رسمية، ولا تُنتج نصاً إطلاقاً إن لم توجد بلاغات.
 */
export function buildMarketBulletin(entries: MarketPriceEntry[]): string {
  if (entries.length === 0) return '';

  const lines: string[] = [];
  const latestDate = entries
    .map((entry) => entry.record.recordedAt)
    .sort()
    .at(-1);
  lines.push(`بورصة المحاصيل — أحدث الأسعار المُبلّغ عنها (آخر بلاغ: ${latestDate})`);

  for (const entry of entries) {
    const trend = entry.trend.direction === 'insufficient'
      ? ''
      : entry.trend.percentage !== undefined
        ? ` (${trendShortLabelAr(entry.trend.direction)} ${entry.trend.percentage.toFixed(1)}%)`
        : ` (${trendShortLabelAr(entry.trend.direction)})`;
    lines.push(
      `• ${entry.cropNameAr} — ${entry.cityAr}: ` +
      `${groupThousands(entry.record.priceMin)}–${groupThousands(entry.record.priceMax)} ${entry.record.unitAr}${trend}`,
    );
  }

  lines.push('أسعار بلاغات ميدانية غير رسمية وليست توصية بيع أو شراء.');
  return lines.join('\n');
}

const ISO_DATE_PATTERN = /^\d{4}-\d{2}-\d{2}$/;

// ---------------------------------------------------------------------------
// بيانات تجريبية للعرض فقط
//
// هذه الأرقام توضيحية بالكامل (sourceType: 'demo') ولا تمثل أي سوق حقيقي ولا
// أي تاريخ حقيقي. تُحذف أو تُستبدل فقط عند إدخال أسعار من مصدر موثّق (نشرة
// معتمدة برابط وتاريخ) وفق وثيقة الوحدة في docs/MARKET_PRICES_MODULE_AR-2026-12-21.md.
// ---------------------------------------------------------------------------

export const DEMO_MARKET_RECORDS: MarketPriceRecord[] = [
  demoRecord('demo-lemon-latakia-a', 'lemon', 'ليمون', 'اللاذقية', 9000, 11000, '2026-12-15'),
  demoRecord('demo-lemon-latakia-b', 'lemon', 'ليمون', 'اللاذقية', 9500, 12000, '2026-12-19'),
  demoRecord('demo-orange-tartus-a', 'orange', 'برتقال', 'طرطوس', 7000, 8500, '2026-12-15'),
  demoRecord('demo-orange-tartus-b', 'orange', 'برتقال', 'طرطوس', 6500, 8000, '2026-12-19'),
  demoRecord('demo-grape-latakia', 'grape_black', 'عنب أسود', 'اللاذقية', 14000, 17000, '2026-12-18'),
  demoRecord('demo-olive-tartus', 'olive_oil', 'زيت زيتون (بكر)', 'طرطوس', 380000, 420000, '2026-12-18'),
  demoRecord('demo-tomato-latakia', 'tomato', 'بندورة', 'اللاذقية', 5000, 6500, '2026-12-19'),
  demoRecord('demo-potato-tartus', 'potato', 'بطاطا', 'طرطوس', 4000, 5000, '2026-12-19'),
  demoRecord('demo-walnut-latakia', 'walnut', 'جوز (مع قشرته)', 'اللاذقية', 130000, 150000, '2026-12-15'),
];

function demoRecord(
  id: string,
  cropId: string,
  cropNameAr: string,
  cityAr: string,
  priceMin: number,
  priceMax: number,
  recordedAt: string,
): MarketPriceRecord {
  return {
    id,
    cropId,
    cropNameAr,
    cityAr,
    unitAr: 'ل.س/كغ',
    priceMin,
    priceMax,
    recordedAt,
    sourceType: 'demo',
    evidenceStatus: 'demo_sample',
    notesAr: 'عينة توضيحية لأغراض العرض فقط — ليست سعراً حقيقياً ولا من أي سوق.',
    createdAt: 0,
  };
}

// ---------------------------------------------------------------------------
// التحقق من صحة تقرير السعر المُدخل يدوياً
// ---------------------------------------------------------------------------

export function validateMarketPriceReportInput(input: MarketPriceReportInput): string[] {
  const errors: string[] = [];
  if (!input.cropNameAr || input.cropNameAr.trim().length < 2) {
    errors.push('اسم المحصول مطلوب (حرفان على الأقل).');
  }
  if (!input.cityAr || input.cityAr.trim().length < 2) {
    errors.push('المدينة أو السوق مطلوبة.');
  }
  if (!input.unitAr || input.unitAr.trim().length < 2) {
    errors.push('وحدة التسعير مطلوبة.');
  }
  if (!Number.isFinite(input.priceMin) || input.priceMin <= 0) {
    errors.push('أدنى سعر يجب أن يكون رقماً موجباً.');
  }
  if (!Number.isFinite(input.priceMax) || input.priceMax <= 0) {
    errors.push('أعلى سعر يجب أن يكون رقماً موجباً.');
  }
  if (Number.isFinite(input.priceMin) && Number.isFinite(input.priceMax) && input.priceMin > input.priceMax) {
    errors.push('أدنى سعر لا يجوز أن يفوق أعلى سعر.');
  }
  if (!ISO_DATE_PATTERN.test(input.recordedAt) || Number.isNaN(Date.parse(input.recordedAt))) {
    errors.push('تاريخ الملاحظة غير صالح (الصيغة المطلوبة YYYY-MM-DD).');
  } else {
    const recorded = new Date(`${input.recordedAt}T00:00:00Z`).getTime();
    const now = Date.now();
    const dayMs = 24 * 60 * 60 * 1000;
    if (recorded > now + dayMs) {
      errors.push('لا يجوز إدخال تاريخ مستقبلي.');
    }
    if (recorded < now - MAX_REPORT_AGE_DAYS * dayMs) {
      errors.push(`التاريخ قديم جداً؛ الحد الأقصى ${MAX_REPORT_AGE_DAYS} يوماً للخلف.`);
    }
  }
  if (input.notesAr && input.notesAr.length > 200) {
    errors.push('الملاحظات تتجاوز 200 حرف.');
  }
  return errors;
}

// ---------------------------------------------------------------------------
// التخزين المحلي (يعمل دون إنترنت مثل سجل الفحوصات)
// ---------------------------------------------------------------------------

function isMarketPriceRecord(value: unknown): value is MarketPriceRecord {
  if (!value || typeof value !== 'object') return false;
  const record = value as Partial<MarketPriceRecord>;
  return (
    typeof record.id === 'string' &&
    typeof record.cropNameAr === 'string' &&
    typeof record.cityAr === 'string' &&
    typeof record.unitAr === 'string' &&
    typeof record.priceMin === 'number' &&
    Number.isFinite(record.priceMin) &&
    typeof record.priceMax === 'number' &&
    Number.isFinite(record.priceMax) &&
    typeof record.recordedAt === 'string' &&
    typeof record.sourceType === 'string' &&
    typeof record.evidenceStatus === 'string'
  );
}

function readUserReports(): MarketPriceRecord[] {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed: unknown = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(isMarketPriceRecord);
  } catch {
    return [];
  }
}

function writeUserReports(records: MarketPriceRecord[]): void {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(records));
  } catch {
    // تجاهل تجاوز حصة التخزين: السجل المحلي ليس مصدراً حرجاً.
  }
}

function makeMarketRecordId(): string {
  const random = Math.random().toString(36).slice(2, 8);
  return `mkt_${Date.now().toString(36)}_${random}`;
}

export type AddMarketPriceReportResult =
  | { ok: true; record: MarketPriceRecord }
  | { ok: false; errors: string[] };

/** إضافة بلاغ سعر محلي بحالة إثبات «غير محقق» دائماً */
export function addMarketPriceReport(input: MarketPriceReportInput): AddMarketPriceReportResult {
  const errors = validateMarketPriceReportInput(input);
  if (errors.length > 0) return { ok: false, errors };

  const record: MarketPriceRecord = {
    id: makeMarketRecordId(),
    cropId: resolveCropId(input.cropNameAr),
    cropNameAr: input.cropNameAr.trim(),
    cityAr: input.cityAr.trim(),
    unitAr: input.unitAr.trim(),
    priceMin: input.priceMin,
    priceMax: input.priceMax,
    recordedAt: input.recordedAt,
    sourceType: input.sourceType,
    evidenceStatus: 'unverified',
    notesAr: input.notesAr?.trim() || undefined,
    createdAt: Date.now(),
  };

  writeUserReports([record, ...readUserReports()]);
  return { ok: true, record };
}

export function deleteMarketPriceReport(id: string): void {
  writeUserReports(readUserReports().filter((record) => record.id !== id));
}

/** سجلات البورصة = العينات التوضيحية + تقارير المستخدم المحلية */
export function getMarketPriceRecords(): MarketPriceRecord[] {
  return [...DEMO_MARKET_RECORDS, ...readUserReports()];
}

function resolveCropId(cropNameAr: string): string {
  const match = MARKET_CROPS.find((crop) => crop.nameAr === cropNameAr.trim());
  return match ? match.id : `custom_${cropNameAr.trim()}`;
}

// ---------------------------------------------------------------------------
// التجميع والاتجاه
// ---------------------------------------------------------------------------

function midpoint(record: MarketPriceRecord): number {
  return (record.priceMin + record.priceMax) / 2;
}

function compareRecordedAt(a: MarketPriceRecord, b: MarketPriceRecord): number {
  return a.recordedAt.localeCompare(b.recordedAt);
}

/** اتجاه السعر بين آخر ملاحظتين لنفس المحصول في نفس المدينة */
export function computeTrend(
  records: MarketPriceRecord[],
  cropNameAr: string,
  cityAr: string,
): MarketPriceTrend {
  const series = records
    .filter((record) => record.cropNameAr === cropNameAr && record.cityAr === cityAr)
    .sort(compareRecordedAt);
  if (series.length < 2) return { direction: 'insufficient' };

  const previous = series[series.length - 2];
  const latest = series[series.length - 1];
  const previousMid = midpoint(previous);
  const latestMid = midpoint(latest);
  if (previousMid <= 0) return { direction: 'insufficient' };

  const percentage = ((latestMid - previousMid) / previousMid) * 100;
  if (Math.abs(percentage) < STABLE_TREND_THRESHOLD_PERCENT) {
    return { direction: 'stable', percentage, previousRecordedAt: previous.recordedAt };
  }
  return {
    direction: percentage > 0 ? 'up' : 'down',
    percentage,
    previousRecordedAt: previous.recordedAt,
  };
}

/** أحدث سجل لكل ثنائي (محصول، مدينة) مع اتجاهه */
export function getLatestMarketEntries(
  records: MarketPriceRecord[],
  cityFilter?: string,
): MarketPriceEntry[] {
  const byPair = new Map<string, MarketPriceRecord[]>();
  for (const record of records) {
    if (cityFilter && record.cityAr !== cityFilter) continue;
    const key = `${record.cropNameAr}__${record.cityAr}`;
    const series = byPair.get(key) ?? [];
    series.push(record);
    byPair.set(key, series);
  }

  const entries: MarketPriceEntry[] = [];
  for (const series of byPair.values()) {
    const sorted = [...series].sort(compareRecordedAt);
    const latest = sorted[sorted.length - 1];
    entries.push({
      cropNameAr: latest.cropNameAr,
      cityAr: latest.cityAr,
      record: latest,
      trend: computeTrend(records, latest.cropNameAr, latest.cityAr),
    });
  }
  entries.sort((a, b) => {
    if (a.cropNameAr !== b.cropNameAr) return a.cropNameAr.localeCompare(b.cropNameAr, 'ar');
    return a.cityAr.localeCompare(b.cityAr, 'ar');
  });
  return entries;
}
