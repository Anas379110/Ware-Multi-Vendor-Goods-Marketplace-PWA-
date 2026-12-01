import { useAuthStore } from "~/stores/auth";

/**
 * حارس التحميل الأول (full page load) للصفحات المحمية.
 * يعمل قبل تركيب التطبيق: ينتظر استعادة الجلسة عبر HttpOnly Cookie ثم يحوّل
 * إلى /account/login إن لم توجد جلسة — دون وميض لمحتوى الصفحة المحمية.
 * تنقّلات SPA اللاحقة يغطيها middleware/auth.ts.
 */
const PROTECTED_PREFIXES = ["/checkout", "/orders", "/wishlist"];

export default defineNuxtPlugin(async () => {
  const route = useRoute();
  if (!PROTECTED_PREFIXES.some((p) => route.path.startsWith(p))) return;

  const auth = useAuthStore();
  await auth.hydrate();

  if (!auth.isAuthenticated) {
    return navigateTo("/account/login");
  }
});
