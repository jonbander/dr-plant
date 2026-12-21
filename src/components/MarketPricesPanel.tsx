import React, { useMemo, useState } from 'react';
import {
  BadgeCheck,
  CalendarDays,
  Info,
  MapPin,
  Minus,
  Plus,
  Share2,
  Store,
  Trash2,
  TrendingDown,
  TrendingUp,
} from 'lucide-react';
import {
  MarketPriceEntry,
} from '../types/market';
import {
  MARKET_CITIES,
  MARKET_CROPS,
  MARKET_UNITS,
  addMarketPriceReport,
  buildMarketBulletin,
  deleteMarketPriceReport,
  getLatestMarketEntries,
  getMarketPriceRecords,
  groupThousands,
} from '../services/marketPrices';

const DEMO_WARNING_AR =
  'الأرقام الحالية عينات توضيحية لأغراض العرض فقط (مصدرها «demo») وليست أسعاراً من سوق حقيقي. ' +
  'المصادر الحقيقية المخطط ربطها مستقبلاً: نشرات أسعار FAO (AICPB/GIEWS) والأسواق المحلية الموثقة — ' +
  'ولا يُعرض أي سعر كرسمي دون مصدر معتمد ورابط وتاريخ مسجلين.';

function todayIso(): string {
  return new Date().toISOString().slice(0, 10);
}

function sourceBadgeAr(entry: MarketPriceEntry): { label: string; className: string } {
  switch (entry.record.sourceType) {
    case 'demo':
      return { label: 'عينة توضيحية', className: 'border-stone-700 bg-stone-800/60 text-stone-300' };
    case 'farmer_report':
      return { label: 'بلاغ مزارع — غير محقق', className: 'border-amber-500/40 bg-amber-950/30 text-amber-100' };
    case 'trader_report':
      return { label: 'بلاغ تاجر — غير محقق', className: 'border-amber-500/40 bg-amber-950/30 text-amber-100' };
    case 'official_bulletin':
      return { label: 'نشرة رسمية موثقة', className: 'border-emerald-500/40 bg-emerald-950/30 text-emerald-100' };
    default:
      return { label: 'غير مصنف', className: 'border-stone-700 bg-stone-900 text-stone-300' };
  }
}

const TREND_STYLE = {
  up: { label: 'ارتفاع عن آخر بلاغ', icon: TrendingUp, className: 'text-emerald-400' },
  down: { label: 'انخفاض عن آخر بلاغ', icon: TrendingDown, className: 'text-rose-400' },
  stable: { label: 'مستقر تقريباً', icon: Minus, className: 'text-stone-400' },
  insufficient: { label: 'بلاغ واحد — لا اتجاه بعد', icon: Minus, className: 'text-stone-500' },
} as const;

