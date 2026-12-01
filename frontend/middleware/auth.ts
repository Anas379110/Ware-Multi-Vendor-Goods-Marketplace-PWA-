import { useAuthStore } from "~/stores/auth";

export default defineNuxtRouteMiddleware(async () => {
  // SSR: لا يمكن للخادم رؤية HttpOnly Refresh Cookie، فيحكم دائماً بعدم تسجيل
  // الدخول ويحوّل زائفاً إلى /account/login. الحارس الفعلي للتحميل الأول هو
  // plugins/auth-guard.client.ts؛ هذا الـ middleware يغطي تنقّلات SPA فقط.
  if (import.meta.server) return;

  const auth = useAuthStore();

  // يحاول استعادة الجلسة بصمت عبر HttpOnly Cookie قبل الحكم بعدم تسجيل الدخول
  if (!auth.isAuthenticated) {
    await auth.hydrate();
  }

  if (!auth.isAuthenticated) {
    return navigateTo("/account/login");
  }
});
