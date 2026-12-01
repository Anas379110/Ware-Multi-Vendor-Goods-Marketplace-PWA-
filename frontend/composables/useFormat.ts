export function useFormat() {
  const { locale } = useI18n();

  function formatPrice(value) {
    const n = Number(value);
    if (Number.isNaN(n)) return value;
    return new Intl.NumberFormat(locale.value === "ar" ? "ar-SY" : "en-US", {
      maximumFractionDigits: 0,
    }).format(n);
  }

  function artKind(product) {
    const text = `${product.slug || ""} ${product.name || ""}`.toLowerCase();
    if (/headphone|سماع/.test(text)) return "headphones";
    if (/charg|شاحن/.test(text)) return "charger";
    if (/dumbbell|دمبل/.test(text)) return "dumbbell";
    if (/lamp|مصباح/.test(text)) return "lamp";
    if (/shoe|حذاء/.test(text)) return "shoe";
    if (/shirt|قميص/.test(text)) return "shirt";
    return "box";
  }

  return { formatPrice, artKind };
}
