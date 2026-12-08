# مكتبة tatf للغة APL

مكتبة truce للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `truce`.

## التثبيت

```
عمار مكتبة تحميل tatf
```

أو من داخل مشروعك:

```apl
استورد truce
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `truce`، فلازم تكون متسطبة:

```
pip install tatf
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 24، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تروك_اتيستاتيون_TATF_اتيستور` | `truce.attestation.TATFAttestor` | دالة |
| `تروك_اتيستاتيون_TATF_اتيستور_اتيست` | `truce.attestation.TATFAttestor.attest` | دالة |
| `تروك_اتيستاتيون_TATF_اتيستور_فيريفي` | `truce.attestation.TATFAttestor.verify` | دالة |
| `تروك_افكس_AVX_كالكولاتور` | `truce.avx.AVXCalculator` | دالة |
| `تروك_افكس_AVX_كالكولاتور_ريسيت` | `truce.avx.AVXCalculator.reset` | دالة |
| `تروك_افكس_AVX_كالكولاتور_كومبوت` | `truce.avx.AVXCalculator.compute` | دالة |
| `تروك_افكس_AVX_كالكولاتور_ينجيست` | `truce.avx.AVXCalculator.ingest` | دالة |
| `تروك_افكس_AVX_يفينت` | `truce.avx.AVXEvent` | دالة |
| `تروك_سكورير_TATF_سكورير` | `truce.scorer.TATFScorer` | دالة |
| `تروك_سكورير_TATF_سكورير_جلب_باسيلين` | `truce.scorer.TATFScorer.get_baseline` | دالة |
| `تروك_سكورير_TATF_سكورير_ريسيت` | `truce.scorer.TATFScorer.reset` | دالة |
| `تروك_سكورير_TATF_سكورير_سكور` | `truce.scorer.TATFScorer.score` | دالة |
| `تروك_سكورير_TATF_سكورير_كومبوت_انومالي` | `truce.scorer.TATFScorer.compute_anomaly` | دالة |
| `تروك_سكورير_TATF_سكورير_ينجيست` | `truce.scorer.TATFScorer.ingest` | دالة |
| `تروك_موديلس_AVX_ديمينسيونس` | `truce.models.AVXDimensions` | دالة |
| `تروك_موديلس_AVX_سكور` | `truce.models.AVXScore` | دالة |
| `تروك_موديلس_اجينت_باسيلين` | `truce.models.AgentBaseline` | دالة |
| `تروك_موديلس_الفا_سكور` | `truce.models.AlphaScore` | دالة |
| `تروك_موديلس_الفا_كومبونينتس` | `truce.models.AlphaComponents` | دالة |
| `تروك_موديلس_انومالي_ديمينسيونس` | `truce.models.AnomalyDimensions` | دالة |
| `تروك_موديلس_انومالي_سكور` | `truce.models.AnomalyScore` | دالة |
| `تروك_موديلس_ترانساكتيون` | `truce.models.Transaction` | دالة |
| `تروك_موديلس_تروست_تير` | `truce.models.TrustTier` | دالة |
| `تروك_موديلس_راوتينج_ديسيسيون` | `truce.models.RoutingDecision` | دالة |
| `تروك_موديلس_تروست_تير_HIGH` | `truce.models.TrustTier.HIGH` | ثابت |
| `تروك_موديلس_تروست_تير_LOW` | `truce.models.TrustTier.LOW` | ثابت |
| `تروك_موديلس_تروست_تير_كريتيكال` | `truce.models.TrustTier.CRITICAL` | ثابت |
| `تروك_موديلس_تروست_تير_موديرات` | `truce.models.TrustTier.MODERATE` | ثابت |
| `تروك_موديلس_راوتينج_ديسيسيون_AUTO_PASS` | `truce.models.RoutingDecision.AUTO_PASS` | ثابت |
| `تروك_موديلس_راوتينج_ديسيسيون_HARD_BLOCK` | `truce.models.RoutingDecision.HARD_BLOCK` | ثابت |
| `تروك_موديلس_راوتينج_ديسيسيون_SOFT_HOLD` | `truce.models.RoutingDecision.SOFT_HOLD` | ثابت |