export const MarketPricesPanel: React.FC = () => {
  const [recordsVersion, setRecordsVersion] = useState(0);
  const [cityFilter, setCityFilter] = useState<string | undefined>(undefined);
  const [showForm, setShowForm] = useState(false);
  const [bulletinFeedback, setBulletinFeedback] = useState('');
  const [formErrors, setFormErrors] = useState<string[]>([]);
  const [feedback, setFeedback] = useState('');

  const [cropNameAr, setCropNameAr] = useState(MARKET_CROPS[0].nameAr);
  const [cityAr, setCityAr] = useState(MARKET_CITIES[0]);
  const [unitAr, setUnitAr] = useState(MARKET_UNITS[0]);
  const [sourceType, setSourceType] = useState<'farmer_report' | 'trader_report'>('farmer_report');
  const [priceMin, setPriceMin] = useState('');
  const [priceMax, setPriceMax] = useState('');
  const [recordedAt, setRecordedAt] = useState(todayIso());
  const [notesAr, setNotesAr] = useState('');

  const records = useMemo(() => getMarketPriceRecords(), [recordsVersion]);
  const entries = useMemo(() => getLatestMarketEntries(records, cityFilter), [records, cityFilter]);
  const userReports = useMemo(
    () => getMarketPriceRecords().filter((record) => record.sourceType !== 'demo'),
    [recordsVersion],
  );

  const refresh = () => setRecordsVersion((version) => version + 1);

  const handleSubmit = (event: React.FormEvent) => {
    event.preventDefault();
    setFeedback('');
    const result = addMarketPriceReport({
      cropNameAr,
      cityAr,
      unitAr,
      priceMin: Number(priceMin),
      priceMax: Number(priceMax),
      recordedAt,
      sourceType,
      notesAr: notesAr.trim() ? notesAr : undefined,
    });
    if (!result.ok) {
      setFormErrors(result.errors);
      return;
    }
    setFormErrors([]);
    setPriceMin('');
    setPriceMax('');
    setNotesAr('');
    setFeedback('تم حفظ البلاغ محلياً بحالة «غير محقق». لا يظهر للآخرين حتى تفعيل المزامنة لاحقاً.');
    refresh();
  };

  const handleDelete = (id: string) => {
    deleteMarketPriceReport(id);
    refresh();
  };

  const bulletinText = useMemo(() => buildMarketBulletin(entries), [entries]);

  const handleCopyBulletin = async () => {
    if (!bulletinText) return;
    try {
      await navigator.clipboard.writeText(bulletinText);
      setBulletinFeedback('تم نسخ النشرة — الصقها في واتساب أو تيليغرام.');
    } catch {
      setBulletinFeedback('تعذر النسخ تلقائياً في هذا المتصفح — انسخ النص يدوياً من المعاينة.');
    }
  };

  return (
    <section className="max-w-3xl mx-auto space-y-4 text-stone-100" dir="rtl">
      <div className="rounded-3xl border border-stone-800 bg-stone-900 p-5 sm:p-6 space-y-4">
        <div className="flex items-center gap-2">
          <Store className="h-6 w-6 text-emerald-400" />
          <div>
            <h2 className="text-lg font-extrabold text-white">بورصة المحاصيل</h2>
            <p className="text-xs text-stone-400">أحدث أسعار المحاصيل بحسب السوق، مع اتجاه السعر وبلاغات المزارعين والتجار</p>
          </div>
        </div>

        <div className="rounded-2xl border border-amber-500/40 bg-amber-950/25 p-3 flex items-start gap-2 text-[12px] leading-6 text-amber-100">
          <Info className="h-4 w-4 mt-1 shrink-0 text-amber-400" />
          <span>{DEMO_WARNING_AR}</span>
        </div>

        {/* فلتر المدن */}
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setCityFilter(undefined)}
            className={`px-3 py-1.5 rounded-full text-xs font-bold border transition cursor-pointer ${
              cityFilter === undefined
                ? 'bg-emerald-600 border-emerald-500 text-white'
                : 'border-stone-700 bg-stone-900 text-stone-300 hover:text-stone-100'
            }`}
          >
            كل المدن
          </button>
          {MARKET_CITIES.map((city) => (
            <button
              key={city}
              onClick={() => setCityFilter(city)}
              className={`px-3 py-1.5 rounded-full text-xs font-bold border transition cursor-pointer ${
                cityFilter === city
                  ? 'bg-emerald-600 border-emerald-500 text-white'
                  : 'border-stone-700 bg-stone-900 text-stone-300 hover:text-stone-100'
              }`}
            >
              {city}
            </button>
          ))}
        </div>

        {/* بطاقات الأسعار */}
        {entries.length === 0 ? (
          <p className="text-sm text-stone-400 text-center py-6">
            لا توجد بلاغات لهذه المدينة بعد. أضف أول بلاغ سعر لتصبح السوق مرئية.
          </p>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2">
            {entries.map((entry) => {
              const badge = sourceBadgeAr(entry);
              const trend = TREND_STYLE[entry.trend.direction];
              const TrendIcon = trend.icon;
              return (
                <article
                  key={`${entry.record.cropNameAr}__${entry.record.cityAr}`}
                  className="rounded-2xl border border-stone-800 bg-stone-950/70 p-4 space-y-2"
                >
                  <div className="flex items-center justify-between gap-2">
                    <h3 className="font-extrabold text-white text-sm">{entry.cropNameAr}</h3>
                    <span className="text-[11px] text-stone-400 flex items-center gap-1">
                      <MapPin className="h-3.5 w-3.5" />
                      {entry.cityAr}
                    </span>
                  </div>
                  <p className="text-lg font-extrabold text-emerald-300">
                    {groupThousands(entry.record.priceMin)} – {groupThousands(entry.record.priceMax)}
                    <span className="text-[11px] font-bold text-stone-400 ms-1"> {entry.record.unitAr}</span>
                  </p>
                  <div className="flex items-center justify-between gap-2 text-[11px]">
                    <span className={`flex items-center gap-1 ${trend.className}`}>
                      <TrendIcon className="h-3.5 w-3.5" />
                      {trend.label}
                      {entry.trend.percentage !== undefined && entry.trend.direction !== 'insufficient'
                        ? ` (${entry.trend.percentage.toFixed(1)}%)`
                        : ''}
                    </span>
                    <span className="flex items-center gap-1 text-stone-400">
                      <CalendarDays className="h-3.5 w-3.5" />
                      {entry.record.recordedAt}
                    </span>
                  </div>
                  <span className={`inline-block text-[10px] font-bold px-2 py-0.5 rounded-full border ${badge.className}`}>
                    {badge.label}
                  </span>
                </article>
              );
            })}
          </div>
        )}
      </div>

      {/* نشرة قابلة للنشر */}
      {bulletinText && (
        <div className="rounded-3xl border border-stone-800 bg-stone-900 p-5 sm:p-6 space-y-3">
          <h3 className="text-sm font-extrabold text-white flex items-center gap-2">
            <Share2 className="h-4 w-4 text-emerald-400" />
            نشرة الأسعار للنشر (واتساب / تيليغرام)
          </h3>
          <p className="text-[11px] text-stone-400">
            نص جاهز بنفس الفلترة المختارة أعلاه، يُنشر كما هو ويحمل تنبيه «غير رسمية» تلقائياً.
          </p>
          <button
            onClick={handleCopyBulletin}
            className="w-full rounded-2xl bg-emerald-600 hover:bg-emerald-500 transition px-4 py-3 text-sm font-extrabold text-white cursor-pointer"
          >
            نسخ النشرة
          </button>
          {bulletinFeedback && (
            <p className="rounded-2xl border border-emerald-500/40 bg-emerald-950/30 p-3 text-[12px] text-emerald-100">
              {bulletinFeedback}
            </p>
          )}
          <details className="rounded-2xl border border-stone-800 bg-stone-950/70 p-3">
            <summary className="text-xs font-bold text-stone-300 cursor-pointer">معاينة النشرة</summary>
            <pre className="mt-2 whitespace-pre-wrap text-[12px] leading-6 text-stone-200" dir="rtl">{bulletinText}</pre>
          </details>
        </div>
      )}

      {/* نموذج إضافة بلاغ */}
      <div className="rounded-3xl border border-stone-800 bg-stone-900 p-5 sm:p-6 space-y-4">
        <button
          onClick={() => setShowForm((open) => !open)}
          className="w-full flex items-center justify-between text-sm font-extrabold text-white cursor-pointer"
        >
          <span className="flex items-center gap-2">
            <Plus className="h-4 w-4 text-emerald-400" />
            أضف بلاغ سعر (محلياً — بحالة «غير محقق»)
          </span>
          <span className="text-xs text-stone-400">{showForm ? 'إغلاق' : 'فتح النموذج'}</span>
        </button>

        {showForm && (
          <form onSubmit={handleSubmit} className="space-y-3" dir="rtl">
            <div className="grid gap-3 sm:grid-cols-2">
              <label className="space-y-1 text-xs font-bold text-stone-300">
                المحصول
                <select
                  value={cropNameAr}
                  onChange={(event) => setCropNameAr(event.target.value)}
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                >
                  {MARKET_CROPS.map((crop) => (
                    <option key={crop.id} value={crop.nameAr}>{crop.nameAr}</option>
                  ))}
                </select>
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                السوق / المدينة
                <select
                  value={cityAr}
                  onChange={(event) => setCityAr(event.target.value)}
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                >
                  {MARKET_CITIES.map((city) => (
                    <option key={city} value={city}>{city}</option>
                  ))}
                </select>
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                أدنى سعر (ل.س)
                <input
                  type="number"
                  min="1"
                  step="1"
                  required
                  value={priceMin}
                  onChange={(event) => setPriceMin(event.target.value)}
                  placeholder="مثال: 9500"
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                />
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                أعلى سعر (ل.س)
                <input
                  type="number"
                  min="1"
                  step="1"
                  required
                  value={priceMax}
                  onChange={(event) => setPriceMax(event.target.value)}
                  placeholder="مثال: 12000"
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                />
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                وحدة التسعير
                <select
                  value={unitAr}
                  onChange={(event) => setUnitAr(event.target.value)}
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                >
                  {MARKET_UNITS.map((unit) => (
                    <option key={unit} value={unit}>{unit}</option>
                  ))}
                </select>
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                تاريخ الملاحظة
                <input
                  type="date"
                  required
                  max={todayIso()}
                  value={recordedAt}
                  onChange={(event) => setRecordedAt(event.target.value)}
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                />
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                نوع المصدر
                <select
                  value={sourceType}
                  onChange={(event) => setSourceType(event.target.value as 'farmer_report' | 'trader_report')}
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                >
                  <option value="farmer_report">مزارع / بلاغ شخصي</option>
                  <option value="trader_report">تاجر أو سوق</option>
                </select>
              </label>
              <label className="space-y-1 text-xs font-bold text-stone-300">
                ملاحظات (اختياري)
                <input
                  type="text"
                  maxLength={200}
                  value={notesAr}
                  onChange={(event) => setNotesAr(event.target.value)}
                  placeholder="مثال: سوق المدينة صباحاً، صنف حامض صغير"
                  className="w-full rounded-xl border border-stone-700 bg-stone-950 px-3 py-2 text-sm text-stone-100"
                />
              </label>
            </div>

            {formErrors.length > 0 && (
              <ul className="rounded-2xl border border-rose-500/40 bg-rose-950/30 p-3 text-[12px] text-rose-100 list-disc ps-5 space-y-1">
                {formErrors.map((error) => (
                  <li key={error}>{error}</li>
                ))}
              </ul>
            )}
            {feedback && (
              <p className="rounded-2xl border border-emerald-500/40 bg-emerald-950/30 p-3 text-[12px] text-emerald-100">
                {feedback}
              </p>
            )}

            <button
              type="submit"
              className="w-full rounded-2xl bg-emerald-600 hover:bg-emerald-500 transition px-4 py-3 text-sm font-extrabold text-white cursor-pointer"
            >
              حفظ البلاغ محلياً
            </button>
            <p className="text-[11px] text-stone-500 leading-5">
              الأسعار بالليرة السورية. البلاغات تبقى على جهازك ولا تمثل توصية بيع أو شراء، ولا تشخيصاً أو تسعيراً رسمياً.
            </p>
          </form>
        )}
      </div>

      {/* بلاغات المستخدم المحلية */}
      {userReports.length > 0 && (
        <div className="rounded-3xl border border-stone-800 bg-stone-900 p-5 sm:p-6 space-y-3">
          <h3 className="text-sm font-extrabold text-white flex items-center gap-2">
            <BadgeCheck className="h-4 w-4 text-emerald-400" />
            بلاغاتي المحفوظة على هذا الجهاز ({userReports.length})
          </h3>
          <ul className="space-y-2">
            {userReports.map((record) => (
              <li
                key={record.id}
                className="flex items-center justify-between gap-3 rounded-2xl border border-stone-800 bg-stone-950/70 px-4 py-3 text-[13px]"
              >
                <span className="text-stone-200 font-bold">
                  {record.cropNameAr} — {record.cityAr}: {groupThousands(record.priceMin)} – {groupThousands(record.priceMax)} {record.unitAr}
                </span>
                <span className="flex items-center gap-2 text-[11px] text-stone-400">
                  {record.recordedAt}
                  <button
                    onClick={() => handleDelete(record.id)}
                    aria-label="حذف البلاغ"
                    className="rounded-lg border border-rose-500/40 p-1.5 text-rose-300 hover:bg-rose-950/40 transition cursor-pointer"
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </section>
  );
};
