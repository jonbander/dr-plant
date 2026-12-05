import type { RouteDecision, ModelRoute } from './modelRouter';
import { classifyPlantDiseaseWithOnnx, type OnnxClassificationResult } from './onnxDiseaseClassifier';

export interface UnifiedExpertResult {
  modelId: string;
  modelName: string;
  lifecycle: ModelRoute['lifecycle'];
  evidenceStatus: ModelRoute['evidenceStatus'];
  result: OnnxClassificationResult;
}

export interface UnifiedExpertRun {
  status: RouteDecision['status'];
  reason: string;
  experts: UnifiedExpertResult[];
}

export type ExpertExecutor = (route: ModelRoute) => Promise<OnnxClassificationResult>;

/**
 * Runs the selected crop-specialist and its registered alternatives independently.
 * It intentionally preserves each expert's label space and result; no score/weight
 * averaging or cross-model voting is performed. Production must keep research opt-in off.
 */
export async function runUnifiedExperts(
  decision: RouteDecision,
  image: HTMLImageElement,
  cropId: string | undefined,
  execute: ExpertExecutor = route => classifyPlantDiseaseWithOnnx(image, cropId, route)
): Promise<UnifiedExpertRun> {
  if (decision.status !== 'selected' || !decision.primary) {
    return { status: decision.status, reason: decision.reason, experts: [] };
  }

  const routes = [decision.primary, ...decision.alternatives];
  const experts = await Promise.all(routes.map(async route => {
    let result: OnnxClassificationResult;
    try {
      result = await execute(route);
    } catch (error) {
      result = {
        status: 'model_unavailable',
        message: error instanceof Error ? error.message : 'تعذر تشغيل الخبير.'
      };
    }
    return {
      modelId: route.id,
      modelName: route.displayName,
      lifecycle: route.lifecycle,
      evidenceStatus: route.evidenceStatus,
      result
    };
  }));

  return { status: decision.status, reason: decision.reason, experts };
}
[exit status 0]