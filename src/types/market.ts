// بورصة المحاصيل — أنواع بيانات الأسعار
// تنتبع وحدة الأسعار نفس فلسفة سجل الأدلة: كل سجل سعر يحمل حالة إثبات صريحة،
// ولا يجوز عرض أي سعر كـ«رسمي» دون مصدر معتمد ورابط وتاريخ مسجل في التوثيق.

export type MarketSourceType =
  | 'demo'
  | 'farmer_report'
  | 'trader_report'
  | 'official_bulletin';

export type MarketEvidenceStatus =
  | 'demo_sample'
  | 'unverified'
  | 'official_verified';

export interface MarketPriceRecord {
  id: string;
  /** معرّف المحصول ضمن التطبيق عند توافره، أو نص حر للأصناف الجديدة */
  cropId: string;
  cropNameAr: string;
  cityAr: string;
  /** وحدة التسعير نصاً، مثل: ل.س/كغ */
  unitAr: string;
  /** أدنى سعر مُلاحظ بالليرة السورية ضمن اليوم/السوق المذكورَين */
  priceMin: number;
  /** أعلى سعر مُلاحظ بالليرة السورية */
  priceMax: number;
  /** تاريخ الملاحظة بصيغة YYYY-MM-DD (لا يجوز أن يكون مستقبلياً) */
  recordedAt: string;
  sourceType: MarketSourceType;
  evidenceStatus: MarketEvidenceStatus;
  notesAr?: string;
  /** وقت إدخال التقرير محلياً (epoch ms) */
  createdAt: number;
}

export interface MarketPriceReportInput {
  cropNameAr: string;
  cityAr: string;
  unitAr: string;
  priceMin: number;
  priceMax: number;
  recordedAt: string;
  sourceType: Exclude<MarketSourceType, 'demo' | 'official_bulletin'>;
  notesAr?: string;
}

export interface MarketPriceTrend {
  direction: 'up' | 'down' | 'stable' | 'insufficient';
  /** نسبة التغير بين منتصف آخر سعر ومنتصف السعر السابق، بالنسبة المئوية */
  percentage?: number;
  previousRecordedAt?: string;
}

export interface MarketPriceEntry {
  cropNameAr: string;
  cityAr: string;
  record: MarketPriceRecord;
  trend: MarketPriceTrend;
}
